"""
Scene 1 — Hook  (0:00 – 0:25)
Target: 25 s
"""
from manim import *

BG="#0d1117"; GREEN_L="#4ade80"; PINK_L="#f472b6"; YELLOW_L="#fbbf24"
BLUE_L="#60a5fa"; WHITE_L="#f1f5f9"; GREY_L="#94a3b8"

class Scene01Hook(Scene):
    def construct(self):
        self.camera.background_color = BG

        title = Text("Systems of Linear Equations",
                     font_size=52, color=WHITE_L, weight=BOLD).move_to(UP*1.8)
        subtitle = Text("Why Two Lines Meet",
                        font_size=36, color=BLUE_L).next_to(title, DOWN, buff=0.3)
        name_line = Text("Shrungar Maske",
                         font_size=28, color=GREY_L).next_to(subtitle, DOWN, buff=0.5)
        id_line   = Text("Student ID: E25B070664",
                         font_size=22, color=GREY_L).next_to(name_line, DOWN, buff=0.18)
        course    = Text("M3 — Linear Algebra & Calculus",
                         font_size=22, color=GREY_L).next_to(id_line, DOWN, buff=0.14)

        self.play(Write(title), run_time=1.4)
        self.play(FadeIn(subtitle, shift=UP*0.2), run_time=0.8)
        self.play(FadeIn(name_line), FadeIn(id_line), FadeIn(course), run_time=0.8)
        self.wait(2.0)   # hold title so viewer can read

        question = Text(
            "Can two numbers add up to 3\nand have a difference of 1?",
            font_size=38, color=YELLOW_L, line_spacing=1.4,
        ).to_edge(DOWN, buff=0.7)
        self.play(FadeIn(question, shift=UP*0.3), run_time=1.0)
        self.wait(18.0)   # narration hold

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
