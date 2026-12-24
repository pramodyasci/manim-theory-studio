"""Render registered vertical shorts with a preview or final production preset."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from theory_studio.shorts import load_short_catalog, short_render_command

def main(argv=None):
    entries = load_short_catalog(ROOT / "shorts_catalog.json")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", nargs="?", choices=entries)
    parser.add_argument("--list", action="store_true", help="list registered shorts")
    parser.add_argument("--preview", action="store_true", help="540x960 at 15 fps")
    parser.add_argument("--dry-run", action="store_true", help="show renderer command; do not render")
    args = parser.parse_args(argv)
    if args.list:
        for entry in entries.values():
            print(f"{entry['id']:18s} {entry['scene']:24s} {entry['planned_duration_seconds']:g}s  {entry['topic']}")
        return 0
    if not args.scene:
        parser.error("choose a scene or --list")
    command = short_render_command(sys.executable, entries[args.scene],
                                   "preview" if args.preview else "final")
    if args.dry_run:
        import shlex
        print(shlex.join(command))
        return 0
    return subprocess.call(command, cwd=ROOT)

if __name__ == "__main__":
    raise SystemExit(main())
