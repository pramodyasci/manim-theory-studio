# Scientific video scripts, captions and Muse handoff

Manim Theory Studio is the visual production and scientific quality library for Via Brevis. Muse owns all voice, music, sound effects, and audio assembly outside this repo. No audio generation, acquisition, model installation, transcription, beat analysis, ducking, mixing or normalization is implemented here. Muse supplies the final composed MP4 and, when captions are wanted, real clip-relative word timestamps. Do not add paid services or assets without owner approval.

## 1. Research and write the script

Use the [example script](../examples/production/script.json) and [light-cone script](../projects/light-cone-causality/script.json). Use an original idea, a visible hook in 1–2 s, purposeful 3D geometry/camera motion, precise claims, assumptions, sources and limitations. The validator checks structure, claim coverage and contiguous 20–60 second beats; it cannot verify scientific truth. The Science Examiner checks the source and actual rendered explanation. Use modes visual-only (no spoken text) or spoken-script (written narration text handed to Muse). Legacy silent/narrated aliases remain available for script compatibility; do not infer the audio of the final video from them.

```bash
python scripts/caption_short.py validate examples/production/script.json
python scripts/caption_short.py validate projects/light-cone-causality/script.json
```

## 2. Captions and measured word cues

Muse exports the actual approved text and clip-relative word starts/ends in this generic JSON schema. Example structure only; never invent actual timings:
```json
[{"text":"Watch","start":0.10,"end":0.32},{"text":"the","start":0.32,"end":0.50},{"text":"slope.","start":0.50,"end":0.80}]
```
Provide timings for all spoken beats, even if a beat uses no rendered speech captions. Match wording to the script, including signs, numbers and units. No overlapping times, misaligned beat boundaries, guessed timestamps or ASS control markup. Scientific transcript comparisons preserve signs, decimals, exponents, operators, short symbol case and token boundaries; ambiguous mismatches require correction. Use words such as "minus one point five" when writing a spoken script.

```bash
python scripts/caption_short.py captions examples/production/script.json private/words.json private/captions
```
Exports captions.ass (animated word/keyword emphasis and plain styles) plus captions.srt. Muse can apply those files in its own final production workflow. This repo does not alter audio or mux tracks. Math notation and object-attached labels remain native Manim MathTex/shape components, not speech strings.

Optional named visual cue positions from a JSON mapping such as {"reveal": 3} (zero-based word indexes):
```bash
python scripts/caption_short.py bookmarks examples/production/script.json private/words.json private/anchors.json
```
Schedule visual changes at the measured cue times. Reserve the caption lane, avoid covering plotted objects, and choose calm text when diagrams demand attention.

## 3. Reusable fixed-frame educational cards

Use theory_studio/hud.py's replace_fixed_hud(scene, old, new) for exclusive same-lane card replacement at semantic cuts. It removes and unregisters the previous overlay before adding the next with Manim's native fixed-frame API; do not crossfade two cards in the same lane throughout long camera glides. Verify actual rendered frames around each cut. The light-cone scene uses a compact topic heading after the hook, a stable camera for comparing A/B/C events at common ct and a contrasting final reveal. Keep important geometry distinct from caption lanes as camera projection changes. A smaller zoom alone is not proof of layout.

## 4. Exact finished-video review

Render a native portrait preview and inspect actual display on mobile. Muse assembles the final video externally, adds captions as appropriate, and delivers the actual composed MP4 to the two independent reviewers. Run scripts/qa_video.py on the delivered MP4, record its hash and source revision with scripts/project_evidence.py, then use scripts/project_status.py. Review the real words, scientific claims, typography, motion, contrast, timing and viewer clarity. The Cinematic Examiner evaluates the completed video, including any audio Muse supplied; this is assessment, not audio production. Any change to the final MP4 invalidates its prior review. No automatic publishing. Owner alone approves the exact final version.

Private media and unreleased material must stay in authorized storage, not the public repo. Use only original or owner-authorized audio/video; Muse owns provenance and rights checks for its external assets. The repository can be operated without an audio provider, paid API or voice model. Its optional captions are simply visual assets derived from user/Muse-supplied text/timestamps.
