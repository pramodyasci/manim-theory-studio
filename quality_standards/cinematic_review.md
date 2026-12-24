# Cinematic Review Standard — Mathematics & Physics Shorts

This studio standard targets high-quality native-portrait short videos for YouTube Shorts and Facebook Reels. It is a project acceptance policy, not an assertion of either platform's current eligibility/overlay rules. Platform UI layouts vary by device/app; verify the actual upload preview before publication.

## Delivery and drafts

| Attribute | Preview (draft) | Final (delivery target) |
|---|---|---|
| Composition | Native vertical 9:16 | Native vertical 9:16 |
| Encoded pixels | 540×960 | 1080×1920 |
| Frame rate | 15 fps | 30 fps |
| Duration | 20–60 s default | 20–60 s default (exception requires owner approval) |
| Container | MP4 | MP4 |
| Video | H.264, yuv420p, square pixels | H.264, yuv420p, square pixels |
| Sound | May be silent | Silent by design or explicitly authorized audio plan |

Do not upscale a low-resolution preview and label it a native final render. A rendered verification sample outside these targets may be inspected, but cannot pass the final profile.

## Portrait layout

- Compose directly at native 9:16. Use the mathematically meaningful visual as the dominant focal point. Avoid horizontal layouts forced into narrow mobile frames.
- Internal conservative starting safe zone: keep essential titles, equations, labels, captions and data inside the central rectangle x=10–82% and y=12–78% of the encoded image, with extra space to the right and below for typical interactive UI. Coordinates are from upper left. Treat this as a studio composition guide, not an official guarantee or exact mask. Large nonessential visuals can extend beyond it. Adjust for content and inspect platform preview.
- Keep one primary text element at each beat. If captions are used, aim for short phrases in 1–2 lines, separated from graphs and equations. A starting target is ≥50 px final for important caption glyphs and ≥40 px for secondary labels; mathematical notation needs a separate phone-scale legibility check. Avoid text shrink-to-fit as a substitute for editing.
- Check at 100% and at a roughly 360 px-wide phone-sized preview, not only full-screen desktop. White/bright text against dark areas, or another clear contrast strategy. Don't encode meaning in colour alone; e.g., different line styles, labels or shapes.
- Keep axes, units, coordinate labels and visual legends physically interpretable. Mathematical annotation must not drift, get clipped or overlap other scene geometry when the camera changes.

## Short-form beat design

1. **0–2 s — Hook:** show the phenomenon, surprising transformation, paradox or question visually. No intro splash.
2. **2–8 s — Establish:** define relevant quantities, direction, assumption, scale or object. Give a stable visual reference and one focal point.
3. **8–25 s — Discovery:** build through a few purposeful motion beats (e.g., cross-section, orbital change, camera push-in, graph transform, equation revealing structure). Each change answers a question or advances an inference. Motion is a tool, not decoration.
4. **Last 3–6 s — Insight:** reveal the key relationship, meaning or implication; leave enough time to read. Use a continued tiny purposeful motion, a final transformation, or a motivated cut. Avoid a frozen sign-off.

Intervals are flexible, not universal. Let scientific complexity and explanatory clarity decide exact timings.

## Cinematic camera and animation quality

- A wide establishing view gives context. A detail or follow shot focuses on the next conceptual step, and a return/contrasting angle explains what changed. For a 3D scene, a meaningful second viewpoint helps distinguish genuine depth from projection; use overhead/side/reverse views only where they reveal new information.
- Use easing with zero endpoint velocity when appropriate, consistent motion direction and deliberate speed. Avoid constant uncontrolled camera spin, disorienting fast reversals, unnecessary crash zooms, jump cuts concealing discontinuities, or cropping the reference object during transitions.
- Maintain a clear subject and scale. Use screen-fixed readouts where appropriate, while ensuring position and orientation relative to the underlying geometry remain interpretable.
- Limit clutter, heavy gradients, decorative particles, meaningless shadows and excessive effects. Cairo may provide effective stylized shading; do not claim lens bokeh, true depth of field or motion blur unless actually rendered and verified.
- Prefer smooth meaningful movement. As a heuristic, review any ~1.5 seconds of near-static frames. A deliberate mathematical pause for reading is acceptable if it remains visually engaging and serves the explanation. Do not force meaningless movement to evade a detector.
- Verify moving quantities against the scientific claim ledger, especially if the camera creates an illusion of changing physical slope, direction or speed.

