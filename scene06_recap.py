"""
Scene 6 — Recap and credits  (4:40 – 5:10)
Target: 30 s
"""
from manim import *

BG="#0d1117"; YELLOW_L="#fbbf24"; WHITE_L="#f1f5f9"; GREY_L="#94a3b8"; ORANGE_L="#fb923c"

class Scene06Recap(Scene):
    def construct(self):
        self.camera.background_color = BG

        line1 = Text("Each equation gives us a line.",font_size=44,color=WHITE_L)
        line2 = Text("The point on BOTH lines is the solution.",
                     font_size=44,color=YELLOW_L,weight=BOLD)
        takeaway = VGroup(line1,line2).arrange(DOWN,buff=0.45).move_to(UP*1.6)

        self.play(Write(line1), run_time=1.2)
        self.wait(1.5)
        self.play(Write(line2), run_time=1.2)
        self.wait(1.5)

        ex = Text(
            "x + y = 3  and  x − y = 1   →   x = 2,  y = 1",
            font_size=28,color=GREY_L,
        ).next_to(takeaway,DOWN,buff=0.55)
        self.play(FadeIn(ex,shift=UP*0.2), run_time=0.8)
        self.wait(2.5)

        div = Line(LEFT*6,RIGHT*6,color="#334155",stroke_width=1).move_to(DOWN*0.9)
        self.play(Create(div), run_time=0.5)

        credits = VGroup(
            Text("Video by Shrungar Maske  |  M3 Internal Assessment 2024",
                 font_size=20,color=GREY_L),
            Text("Reference: Lay, D. — Linear Algebra and Its Applications, 5th ed.",
                 font_size=18,color=GREY_L),
            Text("Animation: Manim Community v0.18+  (manim.community)",
                 font_size=18,color=GREY_L),
            Text("AI Disclosure: Kiro AI assisted with animation code scaffolding.",
                 font_size=18,color=ORANGE_L),
            Text("Background music: [add track name and license here]",
                 font_size=18,color=GREY_L),
        ).arrange(DOWN,buff=0.2,aligned_edge=LEFT).next_to(div,DOWN,buff=0.3)

        for ln in credits:
            self.play(FadeIn(ln,shift=UP*0.08), run_time=0.35)

        self.wait(23.0)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
