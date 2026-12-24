# Via Brevis — Reference-inspired visual production standard

**Read before writing a storyboard.** Owner-provided portrait clips are design-quality references, not assets or instructions to reproduce other creators' work. Via Brevis produces original mathematics and theoretical physics explanations. No engineering channel content. Simplify communication, not mathematics.

## What the reference review established

Fourteen provided clips were inspected using sparse, timestamped visual frames. All were 9:16 at 30 fps, approximately 8–26 s long; seven were 360×640 and seven 720×1280. These are observations of the supplied samples, not verification of their authors' claims, animation smoothness at every frame, audio, licenses or audience performance. No reference media, watermark, source artwork, script or recording is distributed here.

| Ref | Observable approach | Reusable visual principle | Do not inherit uncritically |
|---|---|---|---|
| V01 | Astronomical light paths and observer inset | Spatial mechanism plus an observation view; distinct colors for paths | Time-delay claims require a physical model and sources; glow cannot replace geometry |
| V02 | Circular motion connected to two waves | One phase parameter drives circle, point, projection and graph traces | Distinguish phase and time; label axes, exact trig conventions and amplitudes |
| V03 | Moving vehicle, inclined plane/free-body view and formulas | Link visible motion, schematic vectors and live parameters; use for theory, not engineering | Dense algebra and tiny labels; verify frame, friction signs and limiting assumptions |
| V04 | Animated gallery of vector-calculus operators | Pair each symbolic operator with a geometric interpretation | Too many simultaneous ideas on a phone; split into focused episodes |
| V05 | Nested polygon family and animated boundary points | Ordered families, a shared anchor and progressive parameter changes | Do not rely on color alone; clarify interior-angle convention and n |
| V06 | Linked rotating circles, waveform and perspective change | Phase-linked phasors/epicycles, partial sums, purposeful view changes | Distinguish finite approximation from infinite series and discontinuity behavior |
| V07 | Colored gridded quadratic surfaces with moving slices | Render an actual equation-defined surface and meaningful moving sections | Avoid tiny equations in a multi-object grid; split comparison if needed |
| V08 | Orbital trajectories under a displayed force law | Model-driven particle motion, persistent time-bounded trails, subtle spatial reference grid | Numerical method, masses, units and time scale must be stated; one example is not general chaos |
| V09 | Complex exponential viewed from different directions | Make a projection or coordinate relationship visible by changing the camera | A projection is not the equation itself; distinguish parameter axis and complex plane |
| V10 | Solid and corresponding planar integration region, refining subdivision | Same parameter/domain drives region, partitions and integral approximation | Use the correct Jacobian, differential volume and limits; avoid unreadable summation stacks |
| V11 | Festive mathematical motif built from equation labels | An original thematic mathematical reveal can use selective emphasis and progressive assembly | Decorative equations alone are not an explanation; do not copy the motif or branding |
| V12 | Complex contour diagram paired with a 3D surface and integral expression | Synchronize contour state, surface trace and symbolic result | Check what the surface height actually represents, contour orientation and pole conditions |
| V13 | Complex expression and evolving three-dimensional curve/projections | Keep color correspondence stable between component curves and formula tokens | Axis labels and real/imaginary signs must be explicit; use only valid projection geometry |
| V14 | Color-linked sphere and planar coordinate net | Show a transformation in paired domains and expose a meaningful parameter change | Distinguish projection, mapping and singularities; colors do not establish conformality |

Reference clips are mood/technique benchmarks, not scientifically validated lessons. A studio reviewer must judge new original content on its own claims and actual output. Do not reuse other creators' exact arrangement, timings, branding, artwork, music, captions or distinctive shot sequence.

## Choose the technique that teaches the concept

Use one primary recipe per short, optionally combine a second only if it improves the explanation. These are compositional principles, not rigid shot templates. Examples below suggest new lessons rather than remakes.

