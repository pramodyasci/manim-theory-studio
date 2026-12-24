"""Validate a scientific script or export captions from Muse-provided word timestamps."""
import argparse
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))

from theory_studio.scriptwriting import validate_script
from theory_studio.captions import parse_words, export, animation_bookmarks

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    v=sub.add_parser("validate"); v.add_argument("script")
    c=sub.add_parser("captions"); c.add_argument("script"); c.add_argument("words"); c.add_argument("outdir")
    a=sub.add_parser("bookmarks"); a.add_argument("script"); a.add_argument("words"); a.add_argument("anchors")
    args=p.parse_args(argv)
    plan=load(args.script)
    report=validate_script(plan)
    if args.cmd=="validate":
        print(json.dumps(report,indent=2)); return
    rows=load(args.words)
    words=parse_words(rows,plan["duration"])
    ass,srt=export(plan,words)
    if args.cmd=="bookmarks":
        print(json.dumps(animation_bookmarks(rows,load(args.anchors),plan["duration"]),indent=2))
        return
    out=Path(args.outdir);out.mkdir(parents=True,exist_ok=True)
    (out/"captions.ass").write_text(ass,encoding="utf-8")
    (out/"captions.srt").write_text(srt,encoding="utf-8")
    print(f"Exported {out/'captions.ass'} and {out/'captions.srt'}")

if __name__=="__main__":
    main()
