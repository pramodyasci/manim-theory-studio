"""Portrait-first, original caption-led Shorts/Reels.

Every spatial dimension and ct uses the same coordinate scale. The camera
moves around a fixed spacetime diagram; its orbit is not a Lorentz boost.
Render with scripts/render_short.py to select a 9:16 logical and pixel canvas.
"""
from math import pi

import numpy as np
from manim import (
    Create, FadeIn, FadeOut, MathTex, Text, VGroup, Dot3D, Line, DashedLine,
    ParametricFunction, Surface, ThreeDAxes, ValueTracker, always_redraw,
    UP, DOWN, TAU, config,
)

from theory_studio.camera_plan import Shot3D
from theory_studio.cinema_models import light_cone_point
from theory_studio.cinema_style import BACKGROUND, INK, MUTED, CYAN, GOLD, MAGENTA, GRID, hud
from theory_studio.cinematics import CinematicThreeDScene
from theory_studio.motion import layered_reveal
from theory_studio.shorts import PortraitSafeZone

TIMELIKE = "#8AEDB9"
SPACELIKE = "#FF8799"


def card_line(text, *, color=INK, size=30):
    """One short line; art-directed wrap is chosen by the scene author."""
    return Text(text, font_size=size, color=color, weight="BOLD")


def fit_card(group, safe, at, max_height):
    """Fit within the conservative screen-safe region without distortion."""
    if group.width > safe.width:
        group.scale_to_fit_width(safe.width)
    if group.height > max_height:
        group.scale_to_fit_height(max_height)
    group.move_to([safe.center_x, 0, 0])
    if at == "top":
        group.shift(UP * (safe.top - group.get_top()[1]))
    elif at == "bottom":
        group.shift(UP * (safe.bottom - group.get_bottom()[1]))
    else:
        raise ValueError("unknown card anchor")
    return group.set_z_index(40)


def caption_card(safe, title, subtitle, formula=None, color=INK):
    lines = [card_line(title, size=34, color=color)]
    if formula:
        lines.append(MathTex(formula, color=INK, font_size=37))
    for line in subtitle.split("\n"):
        lines.append(Text(line, color=MUTED, font_size=23))
    group = VGroup(*lines).arrange(DOWN, buff=0.09)
    return fit_card(group, safe, "bottom", 1.1)


def heading_card(safe):
    group = VGroup(
        Text("SPECIAL RELATIVITY", color=CYAN, font_size=19),
        card_line("What can an", size=41),
        card_line("event reach?", size=41),
    ).arrange(DOWN, buff=0.10)
    return fit_card(group, safe, "top", 1.05)


