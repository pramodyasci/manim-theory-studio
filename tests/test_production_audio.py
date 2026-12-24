import copy
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from theory_studio.scriptwriting import validate_script
from theory_studio.captions import parse_words, export, stamp
from theory_studio.audio import sha256, validate_assets, mix_filter, finish, probe
from theory_studio.audio_adapters import read_whisper_words, animation_bookmarks

ROOT=Path(__file__).resolve().parents[1]
def plan():
    return json.loads((ROOT/"examples/production/script.json").read_text())

def fixture_words(p):
    # Synthetic timings for testing only, NOT narration-alignment evidence.
    words=[]
    for b in p["beats"]:
        tokens=b["narration"].split()
        for i,w in enumerate(tokens):
            start=b["start"]+.1+i*(b["end"]-b["start"]-.2)/len(tokens)
            words.append({"text":w,"start":start,"end":start+.24})
    return words

class ProductionTests(unittest.TestCase):
    def test_valid_script(self):
        self.assertEqual(validate_script(plan())["duration"],20)
    def test_script_gaps(self):
        p=plan();p["beats"][1]["start"]+=.2
        with self.assertRaises(ValueError):validate_script(p)
    def test_script_citations(self):
        p=plan();p["claims"][0]["source"]=""
        with self.assertRaises(ValueError):validate_script(p)
    def test_script_bad_claims(self):
        p=plan();p["beats"][1]["claim_ids"]=["missing"]
        with self.assertRaises(ValueError):validate_script(p)
    def test_silence_conflict(self):
        p=plan();p["mode"]="silent"
        with self.assertRaises(ValueError):validate_script(p)
    def test_caption_formats(self):
        p=plan();a,s=export(p,parse_words(fixture_words(p),20))
        self.assertIn("Style: Top",a);self.assertIn("Style: Bottom",a)
        self.assertIn(r"{\c&H00E6E15C&}",a);self.assertIn("Watch the slope.",s)
        self.assertIn("00:00:00,100",s)
    def test_transcript_mismatch(self):
        p=plan();rows=fixture_words(p);rows[0]["text"]="Wrong"
        with self.assertRaises(ValueError):export(p,parse_words(rows,20))
    def test_caption_injection(self):
        with self.assertRaises(ValueError):parse_words([{"text":"{evil}","start":0,"end":1}],20)
    def test_caption_overlap(self):
        with self.assertRaises(ValueError):parse_words([{"text":"a","start":0,"end":1},{"text":"b","start":.5,"end":2}],20)
    def test_caption_boundary(self):
        p=plan();rows=fixture_words(p);rows[2]["end"]=2.05
        with self.assertRaises(ValueError):export(p,parse_words(rows,20))
    def test_time_rounding(self):
        self.assertEqual(stamp(59.9999),"00:01:00,000")
    def test_whisper_adapter(self):
        self.assertEqual(read_whisper_words({"segments":[{"words":[{"word":"a","start":0,"end":.2}]}]}),[{"text":"a","start":0,"end":.2}])
    def test_animation_bookmark(self):
        p=plan(); words=fixture_words(p)
        self.assertEqual(animation_bookmarks(words,{"reveal":0},20),{"reveal":.1})
        with self.assertRaises(ValueError): animation_bookmarks(words,{"missing":999},20)
    def test_assets(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"sample";f.write_bytes(b"fixture")
            a={"role":"narration","path":"sample","source":"test","rights":"test fixture","authorized":True,"sha256":sha256(f)}
            assets=validate_assets({"assets":[a]},d,"narrated",20)
            self.assertEqual(assets[0]["path"],f)
            for change in ({"authorized":False},{"sha256":"bad"},{"path":"../sample"},{"gain_db":float("nan")}):
                with self.assertRaises(ValueError):validate_assets({"assets":[a|change]},d,"narrated",20)
            with self.assertRaises(ValueError):validate_assets({"assets":[a]},d,"silent",20)
            self.assertEqual(validate_assets({"assets":[]},d,"silent",20),[])
    def test_duck_graph(self):
        a=[{"role":"narration","gain_db":0,"offset":0},{"role":"music","gain_db":-18,"offset":0},{"role":"sfx","gain_db":-6,"offset":2}]
        graph=mix_filter(a,20)
        self.assertIn("sidechaincompress",graph);self.assertIn("adelay=2000",graph);self.assertIn("loudnorm",graph)

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"requires FFmpeg")
class FFmpegSmoke(unittest.TestCase):
    def test_real_caption_render_and_silent_mix(self):
        # Synthetic black video and silence only: verifies codecs/filters, not cinematic quality.
        p=plan()
        ass,_=export(p,parse_words(fixture_words(p),20))
        with tempfile.TemporaryDirectory() as d:
            d=Path(d);v=d/"input.mp4";wav=d/"silence.wav";out=d/"out.mp4"
            subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","color=c=0x101729:s=270x480:r=15:d=20","-c:v","libx264","-pix_fmt","yuv420p",str(v)],check=True)
            subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t","2",str(wav)],check=True)
            assets=[{"path":wav,"role":"narration","gain_db":0,"offset":0},{"path":wav,"role":"music","gain_db":-18,"offset":0}]
            report=finish(v,out,assets,20,ass)
            self.assertEqual(report["sha256"],sha256(out))
            streams=probe(out)["streams"]
            self.assertEqual({s["codec_type"] for s in streams},{"audio","video"})
            self.assertAlmostEqual(float(probe(out)["format"]["duration"]),20,delta=.15)
            subprocess.run(["ffmpeg","-v","error","-i",str(out),"-f","null","-"],check=True)
            silent=d/"silent.mp4";finish(v,silent,[],20)
            self.assertEqual({s["codec_type"] for s in probe(silent)["streams"]},{"video"})
