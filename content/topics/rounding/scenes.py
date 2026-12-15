from manim import *

from shared.style import *


class SnapToNearest(Scene):
    """Between 30 and 40, numbers below 35 round down and from 35 up they round up."""

    def construct(self):
        line = NumberLine(x_range=[30, 40, 1], length=11, color=TEXT_COLOR, include_numbers=True, font_size=30)
        line.shift(DOWN * 0.6)
        self.play(Create(line))

        low = Rectangle(width=line.n2p(35)[0] - line.n2p(30)[0], height=0.35, stroke_width=0,
                        fill_color=SECONDARY, fill_opacity=0.3).move_to((line.n2p(30) + line.n2p(35)) / 2 + UP * 0.22)
        high = Rectangle(width=line.n2p(40)[0] - line.n2p(35)[0], height=0.35, stroke_width=0,
                         fill_color=ACCENT, fill_opacity=0.3).move_to((line.n2p(35) + line.n2p(40)) / 2 + UP * 0.22)
        mid = DashedLine(line.n2p(35) + UP * 1.0, line.n2p(35) + DOWN * 0.3, color=HIGHLIGHT)
        self.play(FadeIn(low), FadeIn(high), Create(mid))
        for end, color in ((30, SECONDARY), (40, ACCENT)):
            self.play(line.numbers[end - 30].animate.set_color(color).scale(1.3), run_time=0.4)

        results = VGroup()
        for value, target, color in ((37, 40, ACCENT), (32, 30, SECONDARY), (35, 40, ACCENT)):
            dot = Dot(line.n2p(value) + UP * 0.9, radius=0.13, color=color)
            num = MathTex(str(value), color=color, font_size=36).next_to(dot, UP, buff=0.15)
            self.play(FadeIn(dot, shift=DOWN * 0.3), FadeIn(num))
            path = ArcBetweenPoints(dot.get_center(), line.n2p(target) + UP * 0.9,
                                    angle=-PI / 3 if target > value else PI / 3)
            self.play(MoveAlongPath(dot, path), num.animate.next_to(line.n2p(target) + UP * 0.9, UP, buff=0.15).set_opacity(0.4),
                      run_time=1.0)
            r = MathTex(str(value), r"\approx", str(target), font_size=TITLE_SIZE, color=TEXT_COLOR)
            r[0].set_color(color)
            r[2].set_color(color)
            results.add(r)
            self.play(FadeOut(dot), FadeOut(num), FadeIn(r))
            self.play(results.animate.arrange(RIGHT, buff=1.0).to_edge(UP, buff=0.6), run_time=0.5)
        self.play(Indicate(results[2], color=HIGHLIGHT))
        self.wait(2)
