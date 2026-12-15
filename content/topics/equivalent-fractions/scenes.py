from manim import *

from shared.style import *


def bar(parts, shaded, width=8, height=1.0, color=PRIMARY):
    return VGroup(*[
        Rectangle(width=width / parts, height=height, stroke_width=3, color=TEXT_COLOR,
                  fill_color=color, fill_opacity=0.75 if i < shaded else 0)
        for i in range(parts)
    ]).arrange(RIGHT, buff=0)


class RecutTheBar(Scene):
    """Cutting every part in two: 1/2 = 2/4 = 4/8."""

    def construct(self):
        b = bar(2, 1).move_to(UP * 1.9)
        self.play(FadeIn(b))
        fracs = [MathTex(rf"\frac{{{k}}}{{{n}}}", font_size=80, color=PRIMARY) for k, n in ((1, 2), (2, 4), (4, 8))]
        eqs = [MathTex("=", font_size=80, color=TEXT_COLOR) for _ in range(2)]
        row = VGroup(fracs[0], eqs[0], fracs[1], eqs[1], fracs[2]).arrange(RIGHT, buff=0.5).move_to(DOWN * 0.6)
        self.play(Write(fracs[0]))
        self.wait(0.5)

        for step, (k, n) in enumerate(((2, 4), (4, 8)), start=1):
            new = bar(n, k).move_to(b)
            self.play(Transform(b, new), run_time=1.2)
            self.play(Write(eqs[step - 1]), Write(fracs[step]))
            self.wait(0.5)

        rule = MathTex(r"\frac{1}{2}", "=", r"\frac{1 \cdot 4}{2 \cdot 4}", "=", r"\frac{4}{8}", font_size=TITLE_SIZE)
        rule[0].set_color(PRIMARY)
        rule[2].set_color(ACCENT)
        rule[4].set_color(PRIMARY)
        rule.to_edge(DOWN, buff=0.4)
        self.play(Write(rule))
        self.wait(2)
