import json,tempfile,unittest
from pathlib import Path
from theory_studio.workflow import sha256_file
from scripts.project_evidence import record_render,record_review

REV="a"*40
def make_manifest():
    return {"schema_version":1,"project_id":"fixture","topic":"fixture","scene_id":"fixture",
            "production_agent_id":"producer","platforms":["youtube_shorts"],"source_commit":None,
            "preview":None,"final":None,"owner_approval":None}
class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.video=Path(self.temp.name)/"fixture.mp4"
        self.video.write_bytes(b"test bytes; not a real video")
        self.qa=Path(self.temp.name)/"qa.json"
        self.report={"profile":"preview","sha256":sha256_file(self.video),"technical_pass":True,
                     "checks":{"full_video_decode":True},"metadata":{"width":540,"height":960,"fps":15,"duration_seconds":32}}
        self.qa.write_text(json.dumps(self.report))
    def test_render_records_no_reviews(self):
        m=record_render(make_manifest(),"preview",self.video,self.qa,REV)
        self.assertEqual(m["preview"]["video_sha256"],sha256_file(self.video))
        self.assertIsNone(m["preview"]["science_review"])
    def test_artifact_mismatch(self):
        self.video.write_bytes(b"different")
        with self.assertRaises(ValueError):record_render(make_manifest(),"preview",self.video,self.qa,REV)
    def test_wrong_profile_blocks(self):
        with self.assertRaises(ValueError):record_render(make_manifest(),"final",self.video,self.qa,REV)
    def test_review_binding(self):
        m=record_render(make_manifest(),"preview",self.video,self.qa,REV)
        review={"reviewer_role":"science_examiner","reviewer_id":"examiner","source_commit":REV,
                "video_sha256":"b"*64}
        with self.assertRaises(ValueError):record_review(m,"preview",review)
        review["video_sha256"]=sha256_file(self.video)
        record_review(m,"preview",review)
        self.assertEqual(m["preview"]["science_review"]["reviewer_id"],"examiner")
        self.assertIsNone(m["preview"]["cinematic_review"])
    def test_source_change_resets(self):
        m=record_render(make_manifest(),"preview",self.video,self.qa,REV)
        m["preview"]["science_review"]={"test":"old"}
        record_render(m,"preview",self.video,self.qa,"d"*40)
        self.assertIsNone(m["preview"]["science_review"])
