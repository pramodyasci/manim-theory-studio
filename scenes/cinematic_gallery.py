"""Cinematic theory demonstrations. Silent, 16:9; render previews first."""
from math import pi
from manim import (ThreeDAxes, Axes, Surface, ParametricFunction, Line, Dot,
                   Dot3D, VGroup, Text, MathTex, ValueTracker, always_redraw,
                   Create, FadeIn, FadeOut, Write, ORIGIN, DOWN, UP, RIGHT,
                   DEGREES, TAU, config, linear)
import numpy as np
from theory_studio.cinematics import CinematicThreeDScene,Cinematic2DScene
from theory_studio.camera_plan import Shot3D
from theory_studio.cinema_style import (heading,formula,note,hud,BACKGROUND,INK,MUTED,
    CYAN,GOLD,MAGENTA,SURFACE_A,SURFACE_B,GRID)
from theory_studio.motion import drawing_reveal,layered_reveal,emphasize
from theory_studio.cinema_models import (saddle_height,bloch_vector,
                                        wave_height,light_cone_point)
from theory_studio.models import parabola,secant_slope

def xyz_axes(x_range,y_range,z_range,lengths):
    return ThreeDAxes(x_range=x_range,y_range=y_range,z_range=z_range,
        x_length=lengths[0],y_length=lengths[1],z_length=lengths[2],
        axis_config={"color":GRID,"stroke_width":1.6,"include_tip":False})

def surface(fn,u_range,v_range,opacity=0.55,resolution=(18,18)):
    return Surface(fn,u_range=u_range,v_range=v_range,resolution=resolution,
        checkerboard_colors=[SURFACE_A,SURFACE_B],fill_opacity=opacity,
        stroke_color=GRID,stroke_width=0.35)

class CinematicSaddle(CinematicThreeDScene):
    """A surface has positive and negative curvature along perpendicular slices."""
    def construct(self):
        self.camera.background_color=BACKGROUND
        self.begin_shot("establish")
        ax=xyz_axes([-2.2,2.2,1],[-2.2,2.2,1],[-1.8,1.8,1],(5.8,5.8,4.75))
        mx=surface(lambda x,y: ax.c2p(x,y,saddle_height(x,y)),(-2,2),(-2,2))
        xline=ParametricFunction(lambda t: ax.c2p(t,0,saddle_height(t,0)),
            t_range=[-2,2],color=GOLD,stroke_width=5)
        yline=ParametricFunction(lambda t: ax.c2p(0,t,saddle_height(0,t)),
            t_range=[-2,2],color=MAGENTA,stroke_width=5)
        h=heading("A saddle bends in opposite directions")
        eq=formula(r"z=0.3(x^2-y^2)")
        hud(self,h,eq)
        self.glide_to("hero",2.4,[Create(ax),FadeIn(mx)])
        self.orbit(45,3,[drawing_reveal(xline,yline)])
        self.elevation(86,2.5)
        self.glide_to(Shot3D("reverse wide",62,115,0.82),3.1)

class CinematicBlochSphere(CinematicThreeDScene):
    """Relative phase rotates the qubit Bloch vector; polar angle stays fixed."""
    def construct(self):
        self.camera.background_color=BACKGROUND
        self.begin_shot("establish")
        ax=xyz_axes([-1.15,1.15,1],[-1.15,1.15,1],[-1.15,1.15,1],(5,5,5))
        sphere=surface(lambda u,v:ax.c2p(*bloch_vector(u,v)),(0,pi),(0,TAU),0.10,(14,26))
        equator=ParametricFunction(lambda t:ax.c2p(*bloch_vector(pi/2,t)),
            t_range=[0,TAU],color=GRID,stroke_width=2)
        longitude=ParametricFunction(lambda t:ax.c2p(np.sin(t),0,np.cos(t)),
            t_range=[0,TAU],color=GRID,stroke_width=2)
        theta=pi/3
        phase=ValueTracker(0)
        def endpoint(): return ax.c2p(*bloch_vector(theta,phase.get_value()))
        path=ParametricFunction(lambda t:ax.c2p(*bloch_vector(theta,t)),
            t_range=[0,TAU],color=MAGENTA,stroke_width=2.7)
        vector=always_redraw(lambda:Line(ax.c2p(0,0,0),endpoint(),color=GOLD,stroke_width=5))
        point=Dot3D(endpoint(),radius=0.075,color=GOLD,resolution=(4,8))
        point.add_updater(lambda m:m.move_to(endpoint()))
        north=MathTex(r"|0\rangle",color=INK,font_size=27).move_to(ax.c2p(0,0,1.25))
        south=MathTex(r"|1\rangle",color=INK,font_size=27).move_to(ax.c2p(0,0,-1.25))
        self.add_fixed_orientation_mobjects(north,south)
        h=heading("A qubit's relative phase is a rotation")
        eq=formula(r"|\psi\rangle=\cos(\theta/2)|0\rangle+e^{i\varphi}\sin(\theta/2)|1\rangle")
        hud(self,h,eq)
        self.glide_to("hero",2.4,[Create(ax),FadeIn(sphere),Create(equator),Create(longitude)])
        self.play(Create(path),FadeIn(vector,point),run_time=1.2)
        self.orbit(30,3.6,[phase.animate.set_value(pi)])
        self.elevation(20,2.5,[phase.animate.set_value(1.65*pi)])
        self.glide_to(Shot3D("final three quarter",65,45,0.8),3,[phase.animate.set_value(TAU)])
        point.clear_updaters()