## Scoring (100-point cinematic review)

| Dimension | Points | Key checks |
|---|---:|---|
| Hook and beat architecture | 20 | First-frame focal point, timely payoff, coherent progression |
| Cinematic direction and camera motivation | 25 | Framing, view choice, spatial clarity, easing, camera continuity |
| Animation and motion quality | 25 | Smooth meaningful changes, controlled transforms, no distracting artifacts |
| Mobile design, typography and explanatory clarity | 20 | Readable labels, usable safe area, visual hierarchy, contrast, chart accuracy |
| Technical hygiene | 10 | Correct profile, decode, no layout glitches, audio plan, exact final artifact |

The table gives a raw cinematic score out of 100. For the project’s combined quality gate, convert it to the cinematic contribution out of 70 using **raw score × 0.70** (e.g., 90 raw = 63/70). The science examiner independently contributes up to 30 points and must score at least 27/30. Require raw cinematic ≥90 (≥63/70), science ≥27/30, combined ≥90/100, no critical findings, and distinct independent reviewer identities. Scientific review remains mandatory even when the raw cinematic score is 100. The cinematic reviewer must not also be the science reviewer or approve their own production work.

### Hard-gate failures (requiring revision)

- Technical QA failure for target profile, corruption, unintended blanks/glitches, significant clipped/overlapping or illegible essential content.
- Scientific meaning distorted by mismatched perspective, labels, motion, unjustified scale or misleading animation.
- No intelligible hook/payoff; arbitrary long freezes or uncontrolled camera movement.
- Unauthorized material, unapproved audio, copying a protected creative work, or unapproved channel publishing.
- No visual review of the exact final render, missing science approval, or missing owner authorization for publishing.

## Automated QA versus human/visual verification

`scripts/qa_video.py` uses ffprobe, a full decoded video-stream scan, and a low-resolution luma motion heuristic. A correct profile and successful decode are technical checks only. Slow motion and near-black content may produce flags even when desirable; tiny but important motion or very brief artifacts may be missed. Watch all flagged intervals and the rest of the actual video. Check caption/label clipping and mobile readability manually; no detector can establish truth, aesthetics, engagement, platform compliance, or publishing approval.

Retain a timestamped review (preview separately from final), file hash, repository revision, command and science review. Keep actual MP4/QA report and reviews aligned with one another.

### Caption and finished-video checks (v0.6)
Never overlap old and new explanatory cards in the same screen lane. Check labels and equations during actual camera moves, not only settled screenshots. Keep speech subtitles separated from mathematical HUD text. Use measured Muse timestamps and inspect the exact final MP4 at normal speed and phone scale. Muse owns all audio production; if the delivered MP4 has sound, review intelligibility, sync, appropriateness and rights as part of finished-video quality. Do not claim quality from a silent preview.

## Required reference-inspired quality checks
Apply [the Via Brevis visual playbook](../docs/reference_style_playbook.md) to every new short. Record recipe ID, actual timestamps for hook/payoff, mathematical synchronization between visual and formula, semantic color/label consistency, mobile-safe composition, camera motivation, meaningful continuous motion, and originality. For paired views, check matched data/scale/time. Mark each reference-quality check pass/fail/not applicable with evidence and explain any not-applicable item. Separate production defects from reusable-library limitations. Any critical finding blocks approval under the existing gate; no numerical bonus or waiver. Aesthetic assessment requires playback of the exact preview and final artifacts.
