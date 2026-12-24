"""Shared visual primitives; thin wrappers around Manim Community Edition."""
from manim import Axes, Text, UR, UP, DOWN, WHITE, BLUE, YELLOW, TEAL, GREY_B

PALETTE = {"background":"#101827", "primary":BLUE, "secondary":TEAL, "accent":YELLOW, "text":WHITE}

def title(text: str):
    return Text(text, font_size=36, color=WHITE).to_edge(UP, buff=0.27)

def footer(text: str):
    return Text(text, font_size=23, color=GREY_B).to_edge(DOWN, buff=0.27)

def axes(x_range, y_range, x_length=10.5, y_length=5):
    return Axes(x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length,
                tips=False, axis_config={"color":GREY_B, "stroke_width":2})
