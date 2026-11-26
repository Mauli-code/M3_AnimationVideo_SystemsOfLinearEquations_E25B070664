"""
Scene 5 — Interpret the graph  (3:30 – 4:40)
Target: 70 s
"""
from manim import *

BG="#0d1117"; GREEN_L="#4ade80"; PINK_L="#f472b6"; YELLOW_L="#fbbf24"
BLUE_L="#60a5fa"; WHITE_L="#f1f5f9"; GREY_L="#94a3b8"; ORANGE_L="#fb923c"

class Scene05Interpret(Scene):
    def construct(self):
        self.camera.background_color = BG

        heading = Text("Interpreting the System",font_size=40,color=WHITE_L,weight=BOLD)
        heading.to_edge(UP,buff=0.4)
        self.play(Write(heading), run_time=0.9)

        # Matrix form
        mat_title = Text("Write the system as  Ax = b:",font_size=30,color=GREY_L)
        mat_title.next_to(heading,DOWN,buff=0.4)
        self.play(FadeIn(mat_title), run_time=0.6)

        def col_vec(entries, color=WHITE_L):
            rows = VGroup(*[Text(e,font_size=36,color=color) for e in entries])
            rows.arrange(DOWN,buff=0.25)
            lb = Text("[",font_size=72,color=color).next_to(rows,LEFT, buff=0.08)
            rb = Text("]",font_size=72,color=color).next_to(rows,RIGHT,buff=0.08)
            return VGroup(lb,rows,rb)

        A  = col_vec(["1   1","1  −1"], color=BLUE_L)
        x  = col_vec(["x","y"], color=YELLOW_L)
        eq = Text("=",font_size=44,color=WHITE_L)
        b  = col_vec(["3","1"], color=ORANGE_L)
        mat_row = VGroup(A,x,eq,b).arrange(RIGHT,buff=0.35).move_to(UP*0.5)

        lA = Text("A",font_size=22,color=BLUE_L).next_to(A,UP,buff=0.08)
        lx = Text("x",font_size=22,color=YELLOW_L).next_to(x,UP,buff=0.08)
        lb2= Text("b",font_size=22,color=ORANGE_L).next_to(b,UP,buff=0.08)

        self.play(Write(mat_row), run_time=1.4)
        self.play(FadeIn(lA),FadeIn(lx),FadeIn(lb2), run_time=0.5)
        self.wait(8.0)   # explain matrix form

        self.play(*[FadeOut(m) for m in [mat_title,mat_row,lA,lx,lb2]], run_time=0.6)

        # Three outcomes
        ot = Text("Every linear system has one of three outcomes:",
                  font_size=28,color=WHITE_L)
        ot.next_to(heading,DOWN,buff=0.3)
        self.play(FadeIn(ot), run_time=0.6)

        def mini_ax(shift_v):
            return Axes(
                x_range=[-2,2,1],y_range=[-2,2,1],
                x_length=3.2,y_length=3.2,
                axis_config={"include_tip":True,"tip_length":0.15,
                             "stroke_color":"#334155","stroke_width":2},
            ).shift(shift_v)

        ax1=mini_ax(LEFT*4.4+DOWN*0.6)
        ax2=mini_ax(ORIGIN  +DOWN*0.6)
        ax3=mini_ax(RIGHT*4.4+DOWN*0.6)

        c1l1=ax1.plot(lambda x: x+1,  color=GREEN_L,x_range=[-1.9,0.9],stroke_width=3)
        c1l2=ax1.plot(lambda x:-x+0.5,color=PINK_L, x_range=[-1.9,1.9],stroke_width=3)
        c1d =Dot(ax1.c2p(-0.25,0.75),color=YELLOW_L,radius=0.1)
        cap1=Text("One solution\n(lines cross)",font_size=18,color=YELLOW_L)
        cap1.next_to(ax1,DOWN,buff=0.22)

        c2l1=ax2.plot(lambda x: x+1,color=GREEN_L,x_range=[-1.9,0.9],stroke_width=3)
        c2l2=ax2.plot(lambda x: x-1,color=PINK_L, x_range=[-0.9,1.9],stroke_width=3)
        cap2=Text("No solution\n(parallel lines)",font_size=18,color=ORANGE_L)
        cap2.next_to(ax2,DOWN,buff=0.22)

        c3l1=ax3.plot(lambda x:x+0.5,color=GREEN_L,x_range=[-1.9,1.5],stroke_width=5)
        c3l2=ax3.plot(lambda x:x+0.5,color=PINK_L, x_range=[-1.9,1.5],
                      stroke_width=2,stroke_opacity=0.5)
        cap3=Text("Infinitely many\nsolutions",font_size=18,color=GREEN_L)
        cap3.next_to(ax3,DOWN,buff=0.22)

        for ax,curves,dot_obj,cap in [
            (ax1,[c1l1,c1l2],c1d, cap1),
            (ax2,[c2l1,c2l2],None,cap2),
            (ax3,[c3l1,c3l2],None,cap3),
        ]:
            self.play(Create(ax), run_time=0.5)
            self.play(*[Create(c) for c in curves], run_time=0.8)
            if dot_obj: self.play(FadeIn(dot_obj,scale=1.5),run_time=0.4)
            self.play(FadeIn(cap,shift=UP*0.1),run_time=0.5)
            self.wait(5.0)   # narrate each outcome

        self.wait(35.0)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
