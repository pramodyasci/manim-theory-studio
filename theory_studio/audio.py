"""FFmpeg audio post-production: mix only supplied, authorized source stems."""
from pathlib import Path
import hashlib
import json
import subprocess
import tempfile
from .scriptwriting import number, nonempty

ROLES={"narration","music","sfx"}

def sha256(path):
    with open(path,"rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def validate_assets(manifest, directory, mode, duration):
    root = Path(directory).resolve()
    assets = []
    for asset in manifest["assets"]:
        role = asset["role"]
        if role not in ROLES:
            raise ValueError("unknown audio role")
        raw = Path(asset["path"])
        path = (root/raw).resolve()
        if raw.is_absolute() or not path.is_relative_to(root) or not path.is_file():
            raise ValueError("asset must exist inside supplied asset directory")
        for field in ("source","rights","sha256"):
            nonempty(asset.get(field),field)
        if asset["authorized"] is not True or sha256(path)!=asset["sha256"]:
            raise ValueError("audio authorization/hash missing or mismatched")
        offset = number(asset.get("offset",0))
        gain = number(asset.get("gain_db",0))
        if not 0 <= offset < duration or not -60 <= gain <= 6:
            raise ValueError("invalid offset or gain")
        assets.append(dict(asset,path=path,offset=offset,gain_db=gain))
    roles = [a["role"] for a in assets]
    wanted = {"silent":set(),"narrated":{"narration"},"music-led":{"music"},"narrated-music":{"narration","music"}}[mode]
    if set(roles)-{"sfx"} != wanted or (mode=="silent" and assets) or any(roles.count(r)>1 for r in ("narration","music")):
        raise ValueError("assets do not match approved mode; supply one narration/music stem as required")
    return assets

def probe(path):
    p=subprocess.run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(path)],check=True,capture_output=True,text=True)
    return json.loads(p.stdout)

def mix_filter(assets,duration):
    """Normalize input channels, place cues, duck music under voice, then normalize mix."""
    filters=[]; by_role={r:[] for r in ROLES}
    for i,a in enumerate(assets,1):
        label=f"a{i}"
        filters.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={a['gain_db']:g}dB,adelay={round(a['offset']*1000)}:all=1,apad,atrim=duration={duration:g}[{label}]")
        by_role[a["role"]].append(label)
    voice=by_role["narration"]
    music=by_role["music"]
    if voice and music:
        filters.append(f"[{voice[0]}]asplit=2[voice][side]")
        filters.append(f"[{music[0]}][side]sidechaincompress=threshold=0.04:ratio=6:attack=20:release=350[ducked]")
        labels=["voice","ducked"]+by_role["sfx"]
    else:
        labels=voice+music+by_role["sfx"]
    joined="".join(f"[{x}]" for x in labels)
    filters.append(f"{joined}amix=inputs={len(labels)}:normalize=0:duration=longest,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,atrim=duration={duration:g}[mix]")
    return ";".join(filters)

def finish(video,output,assets,duration,ass=None):
    """Burn supplied captions and replace (not silently retain) any input audio.
    Unauthored gaps stay silent. No audio synthesis; all non-silent samples come from assets.
    """
    video,output=Path(video).resolve(),Path(output).resolve()
    if video==output or output.exists():
        raise ValueError("choose a new output file")
    info=probe(video)
    if not any(s["codec_type"]=="video" for s in info["streams"]):
        raise ValueError("input must contain video")
    if abs(float(info["format"]["duration"])-duration)>0.25:
        raise ValueError("video length differs from approved script")
    for a in assets:
        if not any(s["codec_type"]=="audio" for s in probe(a["path"])["streams"]):
            raise ValueError("asset has no audio stream")
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="theory-finish-") as temp:
        tmpout=Path(temp)/"result.mp4"
        cmd=["ffmpeg","-hide_banner","-loglevel","error","-nostdin","-i",str(video)]
        for a in assets:
            cmd+=["-i",str(a["path"])]
        if assets:
            cmd+=["-filter_complex",mix_filter(assets,duration),"-map","0:v:0","-map","[mix]","-c:a","aac","-b:a","192k"]
        else:
            cmd+=["-map","0:v:0","-an"]
        if ass:
            (Path(temp)/"captions.ass").write_text(ass,encoding="utf-8")
            cmd+=["-vf","ass=captions.ass","-c:v","libx264","-crf","18","-preset","fast","-pix_fmt","yuv420p"]
        else:
            cmd+=["-c:v","copy"]
        cmd+=["-t",str(duration),"-movflags","+faststart",str(tmpout)]
        subprocess.run(cmd,cwd=temp,check=True)
        import shutil
        shutil.copyfile(tmpout,output)
    return {"output":str(output),"sha256":sha256(output),"assets":len(assets),"audio_target_lufs":-16 if assets else None,"manual_review_required":True}
