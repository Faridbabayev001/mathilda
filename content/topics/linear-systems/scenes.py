from manim import *

from shared.style import *


class TwoLinesMeet(Scene):
    """Two linear equations are two lines; the solution is where they cross."""

    def construct(self):
        axes = Axes(x_range=[-1, 6, 1], y_range=[-1, 6, 1], x_length=6.3, y_length=6.3, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 22}).to_edge(LEFT, buff=0.7)
        self.play(Create(axes))

        sys1 = MathTex(r"\begin{cases} x + y = 5 \\ y = x + 1 \end{cases}", font_size=BODY_SIZE + 6)
        sys1.to_corner(UR, buff=0.8)
        l1 = axes.plot(lambda x: 5 - x, x_range=[-1, 6], color=PRIMARY, stroke_width=5)
        l2 = axes.plot(lambda x: x + 1, x_range=[-1, 5], color=SECONDARY, stroke_width=5)
        self.play(Write(sys1))
        self.play(Create(l1))
        self.play(Create(l2))

        p = Dot(axes.c2p(2, 3), radius=0.13, color=ACCENT)
        guides = VGroup(DashedLine(axes.c2p(2, 0), axes.c2p(2, 3), color=ACCENT),
                        DashedLine(axes.c2p(0, 3), axes.c2p(2, 3), color=ACCENT))
        self.play(GrowFromCenter(p), Create(guides))
        sol = MathTex(r"x = 2,\; y = 3", color=ACCENT, font_size=BODY_SIZE + 6).next_to(sys1, DOWN, buff=0.6)
        self.play(Write(sol))
        self.wait(1)

        # Parallel lines: no solution
        l3 = axes.plot(lambda x: x - 2, x_range=[1, 6], color=HIGHLIGHT, stroke_width=5)
        sys2 = MathTex(r"\begin{cases} y = x + 1 \\ y = x - 2 \end{cases}", font_size=BODY_SIZE + 6).move_to(sys1)
        none = MathTex(r"\varnothing", color=HIGHLIGHT, font_size=TITLE_SIZE).move_to(sol)
        self.play(FadeOut(VGroup(l1, p, guides)), FadeOut(sys1, shift=UP * 0.3), FadeIn(sys2, shift=UP * 0.3), FadeOut(sol), FadeIn(none))
        self.play(Create(l3))
        arrows = VGroup(*[Arrow(axes.c2p(x, x + 1), axes.c2p(x, x - 2), buff=0.1, color=MUTED, stroke_width=3,
                                max_tip_length_to_length_ratio=0.15) for x in (2.5, 4)])
        self.play(FadeIn(arrows))
        self.wait(2)
