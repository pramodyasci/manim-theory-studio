# Cinematic direction for theory explainers

## Reusable camera library
- **Establishing wide:** angled, enough context to see axes and shape.
- **Hero three-quarter:** clear depth and subject silhouette.
- **Orbit:** smooth directed azimuth sweep; can exceed 180° when intentional.
- **Elevation/crane-style move:** change polar angle to reveal side and overhead relationships.
- **Push-in / pull-back:** zoom with optional target-center movement; not a physical lens model.
- **Profile / overhead:** inspect geometrical relationships from controlled viewpoints.
- **2D track, pan and focus:** zoom onto graph detail, then return to context.
- **Cut:** instant change only between fundamentally distinct explanatory beats.

The rig uses actual Manim CE camera APIs. All eased moves use a monotonic quintic easing curve with zero start/end velocity. Screen-fixed HUD notation remains readable during 3D motion. 2D scenes deliberately remove world-space HUD before close-up. The camera supports mathematical interpretation; every view must have a reason.

## Reusable animation components
- Staggered vector drawing/create
- Layered reveal of surface, labels and contours
- Matching-TeX equation morph
- Focus outline and subtle pulse
- Screen-fixed mathematical captions
- Controlled parametric surface, traces and graph slice motion using CE
- Existing 3D surface scenes from the installed Manim Extensions dependency

## Example storyboard: qubit relative phase
| Beat | Camera | Scientific purpose |
|---|---|---|
| 0–2.4 s | Establishing to hero | Reveal sphere and axes |
| 2.4–3.6 s | Hero | Show constant-latitude path and state vector |
| 3.6–7.2 s | Directed 30° orbit | The vector rotates as relative phase changes |
| 7.2–9.7 s | Elevated view | Rotation around z-axis becomes obvious |
| 9.7–12.7 s | Return to three-quarter | Close full cycle and preserve context |

The exact scene times are Manim run_time values (excluding renderer bookkeeping). The phase does not need to evolve uniformly with time: this visualization is a parameter sweep, not a time-dependent Hamiltonian claim.

## Render requirements
Start with low-quality CPU previews; only finalize after inspecting all views for overlap, axis readability, camera clipping, timing, surface artifacts and equations. 1080p/30 fps remains the default; 4K and vertical crops are not yet validated. Cairo gives clean stylized 3D projection and shading, not genuine depth of field, volumetric lighting, photorealism or cinematic motion blur. Never imply otherwise. No music is bundled.
