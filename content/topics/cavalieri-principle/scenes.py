from manim import *

from shared.style import *

N = 14
W, T = 2.4, 0.26  # coin width and thickness


class ShearedStack(Scene):
    """Two stacks of the same coins: one straight, one pushed sideways. Every layer has the same area,
    so the volumes are equal."""

    def stack(self, x, color):
        return VGroup(*[RoundedRectangle(width=W, height=T, corner_radius=0.08, stroke_color=BG_COLOR, stroke_width=1.5,
                                         fill_color=color, fill_opacity=0.9).move_to([x, -3.0 + T / 2 + i * T, 0]) for i in range(N)])

    def construct(self):
        ground = Line(LEFT * 6.8 + DOWN * 3.0, RIGHT * 6.8 + DOWN * 3.0, color=MUTED)
        self.add(ground)
        a = self.stack(-4.0, PRIMARY)
        b = self.stack(0.2, SECONDARY)
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in a], lag_ratio=0.06),
                  LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in b], lag_ratio=0.06), run_time=2)
        # Shear the second stack: each coin moves sideways in proportion to its height
        self.play(*[c.animate.shift(RIGHT * 0.16 * i) for i, c in enumerate(b)], run_time=1.8)
        self.wait(0.4)
        # A cutting plane at the same height meets both stacks in a coin of the same size
        h = ValueTracker(0.5)
        plane = always_redraw(lambda: DashedLine([-6.6, -3.0 + h.get_value(), 0], [6.6, -3.0 + h.get_value(), 0], color=ACCENT))

        def slices():
            i = int(np.clip(h.get_value() // T, 0, N - 1))
            return VGroup(a[i].copy().set_fill(ACCENT, 1), b[i].copy().set_fill(ACCENT, 1))

        sl = always_redraw(slices)
        self.add(plane, sl)
        self.play(h.animate.set_value(N * T - 0.1), run_time=3, rate_func=there_and_back_with_pause)
        res = VGroup(MathTex(r"S_1(h) = S_2(h)", font_size=46, color=ACCENT),
                     MathTex(r"\Downarrow", font_size=44),
                     MathTex(r"V_1 = V_2", font_size=TITLE_SIZE - 6)).arrange(DOWN, buff=0.3)
        res.move_to(RIGHT * 5.0 + UP * 1.6)
        self.play(Write(res))
        self.wait(2)
