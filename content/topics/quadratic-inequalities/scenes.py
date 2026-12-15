from manim import *

from shared.style import *


class AboveTheAxis(Scene):
    """x² − 2x − 3 > 0: the parts of the parabola above the axis, projected down to the number line."""

    def construct(self):
        axes = Axes(x_range=[-3, 5, 1], y_range=[-5, 5, 1], x_length=8, y_length=6.2, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}).to_edge(LEFT, buff=0.5).shift(DOWN * 0.2)
        self.play(Create(axes))
        f = lambda x: x**2 - 2 * x - 3
        curve = axes.plot(f, x_range=[-1.83, 3.83], color=TEXT_COLOR, stroke_width=4)
        ineq = MathTex(r"x^2 - 2x - 3", ">", "0", font_size=TITLE_SIZE - 6).to_corner(UR, buff=0.6)
        self.play(Write(ineq), Create(curve))
        roots = VGroup(*[Dot(axes.c2p(r, 0), radius=0.12, color=ACCENT) for r in (-1, 3)])
        fact = MathTex(r"(x + 1)(x - 3)", font_size=44).next_to(ineq, DOWN, buff=0.5).align_to(ineq, LEFT)
        self.play(GrowFromCenter(roots[0]), GrowFromCenter(roots[1]), FadeIn(fact))

        above_l = axes.plot(f, x_range=[-1.83, -1], color=SECONDARY, stroke_width=7)
        above_r = axes.plot(f, x_range=[3, 3.83], color=SECONDARY, stroke_width=7)
        below = axes.plot(f, x_range=[-1, 3], color=HIGHLIGHT, stroke_width=7)
        self.play(Create(above_l), Create(above_r))
        plus = VGroup(MathTex("+", color=SECONDARY, font_size=60).move_to(axes.c2p(-2.2, 2)),
                      MathTex("+", color=SECONDARY, font_size=60).move_to(axes.c2p(4.2, 2)))
        minus = MathTex("-", color=HIGHLIGHT, font_size=60).move_to(axes.c2p(1, -2))
        self.play(FadeIn(plus))
        self.play(Create(below), FadeIn(minus))

        # Project the positive parts onto the x-axis
        bands = VGroup(
            Line(axes.c2p(-3, 0), axes.c2p(-1, 0), color=SECONDARY, stroke_width=12),
            Line(axes.c2p(3, 0), axes.c2p(5, 0), color=SECONDARY, stroke_width=12),
        )
        rings = VGroup(*[Circle(radius=0.12, color=SECONDARY, stroke_width=4, fill_color=BG_COLOR, fill_opacity=1)
                         .move_to(axes.c2p(r, 0)) for r in (-1, 3)])
        self.play(TransformFromCopy(above_l, bands[0]), TransformFromCopy(above_r, bands[1]), run_time=1.2)
        self.play(FadeOut(roots), FadeIn(rings))
        ans = VGroup(MathTex(r"x \in (-\infty;\,-1)", color=SECONDARY, font_size=44),
                     MathTex(r"\cup\; (3;\,+\infty)", color=SECONDARY, font_size=44)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        ans.next_to(fact, DOWN, buff=0.7).align_to(ineq, LEFT)
        self.play(Write(ans))
        self.wait(2)
