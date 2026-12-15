from manim import *

from shared.style import *


class HalfwayPower(Scene):
    """On the staircase 8⁰, 8^{1/3}, 8^{2/3}, 8¹ each step multiplies by the same factor 2: so 8^{1/3} = ∛8."""

    def construct(self):
        axes = Axes(x_range=[0, 1.2, 1 / 3], y_range=[0, 9, 1], x_length=6.5, y_length=6.5, tips=False,
                    axis_config={"color": MUTED}).to_edge(LEFT, buff=1.0).shift(DOWN * 0.2)
        xl = VGroup(*[MathTex(t, font_size=32, color=MUTED).next_to(axes.c2p(v, 0), DOWN, buff=0.2)
                      for t, v in (("0", 0), (r"\tfrac13", 1 / 3), (r"\tfrac23", 2 / 3), ("1", 1))])
        yl = VGroup(*[MathTex(str(v), font_size=28, color=MUTED).next_to(axes.c2p(0, v), LEFT, buff=0.15) for v in (1, 2, 4, 8)])
        self.play(Create(axes), FadeIn(xl), FadeIn(yl))
        curve = axes.plot(lambda x: 8**x, x_range=[0, 1.05], color=PRIMARY, stroke_width=4)
        self.play(Create(curve))

        vals = [(0, 1, "8^0 = 1"), (1 / 3, 2, r"8^{1/3} = 2"), (2 / 3, 4, r"8^{2/3} = 4"), (1, 8, "8^1 = 8")]
        bars = VGroup()
        labels = VGroup()
        colors = [MUTED, SECONDARY, ACCENT, HIGHLIGHT]
        for (x, y, tex), c in zip(vals, colors):
            bar = Line(axes.c2p(x, 0), axes.c2p(x, y), color=c, stroke_width=10)
            dot = Dot(axes.c2p(x, y), radius=0.1, color=c)
            lbl = MathTex(tex, color=c, font_size=44)
            if labels:
                lbl.next_to(labels[-1], DOWN, buff=0.35, aligned_edge=LEFT)
            else:
                lbl.next_to(axes, RIGHT, buff=0.8).to_edge(UP, buff=0.9)
            self.play(Create(bar), GrowFromCenter(dot), Write(lbl), run_time=0.8)
            bars.add(VGroup(bar, dot))
            labels.add(lbl)

        # Each third of the step multiplies by 2
        arcs = VGroup()
        for (x1, y1, _), (x2, y2, _) in zip(vals[:-1], vals[1:]):
            a = CurvedArrow(axes.c2p(x1, y1) + UP * 0.25, axes.c2p(x2, y2) + UP * 0.25 + LEFT * 0.1, angle=-PI / 3, color=TEXT_COLOR)
            t = MathTex(r"\times 2", font_size=32).next_to(a, UL, buff=0.02)
            arcs.add(VGroup(a, t))
        self.play(LaggedStart(*[Create(a[0]) for a in arcs], lag_ratio=0.4), LaggedStart(*[FadeIn(a[1]) for a in arcs], lag_ratio=0.4))

        rule = MathTex(r"a^{\frac{m}{n}} = \sqrt[n]{a^{m}}", color=PRIMARY, font_size=TITLE_SIZE).next_to(labels, DOWN, buff=0.7).align_to(labels, LEFT)
        self.play(Write(rule))
        self.wait(2)
