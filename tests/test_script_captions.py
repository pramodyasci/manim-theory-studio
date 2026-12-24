import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from theory_studio.scriptwriting import validate_script
from theory_studio.captions import parse_words, export, stamp, animation_bookmarks

ROOT=Path(__file__).resolve().parents[1]
def plan():
    return json.loads((ROOT/"examples/production/script.json").read_text())
def fixture_words(p):
    # Synthetic timecodes for automated validation only, not real alignment.
    words=[]
    for b in p["beats"]:
        tokens=b["narration"].split()
        for i,w in enumerate(tokens):
            start=b["start"]+.1+i*(b["end"]-b["start"]-.2)/len(tokens)
            words.append({"text":w,"start":start,"end":start+.24})
    return words

class CaptionTests(unittest.TestCase):
    def test_valid_script(self):
        self.assertEqual(validate_script(plan())["duration"],20)
    def test_script_gaps(self):
        p=plan();p["beats"][1]["start"]+=.2
        with self.assertRaises(ValueError): validate_script(p)
    def test_script_citations(self):
        p=plan();p["claims"][0]["source"]=""
        with self.assertRaises(ValueError): validate_script(p)
    def test_unknown_claims(self):
        p=plan();p["beats"][1]["claim_ids"]=["missing"]
        with self.assertRaises(ValueError): validate_script(p)
    def test_visual_only_conflict(self):
        p=plan();p["mode"]="visual-only"
        with self.assertRaises(ValueError): validate_script(p)
    def test_formats(self):
        p=plan();a,s=export(p,parse_words(fixture_words(p),20))
        self.assertIn("Style: Top",a);self.assertIn("Style: Bottom",a)
        self.assertIn(r"{\c&H00E6E15C&}",a);self.assertIn("Watch the slope.",s)
        self.assertIn("00:00:00,100",s)
    def test_transcript_mismatch(self):
        p=plan();rows=fixture_words(p);rows[0]["text"]="Wrong"
        with self.assertRaises(ValueError): export(p,parse_words(rows,20))
    def test_caption_injection(self):
        with self.assertRaises(ValueError): parse_words([{"text":"{evil}","start":0,"end":1}],20)
    def test_caption_overlap(self):
        with self.assertRaises(ValueError): parse_words([{"text":"a","start":0,"end":1},{"text":"b","start":.5,"end":2}],20)
    def test_caption_boundary(self):
        p=plan();rows=fixture_words(p);rows[2]["end"]=2.05
        with self.assertRaises(ValueError): export(p,parse_words(rows,20))
    def test_time_rounding(self):
        self.assertEqual(stamp(59.9999),"00:01:00,000")
    def test_animation_bookmark(self):
        p=plan();words=fixture_words(p)
        self.assertEqual(animation_bookmarks(words,{"reveal":0},20),{"reveal":.1})
        with self.assertRaises(ValueError): animation_bookmarks(words,{"missing":999},20)
    def test_light_cone_script(self):
        p=json.loads((ROOT/"projects/light-cone-causality/script.json").read_text())
        self.assertEqual(validate_script(p)["duration"],32)
        self.assertEqual(p["mode"],"visual-only")
        a,s=export(p,[])
        self.assertNotIn("Dialogue:",a);self.assertEqual(s,"")
    def test_caption_cli_exports(self):
        with tempfile.TemporaryDirectory() as d:
            d=Path(d); w=d/"words.json";w.write_text(json.dumps(fixture_words(plan())))
            subprocess.run(["python",str(ROOT/"scripts/caption_short.py"),"captions",str(ROOT/"examples/production/script.json"),str(w),str(d)],check=True,capture_output=True)
            self.assertIn("Dialogue:",(d/"captions.ass").read_text())
            self.assertIn("Watch the slope.",(d/"captions.srt").read_text())

@unittest.skipUnless(shutil.which("ffmpeg"), "requires FFmpeg")
class CaptionRenderSmoke(unittest.TestCase):
    def test_libass_render(self):
        # Purely visual synthetic fixture; no audio or audio-processing operations.
        a,_=export(plan(),parse_words(fixture_words(plan()),20))
        with tempfile.TemporaryDirectory() as d:
            d=Path(d);(d/"captions.ass").write_text(a)
            subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","color=c=0x101729:s=270x480:r=15:d=1","-vf","ass=captions.ass","-ss","0.2","-frames:v","1","caption.png"],cwd=d,check=True)
            self.assertGreater((d/"caption.png").stat().st_size,100)