| Recipe ID | Pattern / original topic ideas | Manim CE / current studio starting point | Mathematical invariant / acceptance |
|---|---|---|---|
| R1 — linked projection | Orthogonal projections, rotating unit vector, circular motion vs oscillation | Axes, ValueTracker, always_redraw, TracedPath, cinematic-wave and FourierConcept | Shared parameter; correct range/scale; projection point and graph value agree at every sample |
| R2 — shape and section | Cross-sections of a cone, saddle direction, level sets | Surface, ParametricFunction, 3D axes, cinematic-saddle, cinematic-wave, reused-surfaces adapters | Slice points lie on the surface and plane; correct domain and degeneracies |
| R3 — mappings and viewpoints | Stereographic projection, linear-map eigenvectors, complex phase | MatrixConcept, cinematic-bloch, camera_plan.py, cinematics.py, 2D/3D axes | Clearly name domains, codomains, singularities, axes and parameter; mapping/projection computed, not aesthetic morph |
| R4 — model and traces | Two-body orbits, phase portraits, interference, wave packets | Model layer, moving points, TracedPath, cinematic-wave and cinematic-cone; search existing CE solvers/visuals before extending | Integrator/solution verified; units/initial conditions stated; trails and playback scale not confused with physical time |
| R5 — diagram and formula | Gradient directional derivative, flux, area-volume transformation | DerivativeConcept, MatrixConcept, MathTex, TransformMatchingTex, HUD lanes | Formula tokens keyed to geometry; signs and limits correct; no equation changes by arbitrary visual interpolation |
| R6 — structured comparison | Compare matrix actions, families of cross-sections, convergence of approximations | VGroup, shared trackers, existing axes/surfaces and HUD helpers | Comparisons at matched scale/time/domain; label each case; use 2 panels maximum by default |
| R7 — mathematical story/reveal | A surprising symmetry, proof by dissection, geometric construction | Existing pure models, Create, matching transforms, motion.py | Each reveal is a necessary inference; result supported by the claim ledger, not decorative equations |

The starting points are real named library examples or built-in APIs, **not** claims that every reference technique has a verified ready-made production component. Existing gallery scenes are proof of component integration, not reference-grade final video. For missing capabilities, follow the reuse-first source/license/version workflow, add numerical tests, render a new original example and record the review. Potential gaps include linked 2D/3D projections, synchronized panel layouts, robust orbital simulation, cross-section families, contour/complex maps, and readable comparison layouts.

## Visual identity and composition

