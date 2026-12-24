# Via Brevis artwork library

100 original transparent vector diagrams for mathematics and physics shorts. Browse the five illustrated indexes. Every asset has a stable ID, title, defining model and SVG path in [catalog.json](catalog.json).

| Illustrated index | Plates | Suggested use |
|---|---:|---|
| [Function graphs](graphs-index.md) | 20 | Introduce a function or contrast shapes |
| [Parametric curves](curves-index.md) | 20 | Explain geometry and frequency ratios |
| [Polar geometry](polar-index.md) | 20 | Show radial growth, oscillation and symmetry |
| [Vector fields](fields-index.md) | 20 | Identify local directions and equilibrium structure |
| [Surface wireframes](surfaces-index.md) | 20 | Establish shape before a section or viewpoint change |

### Using a plate in Manim CE

Run this scene from the repository root. Replace the path with any catalog entry.

```python
from manim import Create, Scene, SVGMobject

class SurfaceIntro(Scene):
    def construct(self):
        self.camera.background_color = "#081321"
        plate = SVGMobject("artwork/surfaces/hyperbolic-paraboloid.svg")
        plate.scale_to_fit_width(4)
        self.play(Create(plate), run_time=2)
```

For Muse: select the plate by its mathematical model, add on-screen labels and units for the lesson, and check visibility at phone size. Each SVG represents a fixed state. Create traces its stored paths in order. For orbiting cameras, moving slices or parameter sweeps construct the live model in Manim and use the plate as a reference or inset. Axes on graph plates indicate zero where visible. Vector fields show normalized directions, with zeros omitted. The wireframes have transparent back lines and separate vertical scales. Use a common physical scale for quantitative comparisons.

The generator uses original paths sampled from the listed equations, with no external artwork or build dependencies. Run `python artwork/build.py` to regenerate the assets, catalog and indexes.
