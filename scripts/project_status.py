"""Inspect the agent review gates for a short-video project manifest."""
import argparse
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from theory_studio.workflow import evaluate,check_artifact

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    p.add_argument("--verify-preview",type=Path)
    p.add_argument("--verify-final",type=Path)
    p.add_argument("--require",choices=("preview_approved_final_pending","ready_for_owner_review","owner_approved"))
    a=p.parse_args()
    manifest=json.loads(a.manifest.read_text(encoding="utf-8"))
    result=evaluate(manifest)
    for stage,path in (("preview",a.verify_preview),("final",a.verify_final)):
        if path is not None and not check_artifact(manifest,stage,path):
            result={"status":"artifact_mismatch","blocking":[f"{stage} file bytes differ from the manifest SHA-256"]}
    print(json.dumps(result,indent=2))
    # A more advanced gate also satisfies the earlier review gate.
    ranks={"preview_approved_final_pending":1,"ready_for_owner_review":2,"owner_approved":3}
    return 1 if (result["status"]=="invalid_manifest" or result["status"]=="artifact_mismatch" or
                 a.require and ranks.get(result["status"],0)<ranks[a.require]) else 0
if __name__=="__main__": raise SystemExit(main())
