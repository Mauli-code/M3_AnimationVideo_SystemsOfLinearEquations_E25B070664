"""
Scene 4 — Algebra check  (2:05 – 3:30)
Target: 85 s
"""
from manim import *

BG="#0d1117"; GREEN_L="#4ade80"; PINK_L="#f472b6"; YELLOW_L="#fbbf24"
BLUE_L="#60a5fa"; WHITE_L="#f1f5f9"; GREY_L="#94a3b8"

class Scene04Algebra(Scene):
    def construct(self):
        self.camera.background_color = BG

        heading = Text("Solving with Algebra",font_size=42,color=WHITE_L,weight=BOLD)
        heading.to_edge(UP,buff=0.55)
        self.play(Write(heading), run_time=0.9)

        recap = VGroup(
            Text("From equation 1:",font_size=26,color=GREY_L),
            Text("y = 3 − x",font_size=36,color=GREEN_L),
            Text("From equation 2:",font_size=26,color=GREY_L),
            Text("y = x − 1", font_size=36,color=PINK_L),
        ).arrange(DOWN,buff=0.22,aligned_edge=LEFT).move_to(UP*1.3+LEFT*3.5)
        self.play(FadeIn(recap), run_time=1.0)
        self.wait(3.0)

        since = Text("Both equal y, so set them equal:",font_size=28,color=GREY_L)
        since.move_to(UP*0.3)
        self.play(FadeIn(since,shift=UP*0.2), run_time=0.7)
        self.wait(2.0)

        steps = [
            ("3 − x  =  x − 1",  WHITE_L,  "set the two expressions equal",   4.0),
            ("3  =  2x − 1",      WHITE_L,  "add x to both sides",             4.0),
            ("4  =  2x",          WHITE_L,  "add 1 to both sides",             4.0),
            ("x  =  2",           YELLOW_L, "divide both sides by 2",          5.0),
        ]
        step_mobs = []
        note_mobs = []
        for i,(txt,col,note_txt,wait_t) in enumerate(steps):
            mob  = Text(txt, font_size=42,color=col,weight=BOLD).move_to([1.0,-0.4-i*1.0,0])
            note = Text(note_txt,font_size=20,color=GREY_L).next_to(mob,RIGHT,buff=0.5)
            step_mobs.append(mob); note_mobs.append(note)
            self.play(FadeIn(mob,shift=RIGHT*0.3), run_time=0.7)
            self.play(FadeIn(note,shift=LEFT*0.1), run_time=0.4)
            self.wait(wait_t)

        # ── Substitute x = 2 ──────────────────────────────────────────────────
        self.play(*[FadeOut(m) for m in step_mobs[:-1]+note_mobs+[recap,since]], run_time=0.6)
        x_res = step_mobs[-1].copy().move_to(UP*2.0+LEFT*2.5)
        self.play(FadeOut(step_mobs[-1]), FadeIn(x_res), run_time=0.5)

        sub_note = Text("Substitute x = 2 into  y = x − 1:",font_size=30,color=GREY_L)
        sub_note.move_to(UP*0.9)
        self.play(FadeIn(sub_note,shift=UP*0.2), run_time=0.7)
        self.wait(2.0)

        y_steps = [("y  =  2 − 1", WHITE_L, 3.0), ("y  =  1", YELLOW_L, 4.0)]
        y_mobs  = []
        for i,(txt,col,wt) in enumerate(y_steps):
            m = Text(txt,font_size=46,color=col,weight=BOLD).move_to([0.3,-i*1.1,0])
            y_mobs.append(m)
            self.play(FadeIn(m,shift=RIGHT*0.3), run_time=0.7)
            self.wait(wt)

        # ── Verify ────────────────────────────────────────────────────────────
        self.play(*[FadeOut(m) for m in y_mobs+[sub_note,x_res]], run_time=0.5)

        vt = Text("Verify both original equations:",font_size=32,color=WHITE_L).move_to(UP*1.8)
        self.play(FadeIn(vt), run_time=0.6)
        self.wait(1.5)

        chk1 = Text("x + y = 3  :   2 + 1 = 3  ✓",font_size=38,color=GREEN_L)
        chk2 = Text("x − y = 1  :   2 − 1 = 1  ✓",font_size=38,color=PINK_L)
        VGroup(chk1,chk2).arrange(DOWN,buff=0.45).move_to(DOWN*0.1)

        self.play(FadeIn(chk1,shift=RIGHT*0.3), run_time=0.8)
        self.wait(3.0)
        self.play(FadeIn(chk2,shift=RIGHT*0.3), run_time=0.8)
        self.wait(3.0)

        sol_txt = Text("Solution:  x = 2 ,  y = 1",font_size=38,color=YELLOW_L,weight=BOLD)
        sol_txt.to_edge(DOWN,buff=0.6)
        sol_box = SurroundingRectangle(sol_txt,color=YELLOW_L,buff=0.2,corner_radius=0.15)
        self.play(Write(sol_txt), Create(sol_box), run_time=1.0)
        self.wait(39.0)

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
