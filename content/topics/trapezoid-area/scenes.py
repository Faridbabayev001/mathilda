from manim import *

from shared.style import *


class TwoCopies(Scene):
    """A trapezoid and its half-turned copy form a parallelogram with base a + b: the trapezoid is half of it."""

    def construct(self):
        a, b, h, sk = 3.6, 1.8, 2.4, 0.8
        O = np.array([-6.2, -1.6, 0])
        P = [O, O + RIGHT * a, O + RIGHT * (sk + b) + UP * h, O + RIGHT * sk + UP * h]
        trap = Polygon(*P, color=TEXT_COLOR, stroke_width=5, fill_color=PRIMARY, fill_opacity=0.75)
        self.play(Create(trap), trap.animate.set_fill(PRIMARY, 0.75))
        la = MathTex("a", font_size=44, color=PRIMARY).next_to(Line(P[0], P[1]), DOWN, buff=0.15)
        lb = MathTex("b", font_size=44, color=PRIMARY).next_to(Line(P[3], P[2]), UP, buff=0.15)
        hl = DashedLine(P[3], O + RIGHT * sk, color=ACCENT, stroke_width=4)
        lh = MathTex("h", color=ACCENT, font_size=44).next_to(hl, LEFT, buff=0.1)
        self.play(FadeIn(la), FadeIn(lb), Create(hl), Write(lh))

        copy = trap.copy().set_fill(SECONDARY, 0.75)
        self.play(Rotate(copy, PI, about_point=(P[1] + P[2]) / 2), run_time=2)
        lb2 = MathTex("b", font_size=44, color=SECONDARY).next_to(Line(P[1], P[1] + RIGHT * b), DOWN, buff=0.15)
        la2 = MathTex("a", font_size=44, color=SECONDARY).next_to(Line(P[2], P[2] + RIGHT * a), UP, buff=0.15)
        self.play(FadeIn(lb2), FadeIn(la2))
        res = VGroup(MathTex(r"2S = (a + b)\,h", font_size=48),
                     MathTex(r"S = \frac{a + b}{2}\,h", font_size=TITLE_SIZE, color=PRIMARY)).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        res.move_to(RIGHT * 4.6 + UP * 1.4)
        self.play(Write(res[0]))
        self.play(Write(res[1]))
        self.wait(2)
