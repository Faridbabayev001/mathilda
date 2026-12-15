from manim import *

from shared.style import *


class DistanceToZero(Scene):
    """|3| = |−3| = 3 as distances; then y = |x| folds the line y = x into a V."""

    def construct(self):
        line = NumberLine(x_range=[-5, 5, 1], length=10, include_numbers=True, font_size=28, color=TEXT_COLOR).shift(UP * 0.3)
        self.play(Create(line))
        zero = Dot(line.n2p(0), color=TEXT_COLOR)
        self.add(zero)
        for v, color in ((3, SECONDARY), (-3, HIGHLIGHT)):
            dot = Dot(line.n2p(v), radius=0.13, color=color)
            span = Line(line.n2p(0), line.n2p(v), color=color, stroke_width=8).shift(UP * (0.45 if v > 0 else -0.45))
            br = Brace(span, UP if v > 0 else DOWN, color=color)
            t = MathTex(rf"|{v}| = 3", color=color, font_size=48).next_to(br, UP if v > 0 else DOWN)
            self.play(GrowFromCenter(dot), Create(span), GrowFromCenter(br), Write(t))
        self.wait(1.2)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # The graph y = |x|
        axes = Axes(x_range=[-4, 4, 1], y_range=[-1, 4, 1], x_length=7.2, y_length=4.5, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}).shift(DOWN * 1.0 + LEFT * 1.2)
        self.play(Create(axes))
        diag = axes.plot(lambda x: x, x_range=[0, 4], color=MUTED, stroke_width=3)
        diag_neg = axes.plot(lambda x: x, x_range=[-1, 0], color=HIGHLIGHT, stroke_width=6)
        f = MathTex("y", "=", "|x|", font_size=TITLE_SIZE).to_corner(UL, buff=0.6)
        f[2].set_color(PRIMARY)
        self.play(Write(f), Create(diag), Create(diag_neg))
        right = axes.plot(lambda x: x, x_range=[0, 4], color=PRIMARY, stroke_width=6)
        left = axes.plot(lambda x: -x, x_range=[-4, 0], color=PRIMARY, stroke_width=6)
        self.play(Create(right))
        # The negative half is reflected up over the x-axis
        self.play(ReplacementTransform(diag_neg, left), FadeOut(diag), run_time=1.5)
        rule = MathTex(r"|x| = \begin{cases} x, & x \ge 0 \\ -x, & x < 0 \end{cases}", font_size=BODY_SIZE + 4).to_corner(UR, buff=0.6)
        self.play(Write(rule))
        self.wait(2)
