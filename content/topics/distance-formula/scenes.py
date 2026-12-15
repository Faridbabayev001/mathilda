from manim import *

from shared.style import *


class PythagorasOnGrid(Scene):
    """Distance between A(1; 1) and B(5; 4): a right triangle with legs 4 and 3, hypotenuse 5."""

    def construct(self):
        plane = NumberPlane(x_range=[-1, 7, 1], y_range=[-1, 6, 1], x_length=7.2, y_length=6.3,
                            background_line_style={"stroke_color": MUTED, "stroke_opacity": 0.35},
                            axis_config={"color": TEXT_COLOR}).to_edge(LEFT, buff=0.5)
        nums = VGroup(*[MathTex(str(k), font_size=22, color=MUTED).next_to(plane.c2p(k, 0), DOWN, buff=0.08) for k in range(1, 7)],
                      *[MathTex(str(k), font_size=22, color=MUTED).next_to(plane.c2p(0, k), LEFT, buff=0.08) for k in range(1, 6)])
        self.play(Create(plane), FadeIn(nums))
        A, B, C = plane.c2p(1, 1), plane.c2p(5, 4), plane.c2p(5, 1)
        da, db = Dot(A, color=PRIMARY, radius=0.11), Dot(B, color=PRIMARY, radius=0.11)
        la = MathTex(r"A(1;\,1)", color=PRIMARY, font_size=36).next_to(A, DL, buff=0.1)
        lb = MathTex(r"B(5;\,4)", color=PRIMARY, font_size=36).next_to(B, UR, buff=0.1)
        self.play(GrowFromCenter(da), GrowFromCenter(db), Write(la), Write(lb))
        ab = Line(A, B, color=ACCENT, stroke_width=6)
        self.play(Create(ab))
        dx = Line(A, C, color=SECONDARY, stroke_width=6)
        dy = Line(C, B, color=HIGHLIGHT, stroke_width=6)
        ra = RightAngle(Line(C, A), Line(C, B), length=0.3, color=TEXT_COLOR)
        self.play(Create(dx), Create(dy), Create(ra))
        lx = MathTex("5 - 1 = 4", color=SECONDARY, font_size=34).next_to(dx, DOWN, buff=0.2)
        ly = MathTex("4 - 1 = 3", color=HIGHLIGHT, font_size=34).next_to(dy, RIGHT, buff=0.15)
        self.play(Write(lx), Write(ly))
        res = VGroup(MathTex(r"d^2 = 4^2 + 3^2 = 25", font_size=44),
                     MathTex(r"d = 5", font_size=TITLE_SIZE - 8, color=ACCENT),
                     MathTex(r"d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}", font_size=36, color=PRIMARY))
        res.arrange(DOWN, buff=0.5, aligned_edge=LEFT).next_to(plane, RIGHT, buff=0.4).shift(UP * 0.6)
        for r in res:
            self.play(Write(r), run_time=0.9)
        self.wait(2)