class CinematicWaveSlice(CinematicThreeDScene):
    """A moving spatial slice reveals the sum of two waves (not time evolution)."""
    def construct(self):
        self.camera.background_color=BACKGROUND
        self.begin_shot("establish")
        ax=xyz_axes([-3.2,3.2,1],[-3.2,3.2,1],[-1.5,1.5,0.5],(6.0,6.0,2.82))
        graph=surface(lambda x,y:ax.c2p(x,y,wave_height(x,y)),(-pi,pi),(-pi,pi),0.48,(20,20))
        y=ValueTracker(-2.8)
        cross=always_redraw(lambda:ParametricFunction(lambda t:
            ax.c2p(t,y.get_value(),wave_height(t,y.get_value())),
            t_range=[-pi,pi,0.08],color=GOLD,stroke_width=4))
        h=heading("Interference: a slice through two waves")
        eq=formula(r"z=0.65(\sin x+\sin y)\qquad (t=0)")
        hud(self,h,eq)
        self.glide_to("hero",2.5,[Create(ax),FadeIn(graph)])
        self.play(FadeIn(cross),run_time=0.7)
        self.orbit(38,3.8,[y.animate.set_value(0)])
        self.elevation(26,3,[y.animate.set_value(2.8)])
        self.glide_to(Shot3D("wide final",63,35,0.79),3,[y.animate.set_value(0)])

class CinematicLightCone(CinematicThreeDScene):
    """A 2+1 dimensional spacetime diagram in c=1 units."""
    def construct(self):
        self.camera.background_color=BACKGROUND
        self.begin_shot("establish")
        ax=xyz_axes([-2.2,2.2,1],[-2.2,2.2,1],[-2.2,2.2,1],(4.8,4.8,4.8))
        cone_top=surface(lambda r,a:ax.c2p(*light_cone_point(r,a,1)),(0.015,2),(0,TAU),0.22,(9,24))
        cone_bottom=surface(lambda r,a:ax.c2p(*light_cone_point(r,a,-1)),(0.015,2),(0,TAU),0.22,(9,24))
        generators=VGroup(*[Line(ax.c2p(0,0,0),ax.c2p(*light_cone_point(2,a,d)),
            color=CYAN if d==1 else MAGENTA,stroke_width=3) for d in (1,-1) for a in (0,pi/2,pi,1.5*pi)])
        event=Dot3D(ax.c2p(0,0,0),radius=0.095,color=GOLD,resolution=(4,8))
        future=MathTex(r"ct>0",color=CYAN,font_size=26).move_to(ax.c2p(0,0,2.35))
        past=MathTex(r"ct<0",color=MAGENTA,font_size=26).move_to(ax.c2p(0,0,-2.35))
        self.add_fixed_orientation_mobjects(future,past)
        h=heading("A light cone separates causal regions")
        eq=formula(r"(ct)^2-x^2-y^2=0\qquad(c=1\ \mathrm{units})")
        hud(self,h,eq)
        self.glide_to("hero",2.5,[Create(ax),FadeIn(event)])
        self.orbit(50,3.8,[FadeIn(cone_top,cone_bottom),layered_reveal(*generators)])
        self.elevation(85,2.6)
        self.glide_to(Shot3D("wide final",63,90,0.78),2.6)

class CinematicDerivative(Cinematic2DScene):
    """A 2D push-in to reveal the limiting local tangent."""
    def construct(self):
        self.camera.background_color=BACKGROUND
        ax=Axes(x_range=[-2.5,3.5,1],y_range=[-0.5,6.5,1],x_length=9.5,y_length=5,
            axis_config={"color":GRID,"stroke_width":1.5},tips=False)
        curve=ax.plot(parabola,x_range=[-2.5,3.5],color=CYAN,stroke_width=4)
        h=heading("Zoom in on the derivative")
        eq=formula(r"f(x)=x^2/2,\quad f'(1)=1")
        p=ax.c2p(1,parabola(1))
        dot=Dot(p,color=GOLD)
        step=ValueTracker(1.5)
        dot2=always_redraw(lambda:Dot(ax.c2p(1+step.get_value(),parabola(1+step.get_value())),color=MAGENTA))
        secant=always_redraw(lambda:ax.plot(lambda x:parabola(1)+secant_slope(1,step.get_value())*(x-1),
            x_range=[-0.5,2.9],color=GOLD,stroke_width=4))
        self.play(Write(h),Create(ax),Create(curve),Write(eq),run_time=1.8)
        self.play(FadeIn(dot,dot2),Create(secant),run_time=1)
        full_width=self.camera.frame.width
        # The heading and equation are world-space; deliberately dismiss them
        # before reframing instead of letting the camera crop them.
        self.play(FadeOut(h,eq),run_time=0.55)
        region=VGroup(dot.copy(),dot2.copy())
        self.focus(region,seconds=3.2,padding=0.9,min_width=5,
                   added_anims=[step.animate.set_value(0.3)])
        self.pan_to(p,seconds=2.5,added_anims=[step.animate.set_value(0.015)])
        self.zoom_out_to(full_width,ORIGIN,seconds=2.6)
        self.play(FadeIn(h,eq),run_time=0.7)
