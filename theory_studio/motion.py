"""Small wrappers around CE animations: reuse before inventing new effects."""
from manim import (Create, FadeIn, FadeOut, Indicate, LaggedStart,
                   SurroundingRectangle, TransformMatchingTex, VGroup, UP)

def drawing_reveal(*mobjects,lag_ratio=0.2):
    """Sequential tracing of vector geometry, e.g. axes and contours."""
    return LaggedStart(*(Create(m) for m in mobjects),lag_ratio=lag_ratio)

def layered_reveal(*mobjects,lag_ratio=0.15):
    """Staggered reveals of labels, surfaces and explanatory layers."""
    return LaggedStart(*(FadeIn(m) for m in mobjects),lag_ratio=lag_ratio)

def equation_morph(old,new,**kwargs):
    """Preserves matching LaTeX tokens while changing an equation."""
    return TransformMatchingTex(old,new,**kwargs)

def emphasize(mobject,color="#FFCF73"):
    return Indicate(mobject,color=color,scale_factor=1.04)

def focus_outline(mobject,color="#FFCF73",buff=0.12):
    return SurroundingRectangle(mobject,color=color,buff=buff,corner_radius=0.10,
                                stroke_width=2.5)

def reveal_panel(mobject):
    return FadeIn(mobject,shift=UP*0.15)

def dismiss_panel(mobject):
    return FadeOut(mobject,shift=UP*0.12)