class LightConeShort(CinematicThreeDScene):
    """32-second vertical explanation of a causal light cone.

    This is a geometry of events in flat 2+1D spacetime, not a cone of
    physical matter in 3D space. Each circular slice is a spatial section at
    a fixed ct. The common later time slice shows an inside, boundary, and
    outside point with measured radii, without drawing a forbidden signal.
    """

    def construct(self):
        if abs(config.frame_width / config.frame_height - 9 / 16) > 1e-6:
            raise ValueError("LightConeShort is portrait-first; render with scripts/render_short.py")
        self.camera.background_color = BACKGROUND
        safe = PortraitSafeZone(config.frame_width, config.frame_height)

        # Equal axis lengths and equal coordinate spans keep x, y and ct in
        # the same units; the picture is perspective projection, not a scale-
        # invariant measurement of screen-space angles.
        axes = ThreeDAxes(
            x_range=[-2.2, 2.2, 1.0], y_range=[-2.2, 2.2, 1.0],
            z_range=[-2.2, 2.2, 1.0],
            x_length=3.20, y_length=3.20, z_length=3.20,
            axis_config={"color": GRID, "stroke_width": 1.4, "include_tip": False},
        )
        origin = axes.c2p(0, 0, 0)
        origin_dot = Dot3D(origin, radius=0.07, color=GOLD, resolution=(4, 8))
        xlab = MathTex("x", color=MUTED, font_size=24).move_to(axes.c2p(2.35, 0, 0))
        ylab = MathTex("y", color=MUTED, font_size=24).move_to(axes.c2p(0, 2.35, 0))
        tlab = MathTex("ct", color=INK, font_size=26).move_to(axes.c2p(0, 0, 2.35))
        labels = VGroup(xlab, ylab, tlab)

        def cone(direction, color, opacity):
            return Surface(
                lambda r, a: axes.c2p(*light_cone_point(r, a, direction)),
                u_range=(0.001, 1.9), v_range=(0, TAU), resolution=(9, 24),
                checkerboard_colors=[color, color],
                fill_opacity=opacity, stroke_color=color, stroke_width=0.32,
                stroke_opacity=0.28,
            )

        def ring(radius, direction=1, color=CYAN, width=2.6):
            return ParametricFunction(
                lambda a: axes.c2p(*light_cone_point(radius, a, direction)),
                t_range=[0, TAU, 0.12], color=color, stroke_width=width,
            )

        future = cone(+1, "#167F9E", 0.29)
        past = cone(-1, "#A357A0", 0.14)
        rim_future = ring(1.9, +1, CYAN, 3.1)
        rim_past = ring(1.9, -1, MAGENTA, 2.0)
        generators = VGroup(*[
            Line(origin, axes.c2p(*light_cone_point(1.9, a, 1)),
                 color=CYAN, stroke_width=1.6)
            for a in (0, pi/2, pi, 3*pi/2)
        ])

        # Keep context centered above caption area. Camera sights are selected
        # to expose the same-time circle and then the spacetime separation.
        center = (0.16, 0.0, -0.17)
        self.begin_shot(Shot3D("origin", 74, -70, 0.76, center=center))

        top = heading_card(safe)
        card = caption_card(safe, "One event", "Flat spacetime: x, y and ct.\nOne spatial axis omitted.", "c=1", GOLD)
        hud(self, top, card)
        self.add(origin_dot)
        self.add_fixed_orientation_mobjects(xlab, ylab, tlab)
        # Fixed orientation registration adds labels, so the first shot can
        # reveal them and the axes together without a rotated text plane.
        self.glide_to(
            Shot3D("context", 70, -47, 0.88, center=center), 3.7,
            [Create(axes), FadeIn(labels)],
        )

        def exchange(next_card):
            """Register screen-fixed text before the crossfade."""
            nonlocal card
            old = card
            card = next_card
            hud(self, card)
            return old, [FadeOut(old), FadeIn(card)]

        def finish_exchange(old):
            self.remove_fixed_in_frame_mobjects(old)

        # BEAT 2 ─ Light emitted from the origin traces a future boundary.
        # Moving ring is a changing time slice, not a physical orbit or an
        # expanding material surface in three-space.
        tau = ValueTracker(0.10)
        live_ring = always_redraw(lambda: ring(tau.get_value(), +1, CYAN, 3.6))
        old, swap = exchange(caption_card(
            safe, "Light sets the edge", "A slice at one time:\nlight has reached radius r.",
            r"r=ct", CYAN,
        ))
        self.add(live_ring)
        self.glide_to(
            Shot3D("reveal-light", 66, -29, 0.89, center=center), 5.0,
            [FadeIn(future), layered_reveal(*generators), tau.animate.set_value(1.9), *swap],
        )
        finish_exchange(old)
        self.remove(live_ring)
        self.add(rim_future)

        # BEAT 3 ─ Distinguish past influence from future influence.
        old, swap = exchange(caption_card(
            safe, "Two cones", "Future: reachable from here.\nPast: can reach this event.",
            r"(ct)^2=r^2", CYAN,
        ))
        self.glide_to(
            Shot3D("past-and-future", 77, 8, 0.86, center=center), 4.3,
            [FadeIn(past), Create(rim_past), *swap],
        )
        finish_exchange(old)

        # BEAT 4 ─ At one fixed time all three events can be compared with
        # the same ring. r_A=.5, r_B=1.5, r_C=2; common ct=1.5.
        # A and B are reachable through sublight/light paths in flat spacetime.
        # C is spacelike from the origin; no path to it is drawn.
        slice_ct = 1.5
        boundary = ring(slice_ct, +1, CYAN, 3.9)
        slice_grid = VGroup(*[
            DashedLine(
                axes.c2p(-2.0, t, slice_ct), axes.c2p(2.0, t, slice_ct),
                color=GRID, stroke_width=0.9, dash_length=0.11,
            )
            for t in (-1.5, -0.5, 0.5, 1.5)
        ], *[
            DashedLine(
                axes.c2p(t, -2.0, slice_ct), axes.c2p(t, 2.0, slice_ct),
                color=GRID, stroke_width=0.9, dash_length=0.11,
            )
            for t in (-1.5, -0.5, 0.5, 1.5)
        ])
        old, swap = exchange(caption_card(
            safe, "Same later time", "The blue ring is the\nlight-speed limit.",
            r"r=\sqrt{x^2+y^2}", INK,
        ))
        self.glide_to(
            Shot3D("section", 39, 36, 0.88, center=center), 4.1,
            [FadeIn(slice_grid), Create(boundary), *swap],
        )
        finish_exchange(old)

        p_inside = axes.c2p(0.4, 0.3, slice_ct)
        p_boundary = axes.c2p(1.2, 0.9, slice_ct)
        p_outside = axes.c2p(-1.6, -1.2, slice_ct)
        inside = Dot3D(p_inside, radius=0.087, color=TIMELIKE, resolution=(4, 8))
        light = Dot3D(p_boundary, radius=0.085, color=GOLD, resolution=(4, 8))
        outside = Dot3D(p_outside, radius=0.095, color=SPACELIKE, resolution=(4, 8))
        slow_path = Line(origin, p_inside, color=TIMELIKE, stroke_width=4.0)
        light_path = Line(origin, p_boundary, color=GOLD, stroke_width=4.0)

        # BEAT 5 ─ Timelike path.
        old, swap = exchange(caption_card(
            safe, "Inside the cone", "A slower-than-light signal\ncould reach this event.",
            r"r<ct", TIMELIKE,
        ))
        self.glide_to(
            Shot3D("inside", 65, 22, 0.95, center=center), 3.6,
            [Create(slow_path), FadeIn(inside), *swap],
        )
        finish_exchange(old)

        # BEAT 6 ─ Null path.
        old, swap = exchange(caption_card(
            safe, "Edge: light speed", "A light signal could\ntravel to this event.",
            "r=ct", GOLD,
        ))
        self.glide_to(
            Shot3D("null", 66, 64, 0.95, center=center), 3.0,
            [Create(light_path), FadeIn(light), *swap],
        )
        finish_exchange(old)

        # BEAT 7 ─ Spacelike separation. Intentionally no connecting line:
        # drawing it as a trajectory would falsely imply physical propagation.
        old, swap = exchange(caption_card(
            safe, "Outside: unreachable", "No signal from the origin\nat or below light speed.",
            "r>ct", SPACELIKE,
        ))
        self.glide_to(
            Shot3D("outside", 43, 100, 0.90, center=center), 4.0,
            [FadeIn(outside), *swap],
        )
        finish_exchange(old)

        # BEAT 8 ─ A wide final view reinforces all three cases. The caption
        # is concise, the camera continues its final reveal, and there is no
        # static end-card wait.  Titles remain screen-fixed during the orbit.
        old, swap = exchange(caption_card(
            safe, "Causal reach", "Inside and edge: possible.\nOutside: no causal signal.",
            r"I=(ct)^2-r^2", INK,
        ))
        self.glide_to(
            Shot3D("payoff", 69, 126, 0.87, center=center), 4.3,
            swap,
        )
        finish_exchange(old)
