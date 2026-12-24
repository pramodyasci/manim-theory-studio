"""Record measured technical and independent review evidence; never manufacture approvals."""
import argparse
import json
import os
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from theory_studio.workflow import COMMIT,TARGETS,evaluate,stage_issues,sha256_file

def record_render(manifest,stage,video,qa_report,source_commit):
    if stage not in TARGETS or not COMMIT.fullmatch(source_commit):
        raise ValueError("valid stage and full lowercase Git SHA required")
    video=Path(video);qa_report=Path(qa_report)
    report=json.loads(qa_report.read_text(encoding="utf-8"))
    digest=sha256_file(video)
    if report.get("sha256")!=digest or report.get("profile")!=stage:
        raise ValueError("QA JSON has wrong artifact hash or profile")
    if report.get("technical_pass") is not True or report.get("checks",{}).get("full_video_decode") is not True:
        raise ValueError("technical QA and full video decode must pass")
    md=report["metadata"]
    if (md.get("width"),md.get("height"))!=TARGETS[stage][:2]:
        raise ValueError("wrong frame dimensions")
    if stage=="final" and (manifest.get("source_commit")!=source_commit or stage_issues(manifest,"preview")):
        raise ValueError("final requires independently approved preview at the same source commit")
    if stage=="preview" and manifest.get("source_commit")!=source_commit:
        manifest["preview"]=None
    previous=manifest.get(stage) or {}
    same=previous.get("video_sha256")==digest and manifest.get("source_commit")==source_commit
    manifest["source_commit"]=source_commit
    manifest[stage]={"artifact":str(video),"video_sha256":digest,
        "technical":{"decision":"pass","source_commit":source_commit,"video_sha256":digest,
            "decoded_ok":True,"width":md["width"],"height":md["height"],"fps":md["fps"],
            "duration_seconds":md["duration_seconds"],"report":str(qa_report)},
        "science_review":previous.get("science_review") if same else None,
        "cinematic_review":previous.get("cinematic_review") if same else None}
    if not same:
        if stage=="preview": manifest["final"]=None
        manifest["owner_approval"]=None
    return manifest

def record_review(manifest,stage,review):
    entry=manifest.get(stage)
    if stage not in TARGETS or not isinstance(entry,dict):
        raise ValueError("render and technical evidence must be recorded first")
    key={"science_examiner":"science_review","cinematic_director":"cinematic_review"}.get(review.get("reviewer_role"))
    if not key: raise ValueError("independent examiner role required")
    if review.get("source_commit")!=manifest.get("source_commit") or review.get("video_sha256")!=entry.get("video_sha256"):
        raise ValueError("review references a different revision or video")
    reviewer=review.get("reviewer_id")
    other=entry.get("cinematic_review" if key=="science_review" else "science_review")
    if not isinstance(reviewer,str) or not reviewer.strip() or reviewer==manifest.get("production_agent_id") or isinstance(other,dict) and reviewer==other.get("reviewer_id"):
        raise ValueError("reviewer identity must be distinct from other agents")
    entry[key]=review
    if stage=="preview": manifest["final"]=None
    manifest["owner_approval"]=None
    return manifest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    sub=p.add_subparsers(dest="action",required=True)
    r=sub.add_parser("render")
    r.add_argument("stage",choices=TARGETS)
    r.add_argument("video",type=Path)
    r.add_argument("qa_report",type=Path)
    r.add_argument("--source-commit",required=True)
    v=sub.add_parser("review")
    v.add_argument("stage",choices=TARGETS)
    v.add_argument("review_json",type=Path)
    a=p.parse_args()
    manifest=json.loads(a.manifest.read_text(encoding="utf-8"))
    try:
        if a.action=="render": record_render(manifest,a.stage,a.video,a.qa_report,a.source_commit)
        else: record_review(manifest,a.stage,json.loads(a.review_json.read_text(encoding="utf-8")))
    except (ValueError,KeyError,OSError) as exc:
        p.error(str(exc))
    temp=a.manifest.with_suffix(a.manifest.suffix+".tmp")
    temp.write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    os.replace(temp,a.manifest)
    print(json.dumps(evaluate(manifest),indent=2))
    return 0

if __name__=="__main__": raise SystemExit(main())
