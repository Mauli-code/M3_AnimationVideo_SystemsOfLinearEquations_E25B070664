"""
Scene 3 — Draw the two lines  (0:55 – 2:05)
Target: 70 s
"""
from manim import *

BG="#0d1117"; GREEN_L="#4ade80"; PINK_L="#f472b6"; YELLOW_L="#fbbf24"
BLUE_L="#60a5fa"; WHITE_L="#f1f5f9"; GREY_L="#94a3b8"; ORANGE_L="#fb923c"

def make_axes():
    ax = Axes(
        x_range=[-0.5,4.5,1], y_range=[-1.5,4.5,1],
        x_length=7.0, y_length=6.0,
        axis_config={"include_tip":True,"tip_length":0.22,
                     "stroke_color":"#475569","stroke_width":2},
    )
    x_nums = VGroup(*[
        Text(str(n),font_size=20,color="#475569").next_to(ax.c2p(n,0),DOWN,buff=0.18)
        for n in range(0,5)])
    y_nums = VGroup(*[
        Text(str(n),font_size=20,color="#475569").next_to(ax.c2p(0,n),LEFT,buff=0.18)
        for n in range(-1,5)])
    xl = Text("x",font_size=24,color=GREY_L).next_to(ax.c2p(4.5,0),RIGHT,buff=0.1)
    yl = Text("y",font_size=24,color=GREY_L).next_to(ax.c2p(0,4.5),UP,  buff=0.1)
    return ax, VGroup(x_nums,y_nums,xl,yl)

class Scene03TwoLines(Scene):
    def construct(self):
        self.camera.background_color = BG

        ax, ax_labels = make_axes()
        VGroup(ax,ax_labels).scale(0.88).shift(LEFT*0.6+DOWN*0.2)

        heading = Text("Plotting the equations",font_size=38,color=WHITE_L,weight=BOLD)
        heading.to_edge(UP,buff=0.4)
        self.play(Write(heading), run_time=0.8)
        self.play(Create(ax), FadeIn(ax_labels), run_time=1.0)

        # ── Line 1 ────────────────────────────────────────────────────────────
        line1 = ax.plot(lambda x:3-x, color=GREEN_L, x_range=[-0.3,3.8], stroke_width=4)
        lab1a = Text("x + y = 3",font_size=26,color=GREEN_L).to_corner(UR,buff=0.5).shift(DOWN*0.2)
        lab1b = Text("y = 3 − x",font_size=22,color=GREEN_L).next_to(lab1a,DOWN,buff=0.12)

        d1a = Dot(ax.c2p(0,3),color=GREEN_L,radius=0.10)
        d1b = Dot(ax.c2p(3,0),color=GREEN_L,radius=0.10)
        l1a = Text("(0,3)",font_size=20,color=GREEN_L).next_to(d1a,UL,buff=0.08)
        l1b = Text("(3,0)",font_size=20,color=GREEN_L).next_to(d1b,DR,buff=0.08)

        self.play(Write(lab1a), run_time=0.6)
        self.play(FadeIn(lab1b), run_time=0.4)
        self.wait(2.0)
        self.play(FadeIn(d1a,scale=1.5), Write(l1a), run_time=0.5)
        self.wait(1.5)
        self.play(FadeIn(d1b,scale=1.5), Write(l1b), run_time=0.5)
        self.wait(1.5)
        self.play(Create(line1), run_time=1.4)
        self.wait(3.0)   # narrate: "this is the first line"

        # ── Line 2 ────────────────────────────────────────────────────────────
        line2 = ax.plot(lambda x:x-1, color=PINK_L, x_range=[0.0,4.3], stroke_width=4)
        lab2a = Text("x − y = 1",font_size=26,color=PINK_L).to_corner(UR,buff=0.5).shift(DOWN*1.3)
        lab2b = Text("y = x − 1",font_size=22,color=PINK_L).next_to(lab2a,DOWN,buff=0.12)

        d2a = Dot(ax.c2p(1,0),color=PINK_L,radius=0.10)
        d2b = Dot(ax.c2p(3,2),color=PINK_L,radius=0.10)
        l2a = Text("(1,0)",font_size=20,color=PINK_L).next_to(d2a,DR,buff=0.08)
        l2b = Text("(3,2)",font_size=20,color=PINK_L).next_to(d2b,UR,buff=0.08)

        self.play(Write(lab2a), run_time=0.6)
        self.play(FadeIn(lab2b), run_time=0.4)
        self.wait(2.0)
        self.play(FadeIn(d2a,scale=1.5), Write(l2a), run_time=0.5)
        self.wait(1.5)
        self.play(FadeIn(d2b,scale=1.5), Write(l2b), run_time=0.5)
        self.wait(1.5)
        self.play(Create(line2), run_time=1.4)
        self.wait(3.0)   # narrate: "this is the second line"

        # ── Intersection ──────────────────────────────────────────────────────
        int_pt  = ax.c2p(2,1)
        int_dot = Dot(int_pt, color=YELLOW_L, radius=0.14, z_index=3)
        int_ring= Circle(radius=0.28,color=YELLOW_L,stroke_width=3).move_to(int_pt)
        int_lab = Text("(2, 1)",font_size=28,color=YELLOW_L,weight=BOLD)
        int_lab.next_to(int_dot,UR,buff=0.15)
        h_dash  = DashedLine(int_pt,ax.c2p(0,1),color=YELLOW_L,stroke_width=1.5,dash_length=0.12)
        v_dash  = DashedLine(int_pt,ax.c2p(2,0),color=YELLOW_L,stroke_width=1.5,dash_length=0.12)

        self.play(FadeIn(int_dot,scale=2.0), run_time=0.6)
        self.play(Create(int_ring), run_time=0.6)
        self.play(Write(int_lab), run_time=0.5)
        self.play(Create(h_dash), Create(v_dash), run_time=0.8)
        self.wait(2.0)

        explain = VGroup(
            Text("(2, 1) lies on BOTH lines.",font_size=28,color=YELLOW_L,weight=BOLD),
            Text("2 + 1 = 3  ✓     and     2 − 1 = 1  ✓",font_size=28,color=WHITE_L),
        ).arrange(DOWN,buff=0.22).to_edge(DOWN,buff=0.45)
        self.play(FadeIn(explain[0],shift=UP*0.2), run_time=0.8)
        self.wait(2.0)
        self.play(FadeIn(explain[1],shift=UP*0.2), run_time=0.8)
        self.wait(48.0)   # hold for narration

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
