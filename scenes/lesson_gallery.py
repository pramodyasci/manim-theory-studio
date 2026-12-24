"""Original starter scenes, composed from CE's built-in animation primitives."""
from manim import *
import math
import numpy as np
from theory_studio.models import (parabola, secant_slope, square_wave_partial,
    right_wave, left_wave, standing_wave, well_probability)
from theory_studio.visuals import axes, title, footer

class DerivativeConcept(Scene):
    def construct(self):
        head = title("The derivative is the limit of a secant")
        ax = axes([-2,3,1],[-0.5,5,1],9.5,4.6)
        curve = ax.plot(parabola,x_range=[-2,3],color=BLUE)
        x0 = 1.0
        h = ValueTracker(1.5)
        base = Dot(ax.c2p(x0,parabola(x0)),color=TEAL)
        other = always_redraw(lambda: Dot(ax.c2p(x0+h.get_value(),
            parabola(x0+h.get_value())),color=YELLOW))
        secant = always_redraw(lambda: ax.plot(
            lambda x: parabola(x0)+secant_slope(x0,h.get_value())*(x-x0),
            x_range=[-1.0,2.6],color=YELLOW))
        eq = MathTex(r"f(x)=\frac{x^2}{2},\quad f'(1)=1",font_size=35).to_edge(DOWN)
        self.play(Write(head),Create(ax),Create(curve),run_time=1.5)
        self.play(FadeIn(base,other),Create(secant),Write(eq))
        self.play(h.animate.set_value(0.015),run_time=4,rate_func=smooth)
        tangent = ax.plot(lambda x: parabola(x0)+(x-x0),x_range=[-1,2.6],color=TEAL)
        self.remove(secant,other)
        self.play(Create(tangent),run_time=1)

class MatrixConcept(Scene):
    def construct(self):
        head=title("A matrix transforms the plane")
        plane=NumberPlane(x_range=[-4,4,1],y_range=[-2.5,2.5,1],
            x_length=8,y_length=5,background_line_style={"stroke_opacity":0.35}).shift(DOWN*0.1)
        u=Arrow(plane.c2p(0,0),plane.c2p(1,0),buff=0,color=TEAL)
        v=Arrow(plane.c2p(0,0),plane.c2p(0,1),buff=0,color=YELLOW)
        formula=MathTex(r"A=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad\det A=1",
            font_size=36).to_edge(DOWN)
        self.play(Write(head),Create(plane),GrowArrow(u),GrowArrow(v))
        self.play(Write(formula))
        origin=plane.c2p(0,0)
        # CE's linear transformation primitive; equal x/y visual scales.
        target=VGroup(plane,u,v).copy().apply_matrix([[1,1],[0,1]],about_point=origin)
        self.play(Transform(VGroup(plane,u,v),target),run_time=4)

class FourierConcept(Scene):
    def construct(self):
        head=title("A square wave from sine harmonics")
        ax=axes([-PI,PI,PI/2],[-1.5,1.5,0.5],10,4.6)
        curve=ax.plot(lambda x:square_wave_partial(x,1),color=TEAL)
        counter=Integer(1,color=YELLOW,font_size=36)
        label=VGroup(Text("Odd harmonics:",font_size=25),counter).arrange(RIGHT).to_edge(DOWN)
        self.play(Write(head),Create(ax),Create(curve),FadeIn(label))
        for n in (2,3,5,9,15):
            target=ax.plot(lambda x:square_wave_partial(x,n),color=TEAL,
                           x_range=[-PI,PI,0.015])
            self.play(Transform(curve,target),counter.animate.set_value(n),run_time=0.9)
        self.play(Indicate(curve),run_time=0.7)

class InterferenceConcept(Scene):
    def construct(self):
        head=title("Two travelling waves make a standing wave")
        ax=axes([-PI,PI,PI/2],[-2.4,2.4,1],10,4.7)
        t=ValueTracker(0)
        a=always_redraw(lambda:ax.plot(lambda x:right_wave(x,t.get_value()),color=BLUE))
        b=always_redraw(lambda:ax.plot(lambda x:left_wave(x,t.get_value()),color=YELLOW))
        total=always_redraw(lambda:ax.plot(lambda x:standing_wave(x,t.get_value()),
                                            color=TEAL,stroke_width=5))
        eq=MathTex(r"\sin(x-t)+\sin(x+t)=2\sin x\cos t",font_size=35).to_edge(DOWN)
        self.play(Write(head),Create(ax),FadeIn(a,b,total),Write(eq))
        self.play(t.animate.set_value(TAU),run_time=6,rate_func=linear)

class RelativityConcept(Scene):
    def construct(self):
        head=title("Light cones stay invariant under a Lorentz boost")
        ax=axes([-3,3,1],[-3,3,1],5,5)
        labels=VGroup(MathTex("x",font_size=28).next_to(ax.x_axis,RIGHT,buff=0.1),
                      MathTex("ct",font_size=28).next_to(ax.y_axis,UP,buff=0.1))
        cone=VGroup(Line(ax.c2p(-3,-3),ax.c2p(3,3),color=YELLOW),
                    Line(ax.c2p(-3,3),ax.c2p(3,-3),color=YELLOW))
        beta=ValueTracker(0)
        xprime=always_redraw(lambda:Line(ax.c2p(-2.8,-2.8*beta.get_value()),
                        ax.c2p(2.8,2.8*beta.get_value()),color=TEAL))
        tprime=always_redraw(lambda:Line(ax.c2p(-2.8*beta.get_value(),-2.8),
                        ax.c2p(2.8*beta.get_value(),2.8),color=BLUE))
        bnum=DecimalNumber(0,num_decimal_places=2,font_size=30)
        bnum.add_updater(lambda m:m.set_value(beta.get_value()))
        badge=VGroup(MathTex(r"\beta=v/c=",font_size=30),bnum).arrange(RIGHT).to_edge(RIGHT)
        caption=footer("Gold: light rays | Teal: x' axis | Blue: ct' axis")
        self.play(Write(head),Create(ax),Create(cone),FadeIn(labels,badge,caption))
        self.play(FadeIn(xprime,tprime))
        self.play(beta.animate.set_value(0.7),run_time=4,rate_func=smooth)
        self.play(beta.animate.set_value(-0.4),run_time=3,rate_func=smooth)

class QuantumWellConcept(Scene):
    def construct(self):
        head=title("Quantum probability in an infinite well")
        ax=axes([0,1,0.25],[0,2.3,0.5],9.5,4.4)
        L=1.0
        density=ax.plot(lambda x:well_probability(x,1,L),x_range=[0,L,0.01],color=TEAL)
        walls=VGroup(Line(ax.c2p(0,0),ax.c2p(0,2.3),color=GREY_B),
                     Line(ax.c2p(1,0),ax.c2p(1,2.3),color=GREY_B))
        n= MathTex(r"n=1,\quad |\psi_n(x)|^2=2\sin^2(n\pi x)",font_size=34).to_edge(DOWN)
        self.play(Write(head),Create(ax),Create(walls),Create(density),Write(n))
        for mode in range(2,5):
            target=ax.plot(lambda x:well_probability(x,mode,L),x_range=[0,L,0.01],color=TEAL)
            nxt=MathTex(rf"n={mode},\quad |\psi_n(x)|^2=2\sin^2(n\pi x)",font_size=34).to_edge(DOWN)
            self.play(Transform(density,target),Transform(n,nxt),run_time=1.5)
        self.play(Indicate(density),run_time=0.8)
