"""
Scene 2 — Explain one equation  (0:25 – 0:55)
Target: 30 s
"""
from manim import *

BG="#0d1117"; GREEN_L="#4ade80"; YELLOW_L="#fbbf24"; BLUE_L="#60a5fa"
WHITE_L="#f1f5f9"; GREY_L="#94a3b8"; ORANGE_L="#fb923c"

class Scene02OneEquation(Scene):
    def construct(self):
        self.camera.background_color = BG

        heading = Text("What does  x + y = 3  mean?",
                       font_size=42, color=WHITE_L, weight=BOLD).to_edge(UP, buff=0.55)
        self.play(Write(heading), run_time=1.0)

        eq_orig = Text("x + y = 3", font_size=56, color=GREEN_L).move_to(UP*1.5)
        self.play(FadeIn(eq_orig, shift=DOWN*0.2), run_time=0.8)
        self.wait(3.0)   # narrate: "x plus y equals 3 — x and y are unknowns"

        arrow = Arrow(eq_orig.get_bottom()+DOWN*0.1,
                      eq_orig.get_bottom()+DOWN*1.0,
                      color=GREY_L, buff=0.05, stroke_width=2)
        note  = Text("solve for y", font_size=22, color=GREY_L).next_to(arrow, RIGHT, buff=0.2)
        eq_rw = Text("y = 3 − x", font_size=56, color=GREEN_L).move_to(UP*0.3)

        self.play(GrowArrow(arrow), FadeIn(note), run_time=0.6)
        self.play(Write(eq_rw), run_time=0.8)
        self.wait(3.0)   # narrate rearrangement
        self.play(FadeOut(arrow), FadeOut(note), run_time=0.4)

        pt_title = Text("Pick any x — y is determined:", font_size=28, color=GREY_L)
        pt_title.move_to(DOWN*0.9)
        self.play(FadeIn(pt_title), run_time=0.5)

        pt1 = Text("x = 0  →  y = 3 − 0 = 3     →  point (0, 3)",
                   font_size=30, color=YELLOW_L)
        pt2 = Text("x = 3  →  y = 3 − 3 = 0     →  point (3, 0)",
                   font_size=30, color=ORANGE_L)
        pts = VGroup(pt1, pt2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(DOWN*1.9)

        self.play(FadeIn(pt1, shift=RIGHT*0.2), run_time=0.7)
        self.wait(3.0)
        self.play(FadeIn(pt2, shift=RIGHT*0.2), run_time=0.7)
        self.wait(3.0)

        insight = Text(
            "Every (x, y) pair satisfying x + y = 3 lies on a straight line.",
            font_size=24, color=BLUE_L,
        ).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(insight, shift=UP*0.2), run_time=0.8)
        self.wait(11.0)

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
