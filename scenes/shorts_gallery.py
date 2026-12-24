"""Portrait-first, original caption-led Shorts/Reels.

Every spatial dimension and ct uses the same coordinate scale. The camera
moves around a fixed spacetime diagram; its orbit is not a Lorentz boost.
Render with scripts/render_short.py to select a 9:16 logical and pixel canvas.
"""
from math import pi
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
from theory_studio.hud import replace_fixed_hud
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
    return fit_card(group, safe, "bottom", 1.0)


def heading_card(safe):
    group = VGroup(
        Text("SPECIAL RELATIVITY", color=CYAN, font_size=19),
        card_line("What can an", size=41),
        card_line("event reach?", size=41),
    ).arrange(DOWN, buff=0.10)
    return fit_card(group, safe, "top", 0.92)


def topic_card(safe):
    return fit_card(Text("LIGHT CONES  /  SPECIAL RELATIVITY", color=CYAN, font_size=19),
                    safe, "top", 0.34)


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
        center = (0.10, 0.0, -0.45)
        self.begin_shot(Shot3D("origin", 74, -70, 0.69, center=center))

        top = heading_card(safe)
        card = caption_card(safe, "One event", "Flat spacetime: two space axes.\nTime axis is ct, with c=1.", "ct=c t", GOLD)
        hud(self, top, card)
        self.add(axes, origin_dot)
        self.add_fixed_orientation_mobjects(xlab, ylab, tlab)
        # Show a meaningful change immediately: the ring is the wavefront
        # at a later ct slice, not a material object in three-space.
        tau = ValueTracker(0.16)
        live_ring = always_redraw(lambda: ring(tau.get_value(), +1, CYAN, 3.6))
        self.add(live_ring)
        self.glide_to(
            Shot3D("context", 70, -47, 0.74, center=center), 2.0,
            [tau.animate.set_value(0.65)],
        )
        replace_fixed_hud(self, top, topic_card(safe))

        def exchange(next_card):
            """Cut to one clear card; camera motion continues independently."""
            nonlocal card
            card = replace_fixed_hud(self, card, next_card)

        # BEAT 2 ─ Light emitted from the origin traces a future boundary.
        # Moving ring is a changing time slice, not a physical orbit or an
        # expanding material surface in three-space.
        exchange(caption_card(
            safe, "Light sets the edge", "A slice at one time:\nlight has reached radius r.",
            r"r=ct", CYAN,
        ))
        self.glide_to(
            Shot3D("reveal-light", 66, -29, 0.76, center=center), 5.0,
            [FadeIn(future), layered_reveal(*generators), tau.animate.set_value(1.9)],
        )
        self.remove(live_ring)
        self.add(rim_future)

        # BEAT 3 ─ Distinguish past influence from future influence.
        exchange(caption_card(
            safe, "Two cones", "Future: reachable from here.\nPast: can reach this event.",
            r"(ct)^2=r^2", CYAN,
        ))
        self.glide_to(
            Shot3D("past-and-future", 77, 8, 0.70, center=center), 4.3,
            [FadeIn(past), Create(rim_past)],
        )

        # BEAT 4 ─ Remove the earlier past and outer-rim context so only the
        # chosen light-speed boundary is emphasized. At one fixed time, compare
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
        exchange(caption_card(
            safe, "Same later time", "The blue ring is the\nlight-speed limit.",
            r"ct=1.5,\quad r=\sqrt{x^2+y^2}", INK,
        ))
        self.glide_to(
            Shot3D("section", 39, 36, 0.75, center=center), 4.1,
            [FadeOut(past), FadeOut(rim_past), FadeOut(rim_future), FadeOut(generators),
             FadeIn(slice_grid), Create(boundary)],
        )

        p_inside = axes.c2p(0.4, 0.3, slice_ct)
        p_boundary = axes.c2p(1.2, 0.9, slice_ct)
        p_outside = axes.c2p(-1.6, -1.2, slice_ct)
        inside = Dot3D(p_inside, radius=0.087, color=TIMELIKE, resolution=(4, 8))
        light = Dot3D(p_boundary, radius=0.085, color=GOLD, resolution=(4, 8))
        outside = Dot3D(p_outside, radius=0.095, color=SPACELIKE, resolution=(4, 8))
        # Non-color identifiers distinguish the events at a common ct.
        # They remain readable as labels while the camera moves.
        label_a = MathTex("A", color=INK, font_size=32).move_to(axes.c2p(0.52, 0.39, 1.67))
        label_b = MathTex("B", color=INK, font_size=32).move_to(axes.c2p(1.36, 1.02, 1.67))
        label_c = MathTex("C", color=INK, font_size=32).move_to(axes.c2p(-1.76, -1.32, 1.67))
        slow_path = Line(origin, p_inside, color=TIMELIKE, stroke_width=4.0)
        light_path = Line(origin, p_boundary, color=GOLD, stroke_width=4.0)

        # BEAT 5 ─ Timelike path.
        exchange(caption_card(
            safe, "A: inside", "A slower-than-light signal\ncould reach this event.",
            r"r_A=0.5<ct", TIMELIKE,
        ))
        self.add_fixed_orientation_mobjects(label_a)
        self.glide_to(
            Shot3D("inside", 39, 36, 0.75, center=center), 3.6,
            [Create(slow_path), FadeIn(inside), FadeIn(label_a)],
        )

        # BEAT 6 ─ Null path.
        exchange(caption_card(
            safe, "B: light-speed edge", "A light signal could\nreach this event.",
            "r_B=1.5=ct", GOLD,
        ))
        self.add_fixed_orientation_mobjects(label_b)
        self.glide_to(
            Shot3D("null", 39, 36, 0.75, center=center), 3.0,
            [Create(light_path), FadeIn(light), FadeIn(label_b)],
        )

        # BEAT 7 ─ Spacelike separation. Intentionally no connecting line:
        # drawing it as a trajectory would falsely imply physical propagation.
        exchange(caption_card(
            safe, "C: outside", "No light-speed or slower\nsignal could reach it.",
            "r_C=2>ct", SPACELIKE,
        ))
        self.add_fixed_orientation_mobjects(label_c)
        self.glide_to(
            Shot3D("outside", 39, 36, 0.75, center=center), 4.0,
            [FadeIn(outside), FadeIn(label_c)],
        )

        # BEAT 8 ─ A wide final view reinforces all three cases. The caption
        # is concise, the camera continues its final reveal, and there is no
        # static end-card wait.  The topic and conclusion remain fixed during the orbit.
        exchange(caption_card(
            safe, "Causal reach", "A, B: reachable from origin.\nC: no causal path.",
            r"I=(ct)^2-r^2", INK,
        ))
        self.glide_to(
            Shot3D("payoff", 69, 126, 0.71, center=center), 6.0,
        )
