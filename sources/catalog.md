# Upstream reuse register — 2026-12-24

The following licenses and dependency metadata were inspected in the named upstream repositories. Installation/render validation is separate.

| Source | License inspected | Compatibility / status |
|---|---|---|
| [Manim CE](https://github.com/ManimCommunity/manim/tree/v0.22.1) | MIT; upstream LICENSE and LICENSE.community retained by package | Core pinned to 0.22.1. Uses Python >=3.11. |
| [Manim Extensions](https://github.com/ExploreMaths/manim_extensions) | MIT | Package metadata version 1.0.7 requires Manim >=0.22.1. Pinned. Direct use of three_d scene presets. |
| [Manim CE official gallery](https://docs.manim.community/en/stable/examples.html) | Check exact source before copying | Reference for native graphing, mobjects and camera APIs. |
| [Manim Physics](https://github.com/Matheart/manim-physics) | MIT | Upstream 0.4.0 requires Manim ~0.18.0; not installed. Evaluate bundled physics module in Manim Extensions instead. |
| [Manim Contrib](https://github.com/jared-hughes/manim-contrib) | MIT | Example scene library tested upstream against CE 0.8.0. Candidate for porting, not adopted yet. |
| [Manim Particles](https://github.com/noah59049/manim-particles) | LICENSE lookup did not establish reuse rights | Excluded until license and compatibility are established. |

## Adoption process
Record exact release or commit and source file; inspect license/notices and bundled dependency licenses; install in a test environment; write a minimal adapter and invariant test; render and inspect before adoption. All candidate sources are references, not claims of imported code.

The 3D surface adapters call the upstream package's existing SaddleSurfaceScene/TorusSurfaceScene implementation rather than rebuilding it. See [its 3D API source](https://github.com/ExploreMaths/manim_extensions/tree/main/manim_extensions/three_d) and upstream notices. External package installation preserves its own license metadata.

## v0.2 camera/animation reuse
- [Manim CE ThreeDScene source (v0.22.1)](https://github.com/ManimCommunity/manim/blob/v0.22.1/manim/scene/three_d_scene.py): inspected actual `set_camera_orientation`, `move_camera`, and `add_fixed_in_frame_mobjects` signatures; wrappers use these built-in APIs.
- [Manim CE MovingCameraScene source (v0.22.1)](https://github.com/ManimCommunity/manim/blob/v0.22.1/manim/scene/moving_camera_scene.py): inspected native camera frame pan/zoom examples; integrated as thin reusable wrappers.
- [Manim CE Surface/3D geometry source (v0.22.1)](https://github.com/ManimCommunity/manim/blob/v0.22.1/manim/mobject/three_d/three_dimensions.py): use the installed primitive for parametric surfaces and 3D dots. No copied upstream implementation.

## v0.6 visual script and caption source register

| Source | License / decision | Integration status |
|---|---|---|
| [Manim Math Video Studio](https://github.com/kappa77/manim-math-video-studio) | MIT reported; structured brief/storyboard | Workflow reference only |
| [Manim Skill](https://github.com/vumichien/manim-skill) | Skill metadata Apache-2.0; review exact files before copying | Research/claim ledger reference |
| [Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) | MIT reported | Workflow reference |
| [Manim Video Agent](https://github.com/aidanandrews22/manim-video-agent) | MIT reported | Scene-planning reference; no extra services |
| [MathScenes](https://github.com/Drmedkit/mathscenes) | License not verified; no copying | Educational strategy reference only |
| [Karaoke Subs](https://github.com/DorXmoon/karaoke-subs) | MIT reported | Caption technique reference; original local ASS exporter |
| [Manim ThreeDScene fixed-frame overlays](https://docs.manim.community/en/stable/reference/manim.scene.three_d_scene.ThreeDScene.html) | Core pinned Manim CE 0.22.1 MIT | Native add/remove/unregister APIs used by exclusive HUD card replacement |
| [FFmpeg/libass](https://ffmpeg.org/ffmpeg-filters.html) | System build licensing varies; no bundled binary | Existing technical video QA and caption rendering fixture only |

Muse owns all external audio work. Removed active audio integrations and optional audio packages. No audio, third-party creative content, model weights or copied code included. 

## Owner visual references (design study only)
Fourteen owner-provided videos were visually sampled and distilled into general techniques in [the reference style playbook](../docs/reference_style_playbook.md). No external implementation, footage, design assets, recordings or dependencies were adopted from them. Their license and scientific claims have not been established; the supplied media are not included in this public repository. New implementations follow the adoption process above.

### Via Brevis artwork
The [artwork library](../artwork/README.md) consists of original formula-generated SVG paths. Manim CE's existing SVGMobject imports these assets directly. The artwork generator uses the Python standard library.

### Parametric 3D artwork
Original model definitions and meshes in [artwork3d](../artwork3d/README.md) use NumPy for sampling, the existing Manim CE Surface API for scene composition and Blender's built-in Wavefront importer for verification and previews. The catalog records the mathematical description and interpretation for each model. Geometry files contain no third-party meshes or footage.
