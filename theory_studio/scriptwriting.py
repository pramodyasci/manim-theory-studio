"""Validate an agent-authored scientific script; never invent sources or speech timings."""
from math import isfinite

TOPICS = {
    "relativity": "spacious cinematic atmosphere",
    "quantum": "subtle mysterious atmosphere",
    "geometry": "restrained elegant instrumental",
    "cosmology": "expansive cinematic atmosphere",
    "paradox": "gradual suspense and curiosity",
    "financial-mathematics": "calm unobtrusive instrumental",
    "transformation": "rhythmic, visually synchronized instrumental",
    "other": "restrained neutral atmosphere",
}
MODES = {"silent", "narrated", "music-led", "narrated-music"}
CAPTION_STYLES = {"none", "word", "keyword", "plain"}


def number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise ValueError("expected a finite number")
    return float(value)


def nonempty(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"missing {field}")
    return value


def validate_script(plan):
    """Check structural and timing constraints. Independent science review is still required."""
    if plan.get("schema_version") != 1:
        raise ValueError("unsupported script schema")
    for field in ("title", "question", "takeaway", "audience"):
        nonempty(plan.get(field), field)
    duration = number(plan["duration"])
    if not 20 <= duration <= 60:
        raise ValueError("short must be 20–60 seconds")
    if plan["mode"] not in MODES or plan["topic_type"] not in TOPICS:
        raise ValueError("unknown mode or topic_type")
    claims = {}
    for claim in plan["claims"]:
        key = nonempty(claim.get("id"), "claim id")
        if key in claims:
            raise ValueError("duplicate claim")
        for field in ("statement", "source", "assumptions", "limitations"):
            nonempty(claim.get(field), field)
        claims[key] = claim
    if not claims:
        raise ValueError("need a scientific claim ledger")
    beats = plan["beats"]
    if len(beats) < 3 or beats[0]["role"] != "hook" or beats[-1]["role"] != "conclusion":
        raise ValueError("need hook, development and conclusion")
    end = 0
    warnings = []
    used = set()
    for i, beat in enumerate(beats):
        start, stop = number(beat["start"]), number(beat["end"])
        if abs(start-end) > 0.001 or stop <= start or stop > duration + 0.001:
            raise ValueError(f"beat {i}: gap, overlap or out-of-range timing")
        if beat["role"] not in {"hook", "setup", "development", "conclusion"}:
            raise ValueError("unknown beat role")
        for field in ("visual", "camera", "motion"):
            nonempty(beat.get(field), field)
        refs = beat["claim_ids"]
        if not refs or any(ref not in claims for ref in refs):
            raise ValueError("every beat must use a known claim")
        used.update(refs)
        narration = beat.get("narration", "")
        if not isinstance(narration, str):
            raise ValueError("narration must be text")
        if narration and plan["mode"] in {"silent", "music-led"}:
            raise ValueError("voice is incompatible with silent/music-led mode")
        if narration and len(narration.split()) * 60 / (stop-start) > 165:
            warnings.append(f"beat {i}: estimated speech exceeds 165 words/min; time actual narration")
        if beat["caption_style"] not in CAPTION_STYLES or beat["caption_lane"] not in {"top", "bottom"}:
            raise ValueError("unknown caption style/lane")
        if not narration and beat["caption_style"] != "none":
            raise ValueError("speech captions require narration; use scene labels for silent visuals")
        if beat["caption_style"] == "keyword" and not beat.get("keywords"):
            raise ValueError("keyword style requires keywords")
        end = stop
    if abs(end-duration) > 0.001 or used != set(claims):
        raise ValueError("timeline or claim coverage incomplete")
    if beats[0]["end"] > 2.5:
        warnings.append("hook should reveal the question in the first 1–2 seconds")
    if plan["mode"] in {"narrated", "narrated-music"} and not any(b.get("narration") for b in beats):
        raise ValueError("narrated mode requires narration")
    return {"duration": duration, "music_direction": TOPICS[plan["topic_type"]],
            "warnings": warnings, "science_review_required": True}
