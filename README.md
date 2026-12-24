# Manim Theory Studio

A public, reuse-first animation production repository for mathematics and theoretical physics concept explainers. **Simplify communication, not mathematics.** No mechanical engineering, CAD or machine animation scope.

## Version 0.6 — Visual production and scientific review

- [Via Brevis reference-inspired visual playbook](docs/reference_style_playbook.md): design principles from 14 owner-provided samples, seven mathematical visualization recipes, Muse instructions and required actual-render checks (no reference media included).

- Reusable fixed-frame HUD card replacement; redesigned light-cone comparison with early wavefront hook, stable comparison camera and direct event labels. Re-render and independent review required.
- Scientific script validation, conservative scientific transcript comparison, Muse-provided word timestamps and animation bookmarks.
- Subtitle export (animated ASS word/keyword highlights and plain SRT) without audio tooling.
- Muse owns voice, music, sound effects and final assembly externally. Removed the audio-analysis requirements, audio adapters, mixing CLI and sound-selection guidance from the active codebase.
- [Script/caption instructions](docs/script_subtitles.md), [example script](examples/production/script.json), [actual v0.5 baseline audit](reviews/v05_light_cone_independent_audit.md) and [Muse handoff](agents/muse_handoff.md).

```bash
python scripts/caption_short.py validate examples/production/script.json
python scripts/caption_short.py --help
python -m unittest discover -s tests -v
```

## Version 0.3 — Three-agent vertical short-video workflow

- Native 9:16 portrait production: 540×960 / 15 fps previews and 1080×1920 / 30 fps final renders. No cropped landscape videos.
- Original 32-second LightConeShort, a 3D causal-concept explainer with eight purposeful motion/camera beats.
- Three independent roles: production engineer, mathematics/physics examiner, and cinematic quality examiner.
- Technical QA for actual MP4s (decode, file hash, dimensions, fps, duration and conservative motion/blank-frame candidates).
- Evidence gate: separate scientific and cinematic reviewer identities, exact Git source/video SHA-256, 90/100 threshold, critical defects block release.
- Complete [Muse onboarding & handoff](agents/muse_handoff.md), [collaboration protocol](agents/collaboration_protocol.md), [production workflow](docs/short_form_workflow.md) and review/brief templates.
- CI renders the preview and uploads QA evidence; final rendering and publishing remain approval-gated. The repository does not itself launch persistent AI agents.

```bash
python scripts/render_short.py --list
python scripts/render_short.py light-cone-short --preview
python scripts/render_short.py light-cone-short  # final only after preview gate
python scripts/qa_video.py path/to/preview.mp4 --profile preview --json-out preview-qa.json
python scripts/project_status.py projects/light-cone-causality/manifest.json
```

## Version 0.2 — cinematic theory studio

Five cinematic demonstration scenes with 3D orbit, elevation and reverse viewpoints, push-in and pull-back framing, screen-fixed captions, staggered reveals, controllable surfaces and moving spatial slices. The 2D camera zooms onto calculus details. See [cinematic direction](docs/cinematic_direction.md) for the reusable camera and motion components.

## Version 0.1 — foundation

- Manim Community Edition 0.22.1, installed as a pinned upstream dependency.
- Manim Extensions 1.0.7, a real reusable animation package, installed alongside the engine. Its upstream 3D scene presets are wrapped directly in our examples.
- Six original, parameterized concept demonstrations using the shared mathematical models and Manim CE's existing Mobjects, graphing, and animation primitives.
- Two third-party 3D scene presets exposed through thin adapters.
- Source register, numerical tests, render catalog and smoke-test workflow.

This is not a fork or a copy of all upstream source code. Dependencies install the real upstream packages. The initial visual examples do not include an audio track. Muse owns final assembly outside the repository.

## Quick start (Ubuntu/Debian, Python 3.11–3.12)

```bash
sudo apt-get update
sudo apt-get install -y build-essential pkg-config python3-dev python3-venv libcairo2-dev libpango1.0-dev ffmpeg texlive-latex-base texlive-latex-extra texlive-fonts-recommended dvisvgm
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m manim -ql --renderer=cairo scenes/lesson_gallery.py DerivativeConcept
```

Use a preview before a final 1080p/30 fps render:

```bash
python scripts/render.py derivative --preview
python scripts/render.py derivative
python scripts/render.py saddle --preview
python scripts/render.py cinematic-bloch --preview
python scripts/render.py cinematic-cone
python scripts/render.py --list
```

For Windows, use the [Manim CE installation guide](https://docs.manim.community/en/stable/installation.html) and activate with `.venv\\Scripts\\Activate.ps1`. The same Python render commands apply. Cairo is our default renderer; no dedicated GPU is required for these scenes. 3D complexity can still be slow on CPU.

## Library

| ID | Scene | Concept |
|---|---|---|
| derivative | DerivativeConcept | Instantaneous slope as a limit of secants |
| matrix | MatrixConcept | Plane transformation by a shear matrix |
| fourier | FourierConcept | Partial sums for square-wave harmonics |
| interference | InterferenceConcept | Standing wave from counterpropagating waves |
| relativity | RelativityConcept | Minkowski light cone and boosted axes (c=1) |
| quantum | QuantumWellConcept | Infinite-well normalized eigenstate probabilities |
| saddle | ReusedSaddle | Existing Manim Extensions 3D saddle preset |
| torus | ReusedTorus | Existing Manim Extensions 3D torus preset |
| cinematic-saddle | CinematicSaddle | differential geometry with cinematic camera choreography |
| cinematic-bloch | CinematicBlochSphere | quantum mechanics with cinematic camera choreography |
| cinematic-wave | CinematicWaveSlice | wave superposition with cinematic camera choreography |
| cinematic-cone | CinematicLightCone | special relativity with cinematic camera choreography |
| cinematic-derivative | CinematicDerivative | calculus with cinematic camera choreography |

The original scenes are starter components, not complete published videos. Extending the library starts with searching upstream for existing components; see [AGENTS.md](AGENTS.md) and [sources/catalog.md](sources/catalog.md).

## Verification

Pure mathematical tests and compilation are run separately from rendering. Render CI is provided in `.github/workflows/smoke.yml`. Do not label a component render-verified until a real render and visual review pass. See [docs/verification.md](docs/verification.md).

## Original artwork
Browse the [100 reusable math and physics SVG plates](artwork/README.md), illustrated indexes, model catalog and Manim CE example.

## Editable 3D artwork
[100 three-dimensional models for Muse](artwork3d/README.md) include parametric geometry for Manim, downloadable OBJ + MTL packs and an [illustrated Blender gallery](artwork3d/gallery.jpg).
