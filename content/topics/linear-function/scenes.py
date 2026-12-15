from manim import *

from shared.style import *


class SlopeAndIntercept(Scene):
    """y = kx + b: k turns the line, b slides it up and down."""

    def construct(self):
        axes = Axes(x_range=[-4, 4, 1], y_range=[-4, 4, 1], x_length=7, y_length=7, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}).to_edge(LEFT, buff=0.6)
        self.play(Create(axes))
        k, b = ValueTracker(1), ValueTracker(1)

        line = always_redraw(lambda: axes.plot(lambda x: k.get_value() * x + b.get_value(),
                                               x_range=self.visible(k.get_value(), b.get_value()),
                                               color=PRIMARY, stroke_width=5))
        b_dot = always_redraw(lambda: Dot(axes.c2p(0, b.get_value()), radius=0.11, color=ACCENT))
        # Slope triangle from the intercept: 1 to the right, k up
        tri = always_redraw(lambda: VGroup(
            Line(axes.c2p(0, b.get_value()), axes.c2p(1, b.get_value()), color=SECONDARY, stroke_width=5),
            Line(axes.c2p(1, b.get_value()), axes.c2p(1, b.get_value() + k.get_value()), color=HIGHLIGHT, stroke_width=5),
        ))
        self.play(Create(line), FadeIn(b_dot))
        self.play(FadeIn(tri))

        def formula(kt, bt, sign="+"):
            f = MathTex("y", "=", kt, "x", sign, bt, font_size=TITLE_SIZE)
            f[2].set_color(HIGHLIGHT)
            f[5].set_color(ACCENT)
            return f.to_corner(UR, buff=0.8)

        f = formula("1", "1")
        legend = VGroup(
            VGroup(Line(ORIGIN, RIGHT * 0.6, color=SECONDARY, stroke_width=5), MathTex("1", color=SECONDARY)).arrange(RIGHT),
            VGroup(Line(ORIGIN, UP * 0.6, color=HIGHLIGHT, stroke_width=5), MathTex("k", color=HIGHLIGHT)).arrange(RIGHT),
            VGroup(Dot(color=ACCENT), MathTex("b", color=ACCENT)).arrange(RIGHT),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(f, DOWN, buff=0.8).align_to(f, LEFT)
        self.play(Write(f), FadeIn(legend))
        self.wait(0.5)

        for kv, bv, kt, sign, bt in ((2, 1, "2", "+", "1"), (-0.5, 1, r"-\tfrac{1}{2}", "+", "1"),
                                     (-0.5, -2, r"-\tfrac{1}{2}", "-", "2"), (3, -2, "3", "-", "2")):
            nf = formula(kt, bt, sign)
            self.play(k.animate.set_value(kv), b.animate.set_value(bv), TransformMatchingTex(f, nf), run_time=1.6)
            f = nf
            self.wait(0.6)
        self.wait(1.5)

    @staticmethod
    def visible(k, b):
        """x-range where the line stays inside y ∈ [-4, 4]."""
        if abs(k) < 1e-6:
            return [-4, 4]
        x1, x2 = sorted(((-4 - b) / k, (4 - b) / k))
        return [max(-4, x1), min(4, x2)]
