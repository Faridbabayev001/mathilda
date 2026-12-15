from manim import *

from shared.style import *


class ParallelsCutRatios(Scene):
    """Equal steps on one side of an angle, parallel lines across: the other side is cut into equal steps too."""

    def construct(self):
        O = np.array([-6.0, -2.6, 0])
        u = np.array([1, 0, 0]) * 1.6               # equal step on the lower side
        v = np.array([np.cos(0.75), np.sin(0.75), 0])  # direction of the upper side
        lower = Line(O, O + 4.6 * u, color=TEXT_COLOR, stroke_width=5)
        upper = Line(O, O + 7.6 * v, color=TEXT_COLOR, stroke_width=5)
        self.play(Create(lower), Create(upper))

        d = (v * 1.9 - u)  # direction of the parallels (fixed)
        pts_low = [O + k * u for k in (1, 2, 3, 4)]
        pts_up = [O + k * 1.9 * v for k in (1, 2, 3, 4)]
        segs_low = VGroup(*[Line(O + k * u, O + (k + 1) * u, color=c, stroke_width=9)
                            for k, c in zip(range(4), (PRIMARY, SECONDARY, ACCENT, HIGHLIGHT))])
        self.play(LaggedStart(*[Create(s) for s in segs_low], lag_ratio=0.3))
        par = VGroup(*[Line(pl - 0.2 * d, pu + 0.2 * d, color=MUTED, stroke_width=3) for pl, pu in zip(pts_low, pts_up)])
        self.play(LaggedStart(*[Create(p) for p in par], lag_ratio=0.25), run_time=1.6)
        segs_up = VGroup(*[Line(O + k * 1.9 * v, O + (k + 1) * 1.9 * v, color=c, stroke_width=9)
                           for k, c in zip(range(4), (PRIMARY, SECONDARY, ACCENT, HIGHLIGHT))])
        self.play(LaggedStart(*[TransformFromCopy(a, b) for a, b in zip(segs_low, segs_up)], lag_ratio=0.25), run_time=2)

        cols = (PRIMARY, SECONDARY, ACCENT, HIGHLIGHT)
        la = VGroup(*[MathTex(f"a_{k + 1}", font_size=32, color=c).next_to(s, DOWN, buff=0.15) for k, (s, c) in enumerate(zip(segs_low, cols))])
        lb = VGroup(*[MathTex(f"b_{k + 1}", font_size=32, color=c).next_to(s.get_center(), UL, buff=0.15) for k, (s, c) in enumerate(zip(segs_up, cols))])
        self.play(FadeIn(la), FadeIn(lb))
        rule = MathTex(r"a_1 = a_2 = a_3 = a_4", font_size=44).move_to(RIGHT * 3.8 + UP * 2.2)
        eq = VGroup(MathTex(r"\Downarrow", font_size=44), MathTex(r"b_1 = b_2 = b_3 = b_4", font_size=44, color=ACCENT),
                    MathTex(r"\frac{a_1}{a_1 + a_2} = \frac{b_1}{b_1 + b_2}", font_size=44)).arrange(DOWN, buff=0.4)
        eq.next_to(rule, DOWN, buff=0.4)
        self.play(Write(rule))
        self.play(Write(eq))
        self.wait(2)
