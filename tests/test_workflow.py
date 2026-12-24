import copy,json,tempfile,unittest
from pathlib import Path
from theory_studio.workflow import evaluate,check_artifact,sha256_file
REV="a"*40
HASH="b"*64
def manifest():
    return {"schema_version":1,"project_id":"test","topic":"physics","scene_id":"test",
            "production_agent_id":"producer","platforms":["youtube_shorts","facebook_reels"],
            "source_commit":REV,"preview":None,"final":None,"owner_approval":None}
def stage(w,h,fps,digest):
    evidence={"source_commit":REV,"video_sha256":digest,"report":"review.md"}
    return {"artifact":"test.mp4","video_sha256":digest,
        "technical":dict(evidence,decision="pass",decoded_ok=True,width=w,height=h,fps=fps,duration_seconds=30),
        "science_review":dict(evidence,reviewer_role="science_examiner",reviewer_id="science",score=30,decision="pass",
            critical_findings=0,actual_video_reviewed=True),
        "cinematic_review":dict(evidence,reviewer_role="cinematic_director",reviewer_id="cinema",score=65,decision="pass",
            critical_findings=0,actual_video_reviewed=True)}
class WorkflowTests(unittest.TestCase):
    def test_new_project(self):
        self.assertEqual(evaluate(manifest())["status"],"draft_or_preview_revision")
    def test_preview_gate(self):
        m=manifest();m["preview"]=stage(540,960,15,HASH)
        self.assertEqual(evaluate(m)["status"],"preview_approved_final_pending")
    def test_cannot_skip_preview(self):
        m=manifest();m["final"]=stage(1080,1920,30,"c"*64)
        self.assertEqual(evaluate(m)["status"],"draft_or_preview_revision")
    def test_critical_science_error_blocks(self):
        m=manifest();m["preview"]=stage(540,960,15,HASH);m["preview"]["science_review"]["critical_findings"]=1
        self.assertIn("critical findings"," ".join(evaluate(m)["blocking"]))
    def test_stale_render_blocks(self):
        m=manifest();m["preview"]=stage(540,960,15,HASH);m["preview"]["cinematic_review"]["video_sha256"]="c"*64
        self.assertIn("wrong revision or render"," ".join(evaluate(m)["blocking"]))
    def test_source_revision_blocks(self):
        m=manifest();m["preview"]=stage(540,960,15,HASH);m["source_commit"]="d"*40
        self.assertIn("wrong revision or render"," ".join(evaluate(m)["blocking"]))
    def test_bad_resolution_blocks(self):
        m=manifest();m["preview"]=stage(854,480,15,HASH)
        self.assertIn("540x960"," ".join(evaluate(m)["blocking"]))
    def test_independence(self):
        m=manifest();m["preview"]=stage(540,960,15,HASH)
        m["preview"]["science_review"]["reviewer_id"]="producer"
        self.assertIn("cannot approve"," ".join(evaluate(m)["blocking"]))
    def test_real_video_review_required(self):
        m=manifest();m["preview"]=stage(540,960,15,HASH)
        m["preview"]["cinematic_review"]["actual_video_reviewed"]=False
        self.assertIn("actual video"," ".join(evaluate(m)["blocking"]))
    def test_final_and_owner(self):
        m=manifest();m["preview"]=stage(540,960,15,HASH);m["final"]=stage(1080,1920,30,"c"*64)
        self.assertEqual(evaluate(m)["status"],"ready_for_owner_review")
        m["owner_approval"]={"role":"project_owner","decision":"approve","source_commit":REV,"video_sha256":HASH,"evidence":"owner message"}
        self.assertEqual(evaluate(m)["status"],"ready_for_owner_review")
        m["owner_approval"]["video_sha256"]="c"*64
        self.assertEqual(evaluate(m)["status"],"owner_approved")
    def test_file_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/"clip.mp4";p.write_bytes(b"fixture")
            m=manifest();m["preview"]=stage(540,960,15,sha256_file(p))
            self.assertTrue(check_artifact(m,"preview",p))
            p.write_bytes(b"changed")
            self.assertFalse(check_artifact(m,"preview",p))
