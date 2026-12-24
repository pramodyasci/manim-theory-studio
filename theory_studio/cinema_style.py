"""High-contrast education visuals: cinematic framing without obscuring data."""
from manim import Text, MathTex, UP, DOWN, VGroup, Rectangle, config
BACKGROUND="#081321"
INK="#EDF5FF"
MUTED="#AABAD0"
CYAN="#51DBE7"
GOLD="#FFCE76"
MAGENTA="#EE8EC2"
SURFACE_A="#14617C"
SURFACE_B="#18465D"
GRID="#56728C"

def _safe_width(mobject,fraction=0.86):
    max_width=config.frame_width*fraction
    if mobject.width>max_width: mobject.scale_to_fit_width(max_width)
    return mobject

def heading(text):
    return _safe_width(Text(text,color=INK,font_size=35)).to_edge(UP,buff=0.30).set_z_index(20)

def formula(*tex):
    return _safe_width(MathTex(*tex,color=INK,font_size=32)).to_edge(DOWN,buff=0.35).set_z_index(20)

def note(text):
    return _safe_width(Text(text,color=MUTED,font_size=22)).to_edge(DOWN,buff=0.25).set_z_index(20)

def hud(scene,*mobjects):
    """Register screen-fixed overlays; never rotate notation with the axes."""
    scene.add_fixed_in_frame_mobjects(*mobjects)
