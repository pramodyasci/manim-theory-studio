# Via Brevis • editable 3D artwork

100 original mathematical models with editable depth, geometry and materials. [Browse model IDs and download packs](INDEX.md) or [see all 100 Blender renders](gallery.jpg).

| Collection | Models | Examples |
|---|---:|---|
| Space curves and constructions | 30 | Torus knots, Hopf link, helix projections, lifted stereographic curve |
| Physics models | 30 | Binary orbits, dipole field lines, angular wavefunctions, mass shell, phase surfaces |
| Mathematical surfaces | 40 | Möbius band, Klein bottle immersion, screw surfaces, root sheets, quadrics |

### Open a ready-made model
Extract one pack from the index. Keep each OBJ beside its matching MTL to preserve materials. For Blender, import Wavefront OBJ with Forward −Y and Up Z. Each layer is a separate object so Muse can isolate a trace, reveal a surface or animate the camera. Some models intentionally have open boundaries or self-intersections.

### Use actual 3D coordinates in Manim CE
Place this scene at the repository root and run it with the studio's pinned Manim environment. Preview at lower resolution first. Preserve one common scale for all layers in a model. The surfaces can be tilted, viewed from behind or animated using Manim's 3D camera.

```python
from manim import DEGREES, ThreeDScene
from artwork3d.manim_assets import artwork

class HelixProjectionDemo(ThreeDScene):
    def construct(self):
        helix = artwork("curve-helix-projections", resolution=(80, 8))
        helix.scale_to_fit_width(5)
        self.set_camera_orientation(phi=68*DEGREES, theta=-52*DEGREES)
        self.add(helix)
        self.move_camera(theta=-15*DEGREES, run_time=3)
```

### Rebuild or adapt
Run from the repository root with Python and NumPy.

```sh
python -m artwork3d.library --list
python -m artwork3d.library mobius-band phys-pendulum-separatrix --out build/my-models
python -m artwork3d.library --out build/all-models
blender -b --python-exit-code 1 -P artwork3d/blender_preview.py -- build/all-models build/gallery
```

For a moving cross-section, evaluate the model's surface at the required parameter and construct the intersection from the same mathematical state. The supplied meshes represent individual states. Read the model's formula, domain in source and interpretation note before choosing a physical scale, coloring a sign or narrating a claim. Orbit previews demonstrate camera changes only.

### Verification
Every prebuilt model was imported into Blender 4.3.2, checked for finite vertices spanning three spatial dimensions, checked with Blender mesh validation and rendered. All 100 stills came from the imported geometry. The native Manim adapter still requires a smoke render with the pinned Manim installation. These are production assets; a finished episode requires separate scientific and cinematic review.
