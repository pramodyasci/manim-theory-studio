"""Optional isolated analysis adapters; no synthesis, model download or paid API implicit."""
from pathlib import Path

def transcribe_local(path, model_directory):
    """Use a locally provisioned faster-whisper model; never auto-download."""
    model=Path(model_directory)
    if not model.is_dir():
        raise ValueError("provide locally installed faster-whisper model directory")
    from faster_whisper import WhisperModel
    engine=WhisperModel(str(model.resolve()),device="cpu",compute_type="int8",local_files_only=True)
    segments,_=engine.transcribe(str(path),word_timestamps=True,language="en")
    return [{"text":w.word.strip(),"start":w.start,"end":w.end} for seg in segments for w in (seg.words or [])]

def beats_local(path):
    """Return detected beat times for already authorized audio (not a music generator)."""
    import librosa
    y,sr=librosa.load(str(path),mono=True)
    _,frames=librosa.beat.beat_track(y=y,sr=sr)
    return [float(t) for t in librosa.frames_to_time(frames,sr=sr)]

def read_whisper_words(data):
    """Import Whisper/WhisperX/Stable-TS JSON after human transcript correction."""
    return [{"text":w.get("word",w.get("text")),"start":w["start"],"end":w["end"]}
            for segment in data["segments"] for w in segment["words"]]

def animation_bookmarks(words, anchors, duration):
    """Map unique named animation cues to measured word starts (zero-based indexes).
    Use elapsed-time deltas to schedule the existing Manim animations, not estimated speech.
    """
    from .captions import parse_words
    parsed=parse_words(words,duration)
    result={}
    for name,index in anchors.items():
        if not isinstance(name,str) or not name.strip() or type(index) is not int or not 0<=index<len(parsed):
            raise ValueError("invalid animation bookmark")
        result[name]=parsed[index].start
    return result
