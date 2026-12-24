"""Render a registered starter scene with explicit preview/final presets."""
import argparse, json, subprocess, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def main():
    catalog=json.loads((ROOT/"catalog.json").read_text())["scenes"]
    by_id={r["id"]:r for r in catalog}
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("scene",nargs="?",choices=by_id)
    p.add_argument("--list",action="store_true")
    p.add_argument("--preview",action="store_true")
    args=p.parse_args()
    if args.list:
        for r in catalog: print(f"{r['id']:14s} {r['scene']:24s} {r['topic']}")
        return 0
    if not args.scene: p.error("choose a scene or --list")
    entry=by_id[args.scene]
    flags=["-ql"] if args.preview else ["--resolution","1920,1080","--fps","30"]
    command=[sys.executable,"-m","manim","--renderer","cairo",*flags,
             entry["path"],entry["scene"]]
    return subprocess.call(command,cwd=ROOT)

if __name__=="__main__":
    raise SystemExit(main())
