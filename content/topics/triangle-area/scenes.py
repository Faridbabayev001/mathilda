from manim import *

from shared.style import *


class HalfParallelogram(Scene):
    """A triangle plus a half-turned copy of itself makes a parallelogram a × h: the triangle is half of it."""

    def construct(self):
        a, h, sk = 4.2, 2.8, 1.3
        O = np.array([-5.6, -1.8, 0])
        A, B, C = O, O + RIGHT * a, O + RIGHT * sk + UP * h
        t = Polygon(A, B, C, color=TEXT_COLOR, stroke_width=5, fill_color=PRIMARY, fill_opacity=0.75)
        self.play(Create(t), t.animate.set_fill(PRIMARY, 0.75))
        la = MathTex("a", font_size=44).next_to(Line(A, B), DOWN, buff=0.15)
        hl = DashedLine(C, O + RIGHT * sk, color=ACCENT, stroke_width=4)
        lh = MathTex("h", color=ACCENT, font_size=44).next_to(hl, LEFT, buff=0.1)
        self.play(FadeIn(la), Create(hl), Write(lh))

        copy = t.copy().set_fill(SECONDARY, 0.75)
        self.play(copy.animate.shift(UP * 0.0), run_time=0.2)
        self.play(Rotate(copy, PI, about_point=(B + C) / 2), run_time=1.8)
        outline = Polygon(A, B, B + (C - A), C, color=ACCENT, stroke_width=6)
        self.play(Create(outline))
        res = VGroup(MathTex(r"S_{\square} = a h", font_size=48),
                     MathTex(r"S_{\triangle} = \frac{1}{2}\,a h", font_size=TITLE_SIZE, color=PRIMARY)).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        res.move_to(RIGHT * 4.0 + UP * 0.8)
        self.play(Write(res[0]))
        self.play(Write(res[1]))
        self.wait(2)
