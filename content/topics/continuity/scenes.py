from manim import *

from shared.style import *


def panel(x_shift: float) -> Axes:
    return Axes(x_range=[0, 4, 1], y_range=[0, 3, 1], x_length=3.8, y_length=3.2, tips=False,
                axis_config={"color": MUTED}).move_to(RIGHT * x_shift + DOWN * 0.3)


def open_dot(p, color):
    return Circle(radius=0.09, color=color, stroke_width=4).set_fill(BG_COLOR, 1).move_to(p)


class PenAndJumps(Scene):
    """A continuous graph is drawn without lifting the pen; a jump or a hole forces the pen to lift."""

    def construct(self):
        a1, a2, a3 = panel(-4.6), panel(0), panel(4.6)
        self.play(Create(a1), Create(a2), Create(a3))

        # 1. Continuous: one stroke
        g1 = a1.plot(lambda x: 1.5 + 0.9 * np.sin(1.4 * x), x_range=[0, 4], color=SECONDARY, stroke_width=5)
        pen = Dot(color=ACCENT, radius=0.1).move_to(g1.get_start())
        self.add(pen)
        self.play(Create(g1), MoveAlongPath(pen, g1), run_time=2, rate_func=linear)
        ok = MathTex(r"\checkmark", color=SECONDARY, font_size=70).next_to(a1, DOWN, buff=0.35)
        self.play(FadeIn(ok))

        # 2. Jump at x = 2: the pen must lift
        left = a2.plot(lambda x: 0.8 + 0.25 * x, x_range=[0, 2], color=HIGHLIGHT, stroke_width=5)
        right = a2.plot(lambda x: 2.2 + 0.2 * (x - 2), x_range=[2, 4], color=HIGHLIGHT, stroke_width=5)
        pen.move_to(left.get_start())
        self.play(Create(left), MoveAlongPath(pen, left), run_time=1.2, rate_func=linear)
        closed = Dot(a2.c2p(2, 1.3), color=HIGHLIGHT, radius=0.09)
        opened = open_dot(a2.c2p(2, 2.2), HIGHLIGHT)
        self.play(FadeIn(closed), pen.animate.shift(UP * 0.6), run_time=0.5)
        self.play(pen.animate.move_to(a2.c2p(2, 2.2)), run_time=0.5)
        self.play(FadeIn(opened), Create(right), MoveAlongPath(pen, right), run_time=1.2, rate_func=linear)
        jump = DoubleArrow(a2.c2p(2.35, 1.3), a2.c2p(2.35, 2.2), buff=0, color=ACCENT, stroke_width=3, tip_length=0.15)
        bad1 = MathTex(r"\times", color=HIGHLIGHT, font_size=70).next_to(a2, DOWN, buff=0.35)
        self.play(GrowFromCenter(jump), FadeIn(bad1))

        # 3. Hole at x = 2: the value is missing (or misplaced)
        h = lambda x: 0.5 + 0.12 * x ** 2 + 0.3 * x
        g3 = a3.plot(h, x_range=[0, 4], color=PRIMARY, stroke_width=5)
        pen.move_to(g3.get_start())
        self.play(Create(g3), MoveAlongPath(pen, g3), run_time=2, rate_func=linear)
        hole = open_dot(a3.c2p(2, h(2)), PRIMARY)
        moved = Dot(a3.c2p(2, 0.6), color=PRIMARY, radius=0.09)
        self.play(FadeIn(hole), FadeIn(moved), FadeOut(pen))
        bad2 = MathTex(r"\times", color=HIGHLIGHT, font_size=70).next_to(a3, DOWN, buff=0.35)
        self.play(FadeIn(bad2))

        rule = MathTex(r"\lim_{x \to a} f(x) = f(a)", font_size=BODY_SIZE + 6).to_edge(UP, buff=0.5)
        self.play(Write(rule))
        self.play(Indicate(ok, color=SECONDARY))
        self.wait(2)
