import ast
import json
import tempfile
from configparser import ConfigParser
from pathlib import Path
import unittest

from theory_studio.shorts import (
    PRESETS, PortraitSafeZone, load_short_catalog, short_render_command,
)

ROOT = Path(__file__).resolve().parents[1]

class ShortRenderPlanTests(unittest.TestCase):
    def test_portrait_presets(self):
        for preset in PRESETS.values():
            self.assertEqual(preset.width * 16, preset.height * 9)
        self.assertEqual((PRESETS["preview"].width, PRESETS["preview"].height, PRESETS["preview"].fps),
                         (540, 960, 15))
        self.assertEqual((PRESETS["final"].width, PRESETS["final"].height, PRESETS["final"].fps),
                         (1080, 1920, 30))

    def test_logical_aspect_is_portrait(self):
        parser = ConfigParser()
        parser.read(ROOT / "shorts.cfg")
        ratio = parser["CLI"].getfloat("frame_width") / parser["CLI"].getfloat("frame_height")
        self.assertAlmostEqual(ratio, 9 / 16)

    def test_conservative_safe_zone(self):
        safe = PortraitSafeZone()
        self.assertAlmostEqual(safe.width, 0.72 * safe.frame_width)
        self.assertAlmostEqual(safe.left, -0.40 * safe.frame_width)
        self.assertAlmostEqual(safe.right, 0.32 * safe.frame_width)
        self.assertAlmostEqual(safe.top, 0.38 * safe.frame_height)
        self.assertAlmostEqual(safe.bottom, -0.28 * safe.frame_height)
        self.assertLess(safe.center_x, 0)
        self.assertTrue(safe.contains(safe.left, safe.right, safe.bottom, safe.top))
        self.assertFalse(safe.contains(safe.left, safe.right + 0.1, safe.bottom, safe.top))
        self.assertFalse(safe.contains(safe.left, safe.right, safe.bottom - 0.1, safe.top))

    def test_duration_targets(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "shorts.json"
            template = {"id": "example", "scene": "ExampleShort", "path": "scenes/example.py",
                        "aspect_ratio": "9:16"}
            for seconds in (20, 60):
                p.write_text(json.dumps({"scenes": [{**template, "planned_duration_seconds": seconds}]}))
                self.assertIn("example", load_short_catalog(p))
            for seconds in (19.9, 60.1):
                p.write_text(json.dumps({"scenes": [{**template, "planned_duration_seconds": seconds}]}))
                with self.assertRaises(ValueError):
                    load_short_catalog(p)

    def test_short_registry_and_command(self):
        entries = load_short_catalog(ROOT / "shorts_catalog.json")
        for entry in entries.values():
            tree = ast.parse((ROOT / entry["path"]).read_text(encoding="utf-8"))
            self.assertIn(entry["scene"], {node.name for node in tree.body if isinstance(node, ast.ClassDef)})
            for name, preset in PRESETS.items():
                command = short_render_command("python", entry, name)
                self.assertIn(preset.resolution, command)
                self.assertIn(str(preset.fps), command)
                self.assertIn("shorts.cfg", command)
                self.assertIn("mp4", command)

if __name__ == "__main__":
    unittest.main()
