"""Manim CE adapter for the actual mathematical surfaces."""
import numpy as np
from manim import Surface, VGroup

from .library import catalog


def artwork(model_id, resolution=None):
    """Return a VGroup of true three-dimensional parametric Surface objects."""
    group = VGroup()
    for layer in catalog()[model_id]["layers"]:
        color = layer["color"]
        group.add(Surface(
            lambda u,v,fn=layer["fn"]: np.asarray(fn(u,v)), u_range=layer["u"], v_range=layer["v"],
            resolution=resolution or (layer.get("nu", 48), layer.get("nv", 28)),
            checkerboard_colors=False, fill_color=color, fill_opacity=1,
            stroke_color=color, stroke_width=0.15,
        ))
    return group
