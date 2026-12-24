# Upstream reuse register — 2026-12-24

The following licenses and dependency metadata were inspected in the named upstream repositories. Installation/render validation is separate.

| Source | License inspected | Compatibility / status |
|---|---|---|
| [Manim CE](https://github.com/ManimCommunity/manim/tree/v0.22.1) | MIT; upstream LICENSE and LICENSE.community retained by package | Core pinned to 0.22.1. Uses Python >=3.11. |
| [Manim Extensions](https://github.com/ExploreMaths/manim_extensions) | MIT | Package metadata version 1.0.7 requires Manim >=0.22.1. Pinned. Direct use of three_d scene presets. |
| [Manim CE official gallery](https://docs.manim.community/en/stable/examples.html) | Check exact source before copying | Reference for native graphing, mobjects and camera APIs. |
| [Manim Physics](https://github.com/Matheart/manim-physics) | MIT | Upstream 0.4.0 requires Manim ~0.18.0; not installed. Evaluate bundled physics module in Manim Extensions instead. |
| [Manim Voiceover](https://github.com/ManimCommunity/manim-voiceover) | MIT | Optional future adapter for authorized recorded narration; not installed in base. Some services are paid. |
| [Manim Contrib](https://github.com/jared-hughes/manim-contrib) | MIT | Example scene library tested upstream against CE 0.8.0. Candidate for porting, not adopted yet. |
| [Manim Particles](https://github.com/noah59049/manim-particles) | LICENSE lookup did not establish reuse rights | Excluded until license and compatibility are established. |

## Adoption process
Record exact release or commit and source file; inspect license/notices and bundled dependency licenses; install in a test environment; write a minimal adapter and invariant test; render and inspect before adoption. All candidate sources are references, not claims of imported code.

The 3D surface adapters call the upstream package's existing SaddleSurfaceScene/TorusSurfaceScene implementation rather than rebuilding it. See [its 3D API source](https://github.com/ExploreMaths/manim_extensions/tree/main/manim_extensions/three_d) and upstream notices. External package installation preserves its own license metadata.

## v0.2 camera/animation reuse
- [Manim CE ThreeDScene source (v0.22.1)](https://github.com/ManimCommunity/manim/blob/v0.22.1/manim/scene/three_d_scene.py): inspected actual `set_camera_orientation`, `move_camera`, and `add_fixed_in_frame_mobjects` signatures; wrappers use these built-in APIs.
- [Manim CE MovingCameraScene source (v0.22.1)](https://github.com/ManimCommunity/manim/blob/v0.22.1/manim/scene/moving_camera_scene.py): inspected native camera frame pan/zoom examples; integrated as thin reusable wrappers.
- [Manim CE Surface/3D geometry source (v0.22.1)](https://github.com/ManimCommunity/manim/blob/v0.22.1/manim/mobject/three_d/three_dimensions.py): use the installed primitive for parametric surfaces and 3D dots. No copied upstream implementation.
