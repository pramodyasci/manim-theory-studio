# Independent review — v0.5 LightConeShort baseline (2026-12-24)

Source commit: `1545d249f3dbd31e007cdced9f83d480164b1ddc`
CI: https://github.com/pramodyasci/manim-theory-studio/actions/runs/51582848279
Retrieved artifact 17767510579 (LightConeShort-preview.mp4).
MP4 SHA-256: `9610792c01d72c55ce90d6b9867214f6c3945e4f13c39cf1fc0d3441ca1ac982`
540×960, 15 fps, 32.133 s, H.264/yuv420p; technical QA passed; no audio stream. It is the studio's silent preview, not a Muse submission, final render, or approved publication.

## Science Examiner — source and sampled-frame review
- Independently reviewed numerical geometry/claim source and 64 decoded frame samples at 0.5-second spacing (not uninterrupted real-time playback).
- Correct common ct=1.5, r_A=0.5, r_B=1.5, r_C=2; only possible timelike/light paths shown. No false superluminal path. Equations correct when readable.
- **Hold actual-video gate:** ~4.5–7.5, 9.5–12, 13.5–15.5, 18–19, 21.5–23, 25–27, 28.5–31 s: old/new scientific captions and equations superimpose; scientific meaning becomes illegible.
- **High:** ~11–31 s past cone rim overlaps bottom explanation; ~16–18 s near-overhead comparison weakens time-axis orientation.
- **Medium:** small time-axis label, no direct event identifiers or quantitative comparison.
- Additional reusable blocker: the v0.5 transcript comparison stripped non-word characters; it accepted a dropped minus in −1.5 and dropped decimal in 1.5. Correct using strict scientific-token preservation with regression cases.
- Structural script validation is not source verification. Actual silent video no narration/music to evaluate.

## Cinematic Quality Examiner — independent sampled-frame review
- Independently reviewed 1 Hz contact sheet spanning the full file and technical QA decode. No claim of uninterrupted playback or a final video approval.
- **Diagnostic 60/100 raw (42/70)**, revision required; this is not a formal final score.
- **Critical readability:** 5–6, 10–11, 14–16, 18–19, 21–22, 25–26, 28–30 s overlapping cards from long simultaneous fade-ins/fade-outs.
- **High:** hook dominated by slow axis setup 0–4.5 s; QA sampled near-static candidates 0–2 and 2.5–4.5 s (not confirmed frozen footage).
- **High:** ~11–31 s geometry intersects footer, especially 15–17 s; oversized hook heading persists throughout; final takeaway fully legible only toward the last second.
- **High:** ~17–28 s orbit distracts from comparing common-time radial distances; one stable view and direct event identifiers will communicate better.
- Strengths: consistent cyan/magenta science aesthetic, genuine 3D geometry and distinct causal paths, no near-black candidates or static end-card.
- Audio: deliberately silent baseline, no audio-sync/music/narration judgment possible.

## Correction plan
1. Replace fixed-in-frame HUD captions at semantic cuts with native Manim unregister/remove/add calls; no long overlapping fades.
2. Start ring motion in first beat; replace the large opening title with a compact topic header.
3. Reframe diagram away from footer; fade out past cone and outer rim after their explanation; stable common-time camera for A/B/C, contrasting final view.
4. Direct A/B/C markers and numerical inequalities; actual spoken scientific tokens preserved in captions.
5. Muse owns external audio production; submit approved script, measured caption timestamps and exact externally finished MP4 for review. Bind the final MP4 and source revision through the existing evidence gate.
6. Render revised preview in CI, inspect actual frames/playback and require fresh independent science and cinematic reviews before any approval. No final score or merged update is implied here.
