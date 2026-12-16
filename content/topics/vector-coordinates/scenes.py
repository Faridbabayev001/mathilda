from manim import *

from shared.style import *


class StepsXY(Scene):
    """The arrow (3; 2) is 3 steps along x and 2 steps along y; from any start the coordinates are end − start."""

    def construct(self):
        plane = NumberPlane(x_range=[-6, 6, 1], y_range=[-3.5, 3.5, 1], x_length=10.2, y_length=7,
                            background_line_style={"stroke_color": MUTED, "stroke_width": 1, "stroke_opacity": 0.4},
                            axis_config={"stroke_color": MUTED}).shift(LEFT * 1.6)
        plane.add_coordinates(font_size=22)
        self.play(Create(plane), run_time=1.5)
        c = plane.c2p
        O = c(0, 0)

        # Unit vectors
        i = Arrow(O, c(1, 0), buff=0, color=SECONDARY, stroke_width=7, max_tip_length_to_length_ratio=0.3)
        j = Arrow(O, c(0, 1), buff=0, color=HIGHLIGHT, stroke_width=7, max_tip_length_to_length_ratio=0.3)
        li = MathTex(r"\vec i", color=SECONDARY, font_size=40).next_to(i, DOWN, buff=0.1)
        lj = MathTex(r"\vec j", color=HIGHLIGHT, font_size=40).next_to(j, LEFT, buff=0.1)
        self.play(GrowArrow(i), GrowArrow(j), Write(li), Write(lj))

        # a = 3i + 2j: three x-steps, then two y-steps
        steps = VGroup(*[Arrow(c(k, 0), c(k + 1, 0), buff=0, color=SECONDARY, stroke_width=6, max_tip_length_to_length_ratio=0.3)
                         for k in range(3)],
                       *[Arrow(c(3, k), c(3, k + 1), buff=0, color=HIGHLIGHT, stroke_width=6, max_tip_length_to_length_ratio=0.3)
                         for k in range(2)])
        self.play(LaggedStart(*[TransformFromCopy(i if n < 3 else j, s) for n, s in enumerate(steps)], lag_ratio=0.4), run_time=2.5)
        a = Arrow(O, c(3, 2), buff=0, color=ACCENT, stroke_width=8, max_tip_length_to_length_ratio=0.12)
        la = MathTex(r"\vec a = (3;\,2)", color=ACCENT, font_size=42).next_to(a.get_center(), UL, buff=0.1)
        la.add_background_rectangle(color=BG_COLOR, opacity=0.85, buff=0.05)
        self.play(GrowArrow(a), Write(la))
        eq = MathTex(r"\vec a = 3\vec i + 2\vec j", font_size=BODY_SIZE + 2).to_corner(UR, buff=0.4)
        eq.add_background_rectangle(color=BG_COLOR, opacity=0.9, buff=0.12)
        self.play(Write(eq))
        self.wait(0.5)

        # From A(-4; -2) to B(-1; 0): the same steps, end minus start
        self.play(FadeOut(steps), FadeOut(i), FadeOut(j), FadeOut(li), FadeOut(lj))
        A, B = c(-4, -2), c(-1, 0)
        dA = Dot(A, color=TEXT_COLOR)
        dB = Dot(B, color=TEXT_COLOR)
        lA = MathTex("A(-4;\,-2)", font_size=32).next_to(A, DOWN, buff=0.15).add_background_rectangle(color=BG_COLOR, opacity=0.85)
        lB = MathTex("B(-1;\,0)", font_size=32).next_to(B, UP, buff=0.15).add_background_rectangle(color=BG_COLOR, opacity=0.85)
        self.play(FadeIn(dA), FadeIn(dB), FadeIn(lA), FadeIn(lB))
        self.play(TransformFromCopy(a, Arrow(A, B, buff=0, color=ACCENT, stroke_width=8, max_tip_length_to_length_ratio=0.12)), run_time=1.5)
        ab = MathTex(r"\overrightarrow{AB} = (-1 - (-4);\ 0 - (-2)) = (3;\,2)", font_size=34).next_to(eq, DOWN, buff=0.35, aligned_edge=RIGHT)
        ab.add_background_rectangle(color=BG_COLOR, opacity=0.9, buff=0.12)
        ln = MathTex(r"|\vec a| = \sqrt{3^2 + 2^2} = \sqrt{13}", color=PRIMARY, font_size=36).next_to(ab, DOWN, buff=0.3, aligned_edge=RIGHT)
        ln.add_background_rectangle(color=BG_COLOR, opacity=0.9, buff=0.12)
        self.play(Write(ab))
        self.play(Write(ln))
        self.wait(2)
