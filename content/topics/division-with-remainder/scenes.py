from manim import *

from shared.style import *


class DealingIntoGroups(Scene):
    """14 dots dealt into 4 groups: 3 each, 2 left over."""

    def construct(self):
        dots = VGroup(*[Dot(radius=0.15, color=PRIMARY) for _ in range(14)]).arrange(RIGHT, buff=0.32).to_edge(UP, buff=0.9)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.05))
        total = MathTex("14", color=PRIMARY, font_size=BODY_SIZE).next_to(dots, LEFT, buff=0.5)
        self.play(Write(total))

        plates = VGroup(*[RoundedRectangle(corner_radius=0.2, width=1.4, height=2.2, color=MUTED) for _ in range(4)])
        plates.arrange(RIGHT, buff=0.5).move_to(LEFT * 1.5 + DOWN * 0.4)
        self.play(LaggedStart(*[Create(p) for p in plates], lag_ratio=0.15))
        four = MathTex("4", color=SECONDARY, font_size=BODY_SIZE).next_to(plates, LEFT, buff=0.5)
        self.play(Write(four), plates.animate.set_color(SECONDARY))

        # Deal one dot to each group in turn
        for i in range(12):
            g, level = i % 4, i // 4
            target = plates[g].get_bottom() + UP * (0.45 + 0.6 * level)
            self.play(dots[i].animate.move_to(target), run_time=0.28)
        self.wait(0.3)

        # Two dots are left: not enough for another round
        rest = dots[12:]
        self.play(rest.animate.set_color(HIGHLIGHT).arrange(DOWN, buff=0.4).next_to(plates, RIGHT, buff=1.0), run_time=0.8)
        self.play(Indicate(rest, color=HIGHLIGHT))

        counts = VGroup(*[MathTex("3", color=ACCENT, font_size=BODY_SIZE).next_to(p, DOWN) for p in plates])
        self.play(FadeIn(counts, shift=UP * 0.2))

        formula = colored_tex("14", "=", "4", r"\cdot", "3", "+", "2",
                              colors={0: PRIMARY, 2: SECONDARY, 4: ACCENT, 6: HIGHLIGHT}, size=TITLE_SIZE)
        formula.to_edge(DOWN, buff=0.5).shift(RIGHT * 0.5)
        ineq = colored_tex("2", "<", "4", colors={0: HIGHLIGHT, 2: SECONDARY}).next_to(rest, RIGHT, buff=0.6)
        self.play(FadeOut(total), FadeOut(four), Write(formula))
        self.play(Write(ineq))
        self.wait(2)
