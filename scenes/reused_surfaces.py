"""Direct reuse: existing MIT-licensed 3D scene classes from Manim Extensions.
The engine and implementation remain in the pinned upstream package.
"""
from manim_extensions.three_d import (
    SaddleSurface, SaddleSurfaceScene, TorusSurface, TorusSurfaceScene,
)

class ReusedSaddle(SaddleSurfaceScene):
    style = SaddleSurface(duration=12)
    def construct(self):
        super().construct()

class ReusedTorus(TorusSurfaceScene):
    style = TorusSurface(duration=12)
    def construct(self):
        super().construct()
