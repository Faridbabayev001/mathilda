from manim import *

from shared.style import *


class SlideRule(Scene):
    """Two logarithmic rulers: sliding one by log 2 and reading at 4 gives 8; adding lengths multiplies numbers."""

    def make_scale(self, unit, color):
        g = VGroup()
        line = Line(ORIGIN, RIGHT * unit * np.log10(10), color=color, stroke_width=3)
        g.add(line)
        for n in range(1, 11):
            x = unit * np.log10(n)
            tick = Line(UP * 0.18, DOWN * 0.18, color=color, stroke_width=3).move_to(RIGHT * x)
            lab = MathTex(str(n), font_size=26, color=color).next_to(tick, UP, buff=0.08)
            g.add(VGroup(tick, lab))
        return g

    def construct(self):
        unit = 9.5
        top = self.make_scale(unit, TEXT_COLOR).move_to(UP * 1.4, aligned_edge=LEFT).to_edge(LEFT, buff=0.8)
        bottom = self.make_scale(unit, PRIMARY)
        for part in bottom[1:]:
            part[1].next_to(part[0], DOWN, buff=0.08)
        bottom.move_to(UP * 0.7, aligned_edge=LEFT).align_to(top, LEFT)
        self.play(Create(top), Create(bottom))

        x0 = top[0].get_start()[0]
        span2 = Line(top[0].get_start(), top[0].get_start() + RIGHT * unit * np.log10(2), color=SECONDARY, stroke_width=8).shift(UP * 0.5)
        l2 = MathTex(r"\log 2", color=SECONDARY, font_size=34).next_to(span2, UP, buff=0.08)
        self.play(Create(span2), FadeIn(l2))
        self.play(bottom.animate.shift(RIGHT * unit * np.log10(2)), run_time=1.5)

        # Read: bottom 4 sits under top 8
        b4 = bottom[4][0].get_center()
        span4 = Line([b4[0] - unit * np.log10(4), b4[1] - 0.75, 0], [b4[0], b4[1] - 0.75, 0], color=ACCENT, stroke_width=8)
        l4 = MathTex(r"\log 4", color=ACCENT, font_size=34).next_to(span4, DOWN, buff=0.08)
        self.play(Create(span4), FadeIn(l4))
        marker = DashedLine(bottom[4][0].get_bottom(), top[8][0].get_top(), color=HIGHLIGHT, stroke_width=5)
        self.play(Create(marker))
        self.play(Indicate(top[8][1], color=HIGHLIGHT, scale_factor=1.8), Indicate(bottom[4][1], color=HIGHLIGHT, scale_factor=1.8))

        eq = MathTex(r"\log 2", "+", r"\log 4", "=", r"\log 8", font_size=TITLE_SIZE).shift(DOWN * 2.0)
        eq[0].set_color(SECONDARY)
        eq[2].set_color(ACCENT)
        eq[4].set_color(HIGHLIGHT)
        self.play(Write(eq))
        rule = MathTex(r"\log(ab) = \log a + \log b", font_size=BODY_SIZE + 4, color=TEXT_COLOR).next_to(eq, DOWN, buff=0.5)
        self.play(FadeIn(rule, shift=UP * 0.2))
        self.wait(2)
