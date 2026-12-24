# v0.4–0.5 — Scientific script, sound direction and subtitle production

The studio uses a human/agent-authored concept brief. This is a reusable structured workflow and executable validation/post-production engine, not a standalone AI model that researches, writes or speaks unaided. No API key or paid subscription is required by the core. Original voice, music and sound effects are created via the approved Sound workflow when requested, or imported from an authorized library. The repo does not synthesize music, voices or effects, fetch audio, or supply stock tracks. Missing required assets block finishing; a deliberately silent plan has no audio stream.

## 1. Write and approve the script
Read [the JSON example](../examples/production/script.json) and [agent workflow](../agents/collaboration_protocol.md). The example is an original script blueprint, not a completed derivative video. Use 20–60 seconds; at most one central insight. Hook in 1–2 seconds; create curiosity with a visible mathematical effect, not misleading clickbait. For an intermediate student, introduce assumptions, then develop the equation, visual transformation and payoff. A claim ledger records a source or mathematical derivation, assumptions and limitations; the science examiner independently checks each against both words and images. Never fabricate citations. The speech-rate warning is only an estimate.

Every beat contains timestamps, claim IDs, narration, visual direction, camera, motion, caption style/lane; timeline must be continuous and each claim used. Choose category-based music direction and mode deliberately:
- silent: no audio, optional Manim math/label text.
- narrated: authorized voice (+ optional sound effects).
- music-led: authorized music (+ optional sound effects), no speech.
- narrated-music: authorized voice and music (+ optional effects).

```bash
python scripts/finish_short.py validate examples/production/script.json
```

## 2. Import and align actual audio
Put the assets outside the public repo or in a private local project folder. Create an assets.json in the directory with your media:
```json
{"assets":[{"role":"narration","path":"voice.wav","source":"Owner-authorized narration","rights":"Owner-approved use and distribution","authorized":true,"sha256":"REPLACE_WITH_ACTUAL_SHA256","offset":0,"gain_db":0}]}
```
For every stem preserve provenance, license scope, source and SHA-256. Multiple SFX offsets are allowed; one voice and one music stem per short. Use 0 offset for full-length narration unless the approved word timestamps also include its offset. Trim and fade only existing material; no loops/reconstructions of missing music. Plan music cues around the mathematical reveal, avoid a loud or distracting background, allow pauses. Recommend initial music gain -18 dB relative to the source, adjust by listening. The ducking threshold, mix target (-16 LUFS / -1.5 dBTP), and limiter behavior are studio starting values, not platform mandates or guaranteed measured targets. Review the actual mixed output with FFmpeg EBU R128 meters and listen on phone speakers. No artificial sound in a silent plan.

Optional speech and beat analysis uses a separate environment; install and verify it on your hardware before adopting. The versions in requirements-audio-analysis.txt were found on PyPI, but this development environment did not load the packages/models. Provide a locally downloaded, licensed model yourself; no implicit network or API usage.
```bash
python -m venv .audio-venv
source .audio-venv/bin/activate
python -m pip install -r requirements-audio-analysis.txt
python scripts/finish_short.py analyze words private/assets.json examples/production/script.json 0 --model-dir /path/to/local/model > private/words.json
python scripts/finish_short.py analyze beats private/assets.json examples/production/script.json 1 > private/music-beats.json
```
The second analysis command assumes that the manifest contains a second authorized audio asset and the script mode allows music. Faster-whisper CPU INT8 is an optional baseline (small model preferred); Stable-TS and WhisperX can be run separately as more involved alignment candidates. Import their compatible word-timestamp JSON with `python scripts/finish_short.py import-words input.json > private/words.json`. Missing/non-aligned words must be corrected, never invented. Inspect pronunciation, numbers, negatives, technical terms and equations; write narration as the **spoken** expression (e.g., "two x", not "2x"). Correct transcript and review before exporting. Timestamps must be measured from the actual voice; shift for any narration offset. Split/retime beats if measured words cross a boundary.

For animation synchronization, use `theory_studio.audio_adapters.animation_bookmarks(words, {"reveal": 3}, duration)` to map named cues to actual word starts (zero-based index). Schedule Manim scene waits/run_time around those real cue timestamps, not around a guessed words-per-minute clock. Official Manim Voiceover is a future optional recorded-narration integration, not forced into Manim CE 0.22.1.

## 3. Caption styles and safe layout
```bash
python scripts/finish_short.py captions examples/production/script.json private/words.json private/captions
```
- word: highlight just the word being spoken; retain the surrounding phrase; no large bouncing text.
- keyword: select scientific tokens to emphasize in a steady phrase.
- plain: calm high-contrast phrase captions.
- none: use when captions are intentionally absent; keep complete transcript where accessibility calls for it.
- Equation captions use native Manim MathTex, not speech-caption strings. Preserve signs, indices, Greek and physical units. Anchor labels to relevant objects or screen-fix them as appropriate, and animate question reveals with existing motion components.
- The ASS exporter uses the existing portrait safe-zone margins with top/bottom lanes. Reserve the selected lane for each beat in the Manim composition. Long scientific tokens require review. SRT sidecar accompanies the ASS overlay. Never treat margins as proof that captions don't cover equations or important objects. Inspect full preview and final, at phone scale; check against current YouTube/Facebook UI.
- Avoid noisy karaoke effects when a diagram is demanding attention. No need for speech captions during music-led conceptual visuals.

## 4. Finish and review the exact post-produced MP4
Render the Manim portrait preview first. Align the actual narration and any beat cues. The finishing CLI runs FFmpeg on that exact video, burns approved ASS captions and mixes authorized stems. It discards prior embedded audio rather than silently keeping unknown audio. Input length must match script; output must be a new path; no voice/music is added if absent.
```bash
python scripts/finish_short.py finish examples/production/script.json private/assets.json path/to/preview.mp4 private/finished-preview.mp4 --words private/words.json
python scripts/qa_video.py private/finished-preview.mp4 --profile preview --json-out private/qa.json
```
For silent mode use {"assets":[]} and omit --words if all styles are none. The final review gate applies to the **finished MP4**, not its pre-audio Manim render. Preserve exact source commit, script, word timings, asset hashes, final SHA and independent reviews. Re-run QA and obtain new reviews after any edit. Check actual loudness/true peak, audio discontinuities, intelligibility, missing/overlapping captions, alignment to speech, scientific wording and citations. No automatic publishing.

## 5. Responsibilities
- Production engineer: deliver correct data, audio assembly, caption burn and exact artifact hashes.
- Cinematic Director: choose restrained style, test camera-safe placement, music/voice balance, actual cue timing, motion and mobile playback.
- Science Examiner: check spoken and on-screen science, pronunciation, symbols, assumptions and limitations.
- Muse: coordinate these three roles, own script/beat sheet and cue/asset provenance, never self-approve. An audio editor is an optional future distinct role, not a fourth automatically deployed agent.

## Upstream reuse
See [sources/catalog.md](../sources/catalog.md) for upstream libraries and status. Direct reuse is FFmpeg/libass, plus optional faster-whisper/librosa APIs. Other repos are workflow references/alternative integrations; no copied code or wholesale vendoring, no assumption that their models or assets are commercially licensed.
