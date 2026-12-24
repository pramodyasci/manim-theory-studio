"""Original subtitle adapter on FFmpeg/libass ASS primitives; no third-party styles copied."""
from dataclasses import dataclass
import re
import unicodedata
from .scriptwriting import number, validate_script
from .shorts import PortraitSafeZone

@dataclass(frozen=True)
class Word:
    text: str
    start: float
    end: float

def parse_words(rows, duration):
    words = []
    last = 0.0
    for row in rows:
        text = row["text"].strip()
        start, end = number(row["start"]), number(row["end"])
        if not text or any(c in text for c in "\\{}\n\r") or any(unicodedata.category(c).startswith("C") for c in text):
            raise ValueError("invalid caption token or ASS markup")
        if start < last - 0.001 or start < 0 or end <= start or end > duration + 0.001:
            raise ValueError("word timestamps overlap or exceed duration")
        if len(text) > 24 or round(end*100) <= round(start*100):
            raise ValueError("caption token too long or too short for ASS; correct transcript")
        words.append(Word(text, start, end))
        last = end
    return words

def scientific_transcript_tokens(text):
    """Conservative transcript comparison, not a mathematical equivalence test.

    Keep token boundaries, numbers, signs, mathematical punctuation, exponents,
    and case-sensitive short symbols. Only normalize obvious prose words and
    typographic variants. Write formulas/units as spoken words in narration;
    ambiguous transcription differences must be corrected and reviewed, not
    silently accepted. NFC preserves superscripts (unlike NFKC).
    """
    text = unicodedata.normalize("NFC", text).replace("−", "-").replace("’", "'")
    normalized = []
    for token in text.split():
        # Ordinary prose, excluding short symbols, mixed case, all-caps units
        # or acronyms, and tokens containing mathematical syntax. In particular
        # never remove an exclamation mark that could mean factorial.
        match = re.fullmatch(r"([A-Za-z]{3,}(?:'[A-Za-z]+)?)[.,?;:]?", token)
        if match:
            word = match.group(1)
            if word.islower() or (word[0].isupper() and word[1:].islower()):
                token = word.lower()
        normalized.append(token)
    return tuple(normalized)

def groups(plan, words):
    """Group actual timestamps within each spoken beat, never across a camera cut."""
    validate_script(plan)
    result = []
    for beat in plan["beats"]:
        inside = [w for w in words if w.start >= beat["start"] - 0.001 and w.end <= beat["end"] + 0.001]
        crossing = [w for w in words if w.start < beat["end"] - 0.001 and w.end > beat["start"] + 0.001 and w not in inside]
        if crossing:
            raise ValueError("word crosses a beat boundary; retime the storyboard")
        if not beat.get("narration") and inside:
            raise ValueError("speech in a non-narrated beat")
        if beat.get("narration") and not inside:
            raise ValueError("missing actual timestamps for narrated beat")
        if beat.get("narration"):
            if scientific_transcript_tokens(" ".join(w.text for w in inside)) != scientific_transcript_tokens(beat["narration"]):
                raise ValueError("timestamp transcript differs from approved script; correct and review")
        if beat["caption_style"] == "none":
            continue
        current = []
        for word in inside:
            if current and (len(current) >= 5 or len(" ".join(w.text for w in current+[word])) > 20
                            or word.start-current[-1].end > .55 or word.end-current[0].start > 2.8):
                result.append((beat, current))
                current = []
            current.append(word)
        if current:
            result.append((beat, current))
    return result

def stamp(t, ass=False):
    unit = 100 if ass else 1000
    n = round(t*unit)
    secs, frac = divmod(n, unit)
    mins, secs = divmod(secs, 60)
    hours, mins = divmod(mins, 60)
    return f"{hours}:{mins:02}:{secs:02}.{frac:02}" if ass else f"{hours:02}:{mins:02}:{secs:02},{frac:03}"

def export(plan, words):
    """SRT accessibility track + live-word ASS. Named lanes reserve safe areas.
    Visual overlap remains a full-render review item, not solved by margins alone.
    """
    zone = PortraitSafeZone()
    width, height = 1080, 1920
    left, right = round(zone.left_margin*width), round(zone.right_margin*width)
    top, bottom = round(zone.top_margin*height)+28, round(zone.bottom_margin*height)+28
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Bottom,DejaVu Sans,48,&H00FFFFFF,&H00FFFFFF,&H00101828,&H80101828,-1,0,0,0,100,100,0,0,1,3,1,2,{left},{right},{bottom},1
Style: Top,DejaVu Sans,48,&H00FFFFFF,&H00FFFFFF,&H00101828,&H80101828,-1,0,0,0,100,100,0,0,1,3,1,8,{left},{right},{top},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ass, srt = [], []
    for i, (beat, group) in enumerate(groups(plan, words), 1):
        plain = " ".join(w.text for w in group)
        start, end = group[0].start, group[-1].end
        srt.append(f"{i}\n{stamp(start)} --> {stamp(end)}\n{plain}\n")
        style = beat["caption_lane"].capitalize()
        def event(a,b,line):
            if round(b*100)>round(a*100):
                ass.append(f"Dialogue: 0,{stamp(a,True)},{stamp(b,True)},{style},,0,0,0,,{line}")
        def marked(active=None):
            keywords = {str(k).casefold().strip(".,?!") for k in beat.get("keywords",[])}
            return " ".join(
                r"{\c&H00E6E15C&}"+w.text+r"{\c&H00FFFFFF&}"
                if (beat["caption_style"]=="word" and k==active) or
                   (beat["caption_style"]=="keyword" and w.text.casefold().strip(".,?!") in keywords)
                else w.text for k,w in enumerate(group))
        if beat["caption_style"]=="word":
            for k,w in enumerate(group):
                event(w.start,w.end,marked(k))
                if k+1<len(group):
                    event(w.end,group[k+1].start,plain)
        else:
            event(start,end,marked())
    return header+"\n".join(ass)+"\n", "\n".join(srt)

# Visual equation labels and anchored labels belong in the Manim scene, not speech subtitles.

def animation_bookmarks(words, anchors, duration):
    """Map named semantic cues to measured clip-relative word starts supplied by Muse."""
    parsed = parse_words(words, duration)
    result = {}
    for name, index in anchors.items():
        if not isinstance(name, str) or not name.strip() or type(index) is not int or not 0 <= index < len(parsed):
            raise ValueError("invalid animation bookmark")
        result[name] = parsed[index].start
    return result
