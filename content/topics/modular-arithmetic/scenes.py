from manim import *

from shared.style import *

M = 12
R = 2.6
C = LEFT * 3.0 + DOWN * 0.2


def pos(k: float, r: float = R) -> np.ndarray:
    a = PI / 2 - TAU * k / M
    return C + r * np.array([np.cos(a), np.sin(a), 0])


class ClockWrap(Scene):
    """Counting on a 12-hour clock: 17 steps land on 5 and 9 + 5 lands on 2, because only the remainder mod 12 counts."""

    def construct(self):
        ring = Circle(radius=R, color=MUTED, stroke_width=4).move_to(C)
        ticks = VGroup(*[Dot(pos(k), radius=0.06, color=MUTED) for k in range(M)])
        nums = VGroup(*[MathTex(str(k), font_size=36).move_to(pos(k, R + 0.45)) for k in range(M)])
        self.play(Create(ring), FadeIn(ticks), FadeIn(nums))

        t = ValueTracker(0.0)
        hand = always_redraw(lambda: Arrow(C, pos(t.get_value(), R - 0.25), buff=0, color=ACCENT, stroke_width=6,
                                           max_tip_length_to_length_ratio=0.12))
        count = always_redraw(lambda: MathTex(str(int(round(t.get_value()))), color=ACCENT, font_size=TITLE_SIZE).move_to(RIGHT * 3.6 + UP * 2.4))
        self.play(GrowArrow(hand), FadeIn(count))

        # 17 steps around the clock
        self.play(t.animate.set_value(17), run_time=4, rate_func=linear)
        res1 = VGroup(MathTex(r"17 = 1\cdot 12 + 5", font_size=36),
                      MathTex(r"17 \equiv 5 \pmod{12}", color=ACCENT, font_size=40))
        res1.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 0.7)
        self.play(Indicate(nums[5], color=ACCENT), Write(res1[0]), Write(res1[1]))
        self.wait(0.6)

        # 9 + 5 on the clock
        self.play(t.animate.set_value(9), run_time=1.2)
        self.remove(count)
        self.play(t.animate.set_value(14), run_time=1.6, rate_func=linear)
        res2 = MathTex(r"9 + 5 = 14 \equiv 2", color=SECONDARY, font_size=40).next_to(res1, DOWN, buff=0.6).align_to(res1, LEFT)
        self.play(Indicate(nums[2], color=SECONDARY), Write(res2))
        res3 = MathTex(r"5 \cdot 7 = 35 \equiv 11", color=PRIMARY, font_size=40).next_to(res2, DOWN, buff=0.4).align_to(res2, LEFT)
        self.play(t.animate.set_value(35), run_time=2.4, rate_func=linear)
        self.play(Indicate(nums[11], color=PRIMARY), Write(res3))
        self.wait(2)
