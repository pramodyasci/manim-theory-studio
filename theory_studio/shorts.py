"""Renderer-independent portrait framing, presets, and catalog validation.

The scene canvas is deliberately distinct from a crop of a 16:9 render:
4.5 by 8 logical units and explicit 9:16 pixel presets.  Safe margins are
a conservative studio target, not a guarantee for every platform/device UI.
"""
from dataclasses import dataclass
from pathlib import Path
import json
from typing import Mapping

@dataclass(frozen=True)
class RenderPreset:
    width: int
    height: int
    fps: int
    @property
    def resolution(self) -> str:
        return f"{self.width},{self.height}"

PRESETS = {
    "preview": RenderPreset(540, 960, 15),
    "final": RenderPreset(1080, 1920, 30),
}

@dataclass(frozen=True)
class PortraitSafeZone:
    frame_width: float = 4.5
    frame_height: float = 8.0
    left_margin: float = 0.10
    right_margin: float = 0.18
    top_margin: float = 0.12
    bottom_margin: float = 0.22

    def __post_init__(self):
        if self.frame_width <= 0 or self.frame_height <= 0:
            raise ValueError("frame dimensions must be positive")
        if not all(0 <= x < 0.5 for x in (
            self.left_margin, self.right_margin, self.top_margin, self.bottom_margin
        )):
            raise ValueError("margins must be fractions between 0 and 0.5")

    @property
    def left(self) -> float:
        return -self.frame_width / 2 + self.frame_width * self.left_margin

    @property
    def right(self) -> float:
        return self.frame_width / 2 - self.frame_width * self.right_margin

    @property
    def top(self) -> float:
        return self.frame_height / 2 - self.frame_height * self.top_margin

    @property
    def bottom(self) -> float:
        return -self.frame_height / 2 + self.frame_height * self.bottom_margin

    @property
    def width(self) -> float:
        return self.right - self.left

    @property
    def center_x(self) -> float:
        return (self.left + self.right) / 2

    def contains(self, left: float, right: float, bottom: float, top: float) -> bool:
        eps = 1e-8
        return (
            self.left - eps <= left <= right <= self.right + eps
            and self.bottom - eps <= bottom <= top <= self.top + eps
        )


def load_short_catalog(path: Path) -> dict[str, dict]:
    """Read and validate the independent short-scene registry."""
    data = json.loads(path.read_text(encoding="utf-8"))
    scenes = data["scenes"]
    by_id = {}
    for scene in scenes:
        scene_id = scene["id"]
        if scene_id in by_id:
            raise ValueError(f"duplicate short id: {scene_id}")
        duration = scene["planned_duration_seconds"]
        if not 20 <= duration <= 60:
            raise ValueError(f"{scene_id}: planned duration outside studio 20-60 second target")
        if scene["aspect_ratio"] != "9:16":
            raise ValueError(f"{scene_id}: non-portrait short")
        path_value = Path(scene["path"])
        if path_value.is_absolute() or ".." in path_value.parts:
            raise ValueError(f"{scene_id}: scene path must stay in the repo")
        by_id[scene_id] = scene
    return by_id


def short_render_command(executable: str, entry: Mapping, preset_name: str) -> list[str]:
    """Deterministic Manim command with a portrait logical canvas and pixel size."""
    preset = PRESETS[preset_name]
    return [
        executable, "-m", "manim",
        "--config_file", "shorts.cfg",
        "--renderer", "cairo",
        "--resolution", preset.resolution,
        "--fps", str(preset.fps),
        "--format", "mp4",
        entry["path"], entry["scene"],
    ]
