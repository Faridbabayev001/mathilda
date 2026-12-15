from manim import *

from shared.style import *


class DoublingVsLinear(Scene):
    """Bars for 2ˣ against 2x: linear wins at first, then doubling overtakes and runs away."""

    def construct(self):
        axes = Axes(x_range=[0, 7, 1], y_range=[0, 70, 10], x_length=8, y_length=6.2, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 24}).to_edge(LEFT, buff=0.7).shift(DOWN * 0.2)
        self.play(Create(axes))
        lin = MathTex("y = 2x", color=SECONDARY, font_size=48)
        exp = MathTex("y = 2^x", color=HIGHLIGHT, font_size=48)
        legend = VGroup(lin, exp).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(axes, RIGHT, buff=0.6).to_edge(UP, buff=0.9)
        self.play(Write(legend))

        w = 0.28
        table = VGroup()
        for x in range(1, 7):
            yl, ye = 2 * x, 2**x
            bl = Rectangle(width=w, height=axes.y_axis.unit_size * yl, stroke_width=0, fill_color=SECONDARY, fill_opacity=0.9)
            be = Rectangle(width=w, height=axes.y_axis.unit_size * ye, stroke_width=0, fill_color=HIGHLIGHT, fill_opacity=0.9)
            bl.move_to(axes.c2p(x, 0) + LEFT * w / 2 * 1.1, aligned_edge=DOWN)
            be.move_to(axes.c2p(x, 0) + RIGHT * w / 2 * 1.1, aligned_edge=DOWN)
            self.play(GrowFromEdge(bl, DOWN), GrowFromEdge(be, DOWN), run_time=0.6 if x < 5 else 0.9)
            row = MathTex(rf"{x}:\;\; {yl} \;\;|\;\; {ye}", font_size=34)
            row[0][len(str(x)) + 1:len(str(x)) + 1 + len(str(yl))].set_color(SECONDARY)
            row[0][-len(str(ye)):].set_color(HIGHLIGHT)
            table.add(row)
        table.arrange(DOWN, buff=0.18, aligned_edge=LEFT).next_to(legend, DOWN, buff=0.6).align_to(legend, LEFT)
        self.play(LaggedStart(*[FadeIn(r) for r in table], lag_ratio=0.15))

        c_lin = axes.plot(lambda x: 2 * x, x_range=[0, 7], color=SECONDARY, stroke_width=4)
        c_exp = axes.plot(lambda x: 2**x, x_range=[0, np.log2(70)], color=HIGHLIGHT, stroke_width=4)
        self.play(Create(c_lin), Create(c_exp), run_time=1.5)
        self.wait(2)
