from manim import *

from shared.style import *

f = lambda x: x ** 2 / 4 + 0.5
A, B = 0.0, 3.0
EXACT = 3.75  # ∫₀³ (x²/4 + 1/2) dx = 27/12 + 3/2


def fmt(v: float, d: int = 3) -> str:
    """A decimal with a comma: 3{,}750."""
    return f"{v:.{d}f}".replace(".", "{,}")


class RiemannRectangles(Scene):
    """The area under the curve is approximated by rectangles; as they get thinner the sum approaches the integral."""

    def construct(self):
        axes = Axes(x_range=[0, 3.5, 1], y_range=[0, 3, 1], x_length=7.5, y_length=5.6, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 26}).to_edge(LEFT, buff=0.6).shift(DOWN * 0.3)
        graph = axes.plot(f, x_range=[0, 3.4], color=PRIMARY, stroke_width=5)
        self.play(Create(axes), Create(graph))

        def rects(n):
            return axes.get_riemann_rectangles(graph, x_range=[A, B], dx=(B - A) / n, input_sample_type="left",
                                               stroke_width=1 if n < 40 else 0, stroke_color=BG_COLOR,
                                               fill_opacity=0.8, color=[SECONDARY, ACCENT])

        def left_sum(n):
            dx = (B - A) / n
            return sum(f(A + i * dx) * dx for i in range(n))

        label = MathTex(r"\int_0^3 f(x)\,dx", font_size=BODY_SIZE + 6).move_to(RIGHT * 4.0 + UP * 2.5)
        self.play(Write(label))
        r = rects(3)
        info = VGroup(MathTex("n = 3", font_size=40), MathTex(r"S \approx " + fmt(left_sum(3)), color=SECONDARY, font_size=40))
        info.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 4.0 + UP * 0.6)
        self.play(FadeIn(r), FadeIn(info))
        for n in (6, 12, 24, 60, 150):
            new_info = VGroup(MathTex(f"n = {n}", font_size=40), MathTex(r"S \approx " + fmt(left_sum(n)), color=SECONDARY, font_size=40))
            new_info.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(info, aligned_edge=LEFT)
            self.play(Transform(r, rects(n)), Transform(info, new_info), run_time=1.2)
            self.wait(0.4)

        res = MathTex(r"\int_0^3 f(x)\,dx = " + fmt(EXACT, 2), color=ACCENT, font_size=BODY_SIZE + 4).move_to(RIGHT * 4.0 + DOWN * 1.6)
        self.play(Write(res))
        self.play(Circumscribe(res, color=ACCENT))
        self.wait(2)
