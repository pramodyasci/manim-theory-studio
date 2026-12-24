#!/usr/bin/env python3
"""Technical and heuristic QA of a rendered video; not a cinematic/science verdict.

Requires ffprobe and ffmpeg. Reports a full video decode, exact project profile,
sampled luma motion/static and near-black intervals. No original media is changed.
Exit 0: technical pass; 1: technical failure; 2: setup/usage failure.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path
from typing import Iterable

PROFILES = {
    "preview": {"width": 540, "height": 960, "fps": 15},
    "final": {"width": 1080, "height": 1920, "fps": 30},
}
DEFAULT_SAMPLE_FPS = 4
DEFAULT_FREEZE_SECONDS = 1.5
DEFAULT_BLACK_SECONDS = 0.5
FPS_TOLERANCE = 0.05
# Conservative luma-based candidates, not objective visual judgments.
LUMA_DELTA = 5
STATIC_MEAN_DELTA = 0.35
STATIC_FRACTION = 0.01
BLACK_LUMA_THRESHOLD = 16
BLACK_FRACTION = 0.98


def _run(args: list[str], timeout: int) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          check=False, timeout=timeout)


def _number(value) -> float | None:
    try:
        x = float(value)
        return x if math.isfinite(x) else None
    except (ValueError, TypeError, OverflowError):
        return None


def _fps(value) -> float | None:
    try:
        x = float(Fraction(str(value)))
        return x if math.isfinite(x) and x > 0 else None
    except (ValueError, TypeError, ZeroDivisionError, OverflowError):
        return None


def _sha256(path: Path) -> str:
    hash_value = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            hash_value.update(chunk)
    return hash_value.hexdigest()


def metadata_result(raw: dict, profile: str, minimum: float = 20.0,
                    maximum: float = 60.0) -> dict:
    """Analyze a structured ffprobe response, separately testable."""
    fmt = raw.get("format", {})
    streams = raw.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"
              and not s.get("disposition", {}).get("attached_pic", 0)), None)
    audio = sum(s.get("codec_type") == "audio" for s in streams)
    if not v:
        return {"checks": {"video_stream": False}, "metadata": {"audio_streams": audio}}
    width = v.get("width")
    height = v.get("height")
    fps = _fps(v.get("avg_frame_rate")) or _fps(v.get("r_frame_rate"))
    duration = _number(v.get("duration"))
    if duration is None:
        duration = _number(fmt.get("duration"))
    tags = v.get("tags") or {}
    rotations = [_number(tags.get("rotate")) or 0.0]
    rotations.extend(_number(s.get("rotation")) or 0.0 for s in v.get("side_data_list", []))
    no_rotation = all(abs(r % 360.0) < 1e-6 for r in rotations)
    square_pixels = v.get("sample_aspect_ratio") in ("1:1", "N/A", "0:1", None)
    metadata = {"width": width, "height": height, "fps": fps,
                "duration_seconds": duration, "codec": v.get("codec_name"),
                "pixel_format": v.get("pix_fmt"),
                "sample_aspect_ratio": v.get("sample_aspect_ratio"),
                "format_name": fmt.get("format_name"), "rotation_degrees": rotations,
                "audio_streams": audio, "video_stream_index": v.get("index", 0)}
    checks = {"video_stream": True, "positive_duration": duration is not None and duration > 0}
    if profile in PROFILES:
        p = PROFILES[profile]
        checks.update({
            "resolution": (width, height) == (p["width"], p["height"]),
            "fps": fps is not None and abs(fps - p["fps"]) <= FPS_TOLERANCE,
            "duration": duration is not None and minimum <= duration <= maximum,
            "square_pixels": square_pixels,
            "no_metadata_rotation": no_rotation,
            "mp4_container": "mp4" in str(fmt.get("format_name", "")).split(","),
            "h264": v.get("codec_name") == "h264",
            "yuv420p": v.get("pix_fmt") == "yuv420p",
        })
    return {"checks": checks, "metadata": metadata}


def _regions(mask: list[bool], sample_fps: float, minimum: float, *,
             before_previous: bool) -> list[dict]:
    """Consecutive candidate intervals. Frames mask or transitions mask.

    Transition entry i corresponds to the time from frame i to i+1.
    Frame entry i represents the sample from i to i+1 (approximate).
    """
    out = []
    start = None
    for i, flag in enumerate([*mask, False]):
        if flag and start is None:
            start = i
        if not flag and start is not None:
            seconds = (i - start) / sample_fps
            if seconds + 1e-9 >= minimum:
                out.append({"start": round(start / sample_fps, 3),
                            "end": round(i / sample_fps, 3),
                            "duration": round(seconds, 3),
                            "kind": "sampled_transition" if before_previous else "sampled_frame"})
            start = None
    return out


def motion_result(frames: Iterable[bytes], sample_fps: float,
                  freeze_seconds: float = DEFAULT_FREEZE_SECONDS,
                  black_seconds: float = DEFAULT_BLACK_SECONDS) -> dict:
    """Return candidate near-static/black intervals using small grayscale frames."""
    if sample_fps <= 0 or freeze_seconds <= 0 or black_seconds <= 0:
        raise ValueError("sample rate and minimum interval lengths must be positive")
    prev = None
    frame_size = None
    static_mask: list[bool] = []
    black_mask: list[bool] = []
    changes: list[float] = []
    for frame in frames:
        if not frame:
            raise ValueError("empty sampled frame")
        if frame_size is None:
            frame_size = len(frame)
        elif frame_size != len(frame):
            raise ValueError("inconsistent sampled frame size")
        black_mask.append(sum(x <= BLACK_LUMA_THRESHOLD for x in frame) / len(frame) >= BLACK_FRACTION)
        if prev is not None:
            diffs = [abs(a-b) for a, b in zip(prev, frame)]
            mean_diff = sum(diffs) / len(diffs)
            changed = sum(d >= LUMA_DELTA for d in diffs) / len(diffs)
            changes.append(mean_diff)
            static_mask.append(mean_diff <= STATIC_MEAN_DELTA and changed <= STATIC_FRACTION)
        prev = frame
    return {
        "sample_count": len(black_mask),
        "sample_fps": sample_fps,
        "mean_absolute_luma_delta": round(sum(changes)/len(changes), 4) if changes else None,
        "near_static_fraction_of_sampled_transitions": round(sum(static_mask)/len(static_mask), 4) if static_mask else None,
        "near_static_intervals": _regions(static_mask, sample_fps, freeze_seconds,
                                         before_previous=True),
        "near_black_intervals": _regions(black_mask, sample_fps, black_seconds,
                                        before_previous=False),
        "thresholds": {"minimum_near_static_seconds": freeze_seconds,
                       "minimum_near_black_seconds": black_seconds,
                       "luma_delta_count_threshold": LUMA_DELTA,
                       "static_mean_luma_delta_max": STATIC_MEAN_DELTA,
                       "static_changed_fraction_max": STATIC_FRACTION,
                       "black_luma_threshold": BLACK_LUMA_THRESHOLD,
                       "black_pixel_fraction_min": BLACK_FRACTION},
    }


def inspect(path: Path, *, profile: str, minimum: float, maximum: float,
            sample_fps: int, freeze_seconds: float, black_seconds: float,
            timeout: int) -> dict:
    report = {"file": str(path), "sha256": _sha256(path), "profile": profile,
              "duration_target_seconds": {"minimum": minimum, "maximum": maximum}
              if profile != "inspect" else None,
              "manual_review_required": True}
    probe = _run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of",
                  "json", str(path)], timeout)
    if probe.returncode:
        report.update({"checks": {"ffprobe": False}, "technical_pass": False,
                       "errors": [probe.stderr.decode(errors="replace").strip()],
                       "heuristics": None})
        return report
    raw = json.loads(probe.stdout)
    result = metadata_result(raw, profile, minimum, maximum)
    report.update(result)
    checks = report["checks"]
    checks["ffprobe"] = True
    report["errors"] = []
    report["heuristics"] = None
    report["manual_review_required"] = True
    if checks["video_stream"]:
        index = report["metadata"]["video_stream_index"]
        command = ["ffmpeg", "-hide_banner", "-v", "error", "-xerror", "-i",
                   str(path), "-map", f"0:{index}", "-an"]
        decoded = _run([*command, "-f", "null", "-"], timeout)
        checks["full_video_decode"] = decoded.returncode == 0
        if decoded.returncode:
            report["errors"].append(decoded.stderr.decode(errors="replace").strip())
        if checks["full_video_decode"]:
            # Keep aspect orientation while using small, bounded grayscale samples.
            w, h = (54, 96) if (report["metadata"]["height"] or 0) >= (report["metadata"]["width"] or 0) else (96, 54)
            sample_filter = f"fps={sample_fps},scale={w}:{h},format=gray"
            sampled = _run([*command, "-vf", sample_filter, "-f", "rawvideo",
                            "-pix_fmt", "gray", "-"], timeout)
            size = w*h
            if sampled.returncode or not sampled.stdout or len(sampled.stdout) % size:
                report["errors"].append("Motion sampling unavailable: "
                                        + sampled.stderr.decode(errors="replace").strip())
            else:
                frames = (sampled.stdout[i:i+size] for i in range(0, len(sampled.stdout), size))
                report["heuristics"] = motion_result(frames, sample_fps, freeze_seconds, black_seconds)
    report["technical_pass"] = all(checks.values())
    report["manual_flags"] = [
        "Watch entire exact video, flagged intervals, every shot transition, beginning and ending.",
        "Check subject/label clipping, safe composition, phone-scale readability, equations and visual/scientific fidelity.",
        "Inspect the sound plan and authorization separately; audio-stream presence alone is informational.",
        "Dark backgrounds and deliberate reading pauses can trigger heuristics; small meaningful motion and brief glitches can evade sampling."
    ]
    if report["heuristics"] is None:
        report["manual_flags"].append("No motion-heuristic result; do not claim it was checked.")
    else:
        for key in ("near_static_intervals", "near_black_intervals"):
            if report["heuristics"][key]:
                report["manual_flags"].append(f"Review all {key} (candidate issues, not automatic failures).")
    report["disclaimer"] = ("Technical pass is not cinematic quality, scientific correctness, platform "
                            "approval or authorization to publish. Manual reviewers must inspect the exact artifact.")
    return report


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--profile", choices=["preview", "final", "inspect"], default="final",
                        help="inspect checks existence/decode only and records metadata, not portrait delivery compliance")
    parser.add_argument("--duration-min", type=float, default=20.0)
    parser.add_argument("--duration-max", type=float, default=60.0)
    parser.add_argument("--sample-fps", type=int, default=DEFAULT_SAMPLE_FPS)
    parser.add_argument("--freeze-seconds", type=float, default=DEFAULT_FREEZE_SECONDS)
    parser.add_argument("--black-seconds", type=float, default=DEFAULT_BLACK_SECONDS)
    parser.add_argument("--timeout", type=int, default=120, help="seconds per external tool")
    parser.add_argument("--json-out", type=Path, help="also save JSON at this path")
    args = parser.parse_args(argv)
    if not args.video.is_file():
        parser.error("input video does not exist")
    if not (0 < args.duration_min <= args.duration_max) or not (1 <= args.sample_fps <= 12):
        parser.error("invalid duration range or sample rate (1–12 fps)")
    if min(args.freeze_seconds, args.black_seconds, args.timeout) <= 0:
        parser.error("thresholds and timeout must be positive")
    try:
        report = inspect(args.video, profile=args.profile, minimum=args.duration_min,
                         maximum=args.duration_max, sample_fps=args.sample_fps,
                         freeze_seconds=args.freeze_seconds, black_seconds=args.black_seconds,
                         timeout=args.timeout)
        text = json.dumps(report, indent=2, ensure_ascii=False)
        if args.json_out:
            if args.json_out.resolve() == args.video.resolve():
                parser.error("report path must be different from video")
            args.json_out.parent.mkdir(parents=True, exist_ok=True)
            args.json_out.write_text(text + "\n", encoding="utf-8")
        print(text)
        return 0 if report["technical_pass"] else 1
    except (OSError, subprocess.TimeoutExpired, ValueError) as exc:
        print(json.dumps({"technical_pass": False, "manual_review_required": True,
                          "error": str(exc)}, indent=2), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
