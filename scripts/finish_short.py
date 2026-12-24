"""Validate the script, export captions and finish a short from authorized audio stems."""
import argparse
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from theory_studio.scriptwriting import validate_script
from theory_studio.captions import parse_words,export
from theory_studio.audio import validate_assets,finish
from theory_studio.audio_adapters import transcribe_local,beats_local,read_whisper_words

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    v=sub.add_parser("validate"); v.add_argument("script")
    c=sub.add_parser("captions"); c.add_argument("script"); c.add_argument("words"); c.add_argument("outdir")
    f=sub.add_parser("finish"); f.add_argument("script"); f.add_argument("assets"); f.add_argument("video"); f.add_argument("output"); f.add_argument("--words")
    a=sub.add_parser("analyze"); a.add_argument("kind",choices=["words","beats"]); a.add_argument("asset_manifest"); a.add_argument("script"); a.add_argument("asset_index",type=int); a.add_argument("--model-dir")
    i=sub.add_parser("import-words"); i.add_argument("transcript")
    args=p.parse_args()
    if args.cmd=="import-words":
        print(json.dumps(read_whisper_words(load(args.transcript)),ensure_ascii=False,indent=2)); return
    plan=load(args.script)
    report=validate_script(plan)
    if args.cmd=="validate":
        print(json.dumps(report,indent=2)); return
    if args.cmd in {"finish","analyze"}:
        manifest=Path(args.assets if args.cmd=="finish" else args.asset_manifest)
        assets=validate_assets(load(manifest),manifest.parent,plan["mode"],plan["duration"])
    if args.cmd=="analyze":
        asset=assets[args.asset_index]
        if args.kind=="words" and not args.model_dir:
            p.error("words requires --model-dir pointing to authorized local model")
        data=transcribe_local(asset["path"],args.model_dir) if args.kind=="words" else beats_local(asset["path"])
        print(json.dumps(data,ensure_ascii=False,indent=2));return
    ass=srt=None
    if args.words:
        ass,srt=export(plan,parse_words(load(args.words),plan["duration"]))
    elif any(b["caption_style"]!="none" for b in plan["beats"]):
        p.error("captioned plan requires approved actual word timestamps")
    if args.cmd=="captions":
        out=Path(args.outdir);out.mkdir(parents=True,exist_ok=True)
        (out/"captions.ass").write_text(ass,encoding="utf-8")
        (out/"captions.srt").write_text(srt,encoding="utf-8")
    else:
        print(json.dumps(finish(args.video,args.output,assets,plan["duration"],ass),indent=2))

if __name__=="__main__":
    main()
