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

## v0.4–0.5 scriptwriting and post-production reuse register

| Source | License / decision | Integration status |
|---|---|---|
| [Manim Math Video Studio](https://github.com/kappa77/manim-math-video-studio) | MIT reported; structured brief, storyboard and narration beats | Workflow reference only; no code copied |
| [Manim Skill](https://github.com/vumichien/manim-skill) | Skill metadata Apache-2.0; review exact repo files before copying | Research/claim-ledger and storyboard reference |
| [Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) | MIT reported; research-to-scene planning | Workflow reference, no external multi-agent services |
| [Manim Video Agent](https://github.com/aidanandrews22/manim-video-agent) | MIT reported; paid/provider dependencies not adopted | Scene-planning reference |
| [MathScenes](https://github.com/Drmedkit/mathscenes) | License not verified; no copying | Educational strategy reference only |
| [Manim Voiceover](https://github.com/ManimCommunity/manim-voiceover) | MIT; bookmark and recorded narration API | Optional future compatibility trial; studio uses measured word bookmarks |
| [Faster Whisper](https://github.com/SYSTRAN/faster-whisper) | MIT; 1.2.1 release inspected on PyPI | Optional local-model CPU adapter, runtime pending |
| [Stable-TS](https://github.com/jianfch/stable-ts) | Verify exact release and model licenses before install | Compatible transcript format importer; external alignment optional |
| [WhisperX](https://github.com/m-bain/whisperX) | Verify exact release and separate alignment model rights | Compatible transcript format importer; external alignment optional |
| [Karaoke Subs](https://github.com/DorXmoon/karaoke-subs) | MIT repo README; ASS karaoke technique | Reference; original ASS/libass exporter supports exact active-word events, not copied code |
| [Librosa](https://github.com/librosa/librosa) | ISC; 0.11.0 release inspected on PyPI | Optional beat-analysis adapter, runtime pending |
| [Pydub](https://github.com/jiaaro/pydub) | MIT reported; audio manipulation | FFmpeg handles mixing directly; not separately installed |
| [FFmpeg Normalize](https://github.com/slhck/ffmpeg-normalize) | External wrapper not bundled; verify license before copying | Use native FFmpeg loudnorm rather than duplicate dependency |
| [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) / [libass](https://github.com/libass/libass) | Build-dependent FFmpeg licensing; libass ISC; use system executable, no bundled binary | Actual tested reuse: ASS burn, channel conversion, delay/cues, sidechaincompress, amix, loudnorm |

The core retains existing Manim pins. Optional dependencies are isolated and not validated yet. No third-party audio, copied creative script, proprietary caption pack, external model weights or upstream source files included. Record exact package/model license, version and notices before any further integration. Audio rights and package code licenses are separate. 
