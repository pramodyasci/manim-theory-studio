# Master development guideline

## Mission
Make original, visually polished mathematics and physics concept explainers for a general science-literate audience. Keep equations, units, assumptions, signs, domain and limitations correct. Simplify communication, not mathematics. This project is separate from the engineering-video-studio repository.

## Reuse-first rule (mandatory)
1. Search Manim CE built-ins, official gallery and existing upstream reusable libraries before implementing a new component.
2. Inspect the exact version, license and dependency constraints. Confirm commercial-use permission before importing/adapting code, and preserve upstream notices. Public GitHub visibility alone is not permission.
3. Prefer a pinned dependency and a small adapter rather than vendor-copying an entire project. If an upstream module is copied, record the exact commit/path, copyright/license and modifications.
4. Check compatibility in an isolated environment. Do not force incompatible packages into the base environment.
5. Only build missing parts after documenting existing alternatives.
6. Validate mathematics with numerical/symbolic tests, then render short previews, check visual clarity and actual timing. Verify no unintended freezes, overlap, cropping or misleading scaled axes. Record exact verification status; never claim a render not performed.
7. Keep lessons original: use reusable primitives and scientific facts, not copies of existing videos, art, narration or music.

## Scope and quality
- Pure and applied mathematics, mathematical proofs, classical/theoretical physics, relativity, quantum, cosmology and statistical physics.
- Reusable models are pure Python. Scenes compose parameterized mobjects and animations.
- One clear idea per visual beat; show equations alongside meaningful changes in the geometry/graph.
- High contrast, restrained palette, readable notation and explicit assumptions. Prefer continuous meaningful movement to artificial motion.
- Default Cairo CPU rendering. Preview first. Avoid paid services and expensive renders unless explicitly approved.
- Original videos may use licensed/authorized audio or narration; never fetch protected music or copy existing recordings.

## Component acceptance
Source/license recorded; numerical checks pass; import, smoke render and visual review recorded separately; inputs documented; example runnable; both render formats reviewed before claiming supported.

## Cinematic production requirement
Use the camera and animation library in `theory_studio/cinematics.py`, `camera_plan.py`, `motion.py` and `cinema_style.py`. Prefer a motivated wide-to-detail or side-to-overhead progression; show 3D relationships with multiple views, not arbitrary rotations. Keep labels screen-fixed when using 3D camera moves, maintain safe margins, and use restrained colors. Do not sacrifice mathematical accuracy for visual effects. Avoid long frozen endings; finish with meaningful movement and a clear conclusion. Review the complete scene at both preview and intended final resolution. See `docs/cinematic_direction.md`.

## Short-form multi-agent development (v0.3)
Read agents/collaboration_protocol.md, docs/short_form_workflow.md and both quality standards before creating a short. Use a native 9:16 canvas and 20–60 second scientific explanation. The production agent builds from existing components, the independent Science Examiner and Cinematic Director check the exact preview and final MP4, and the owner alone approves publishing. Use scripts/qa_video.py, scripts/project_evidence.py and scripts/project_status.py to record objective evidence and block premature approval. Do not equate automatic checks with human/visual judgment. Muse takes over only after reading agents/muse_handoff.md and demonstrating the render and review pipeline. No credentials, undeclared costs or automatically published videos.

## Visual script and caption workflow (v0.6)
Use docs/script_subtitles.md, the script validator, native mathematical notation and caption exporter. Muse owns voice, music, sound effects, timing extraction and final assembly outside this repository. No audio-production packages, scripts or music-direction templates. For captions accept only actual timestamps supplied by Muse. Keep one readable HUD card per lane, use meaningful mathematical camera views, and preserve signs/operators/numbers in caption validation. Independent reviewers inspect the exact finished MP4; external audio, if present, is evaluated for intelligibility and rights, not produced here.

## Owner reference-quality standard (mandatory)
Read `docs/reference_style_playbook.md` before every concept storyboard. Select an original recipe R1–R7, document the shared mathematical state and semantic color mapping, compose at phone scale, and plan purposeful camera views. Apply the reference-quality checks in the exact preview/final cinematic review; report failures and reusable capability gaps. No copying the samples or uploading their media. This does not relax the scientific, technical or owner approval gates.