- Work natively in portrait (final 1080×1920, 30 fps). The current release gate remains 20–60 s. Reference micro-videos are shorter; do not mark an 8–19 s experiment final-ready without an owner-approved, independently tested alternative profile. Never pad with a static title/outro merely to meet the default.
- Use studio colors as a starting point (BACKGROUND #081321, INK #EDF5FF, CYAN #51DBE7, GOLD #FFCE76, MAGENTA #EE8EC2). Near-black is appropriate too; use original color assignments, not another channel's exact palette. Use one dominant visual and 1–3 semantic accent colors; reuse the same color/line style/symbol for the same quantity in formulas, paths and diagrams.
- Use restrained mathematical typography (LaTeX MathTex for equations), high contrast, fine but legible grid lines, readable stroke widths. Provide a concise title only if it clarifies the subject. Keep the primary math alive in the visual instead of placing long prose over it.
- Keep essential titles, equation cards, data, captions and labels within the existing conservative mobile safe area x=10–82%, y=12–78% (top-left origin). Let nonessential geometry extend beyond it when necessary. Aim for important glyph heights ≥50 rendered final pixels, secondary labels ≥40 px. These are starting targets, not automatic guarantees of legibility; inspect at ~360 px video width. Do not copy reference density or bury math in the platform overlay.
- One focal point at a time. For paired views, link them with shared color, a visible cursor/projection or a short narrative transition; allocate enough height and separation. Avoid simultaneous grids of small formulas unless a phone-scale test proves readability. Prefer a sequence of comparisons to an overcrowded multi-panel layout.
- Use modest mesh shading and depth cues; show enough axes and grid to understand geometry. Dark does not mean low contrast. Do not promise photorealistic glow, volumetrics or lens blur from Cairo. Optional visual effects must remain subordinate to mathematical structure.
- Captions are for necessary spoken explanation only (or a short essential explanatory label). Do not duplicate an equation word for word. Keep formula HUD, figure labels and speech captions separate. Muse owns external sound, voice, music, synchronization and final assembly; no audio-production tools in this repository.

## Motion and camera direction

Every animated mathematical quantity must share a source-of-truth parameter, function or validated simulation state. Derive vectors, projections, annotations, live values and trails from it; do not introduce unrelated trackers that drift. Camera motion does not change the math. If labels move in screen space, ensure they do not imply geometry motion; use fixed-frame HUD for exposition and anchored world-space labels for actual points. Use purposeful eased camera transitions; preserve uniform parameter/time evolution when physically required (camera easing is separate). Keep graph axes stable and avoid unexplained rescaling. Choose orthographic-like profile/overhead views where depth obscures a quantitative relationship. A stable 2D composition is preferable to unmotivated 3D.

Use a visible hook by 1–2 s. Reveal one relationship at a time, with a motion-led discovery and an earned final insight. Leave meaningful motion or a deliberate brief reading hold at the end. Inspect any near-static segment of ~1.5 s or more; reject accidental freezes and fake motion added solely to satisfy QA. No jump hiding mathematical discontinuities, unexplained camera flips, blinking text, overdrawn trails or visual events unrelated to the concept. Pacing and readable complexity take precedence over blindly imitating references.

## Required Muse pre-production handoff

For every video, record the following in the storyboard before rendering:

1. Original question and exact mathematical/physical conclusion; claim ledger including equations, units, domain, assumptions and limits.
2. Primary recipe ID and how it advances the explanation; relevant existing components and missing component research.
3. Frame-plan sketch in words: focal object and its scale, title/formula/label/caption lanes, safe margins, 2D/3D paired views if any, semantic palette.
4. Beat-by-beat state plan (time, parameter/state, geometry, equation, camera, and what a viewer learns); identify which values are mathematically synchronized.
5. Render and independent-review plan. Source script, scene files, exact commit, render command, QA JSON, MP4 hash, caption timing if present, claim ledger, and both timestamped reviewer reports. Record sound ownership externally, without importing audio tooling.

## Reference-quality review (required in addition to existing gates)

Reviewer tests are based on the **new actual MP4**, not on reference frames, a script promise or a score generated by Muse. Evaluate preview and exact final independently at playback speed and phone scale. Record time ranges and corrective actions in the cinematic report.

- Hook: can the viewer identify the visual question within 2 seconds without branding or filler?
- Mathematical synchronization: do live markers, geometry, traces, equation terms and values actually agree? Compare sampled states and the science ledger.
- Visual identity: deliberate hierarchy, restrained colors, legible typography, stable semantic labels and readable phone composition.
- Camera: is each angle selected for an identifiable mathematical purpose? During view changes, inspect occlusion, labels, direction and scale.
- Motion: clean and continuous where mathematically appropriate, correct easing/parameter progress, readable transitions, purposeful conclusion; examine every QA flag.
- Comparison: if there are multiple views, are axes, domain, scale and timing comparable and correctly labeled?
- Originality: no reference media, watermark, distinctive copied arrangement, narration, score or unlicensed assets.
- Finished artifact: independent science and cinematic reviewers approve the identical source/video hashes and owner alone approves release. Use existing score thresholds (cinematic raw ≥90/100, weighted ≥63/70; science ≥27/30; combined ≥90/100; no critical defects). Do not create a separate numerical score or allow this checklist to bypass the gate.

For any missing or failed item, record why and the correction; critical defects block approval. Track whether each finding is a one-video production defect or a reusable-library gap. Only claim reference-quality readiness after the revised original video passes actual independent render reviews. A document or a successful code test cannot measure Muse compliance, cinematic quality or scientific correctness of a particular video.

## Copy-ready instruction for Muse

> You are the production director of Via Brevis. Read AGENTS.md, this reference style playbook, the Muse handoff, the source register and both review standards at the approved repository revision before every short. Choose one original, substantive mathematics or theoretical physics concept and a visual recipe (R1–R7). Use native portrait Manim composition with mathematically linked parameter-driven animation, elegant high-contrast typography, a clear visual hierarchy, motivated camera angles, and a visible mathematical payoff. Keep notation and geometry correct at every beat. Reuse existing verified components first; if a capability is missing, log the gap and follow the reuse-first process. Do not copy the sample videos. Render a preview, provide exact footage and scientific source materials to the independent ChatGPT examiners, revise according to timestamped findings, then render and send the final artifact for independent re-review. Own any authorized voice, music and sound independently. Request my approval before publishing or spending. Do not claim success without the actual render and reviews.
