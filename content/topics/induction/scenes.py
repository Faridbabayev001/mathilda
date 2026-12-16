from manim import *

from shared.style import *

N = 12
W, H = 0.22, 1.5
GAP = 0.78


class FallingDominoes(Scene):
    """The first domino falls, and each falling domino knocks over the next: so all of them fall."""

    def construct(self):
        floor_y = -0.6
        x0 = -5.6
        floor = Line([x0 - 0.8, floor_y, 0], [x0 + GAP * N + 0.4, floor_y, 0], color=MUTED, stroke_width=3)
        dominoes = VGroup(*[Rectangle(width=W, height=H, stroke_color=BG_COLOR, stroke_width=2,
                                      fill_color=PRIMARY if k else ACCENT, fill_opacity=0.95)
                            .move_to([x0 + k * GAP, floor_y + H / 2, 0]) for k in range(N)])
        nums = VGroup(*[MathTex(str(k + 1), font_size=28, color=MUTED).move_to([x0 + k * GAP, floor_y - 0.3, 0]) for k in range(N)])
        dots = MathTex(r"\ldots", font_size=48, color=MUTED).next_to(dominoes, RIGHT, buff=0.3)
        self.play(Create(floor), LaggedStart(*[FadeIn(d, shift=UP * 0.3) for d in dominoes], lag_ratio=0.05), FadeIn(nums), FadeIn(dots))

        base = MathTex(r"P(1)", color=ACCENT, font_size=44).move_to([-4.0, 2.8, 0])
        step = MathTex(r"P(k) \Rightarrow P(k+1)", color=PRIMARY, font_size=44).move_to([1.6, 2.8, 0])
        self.play(Write(base))
        self.play(Write(step))

        # The tilt at which a domino touches the next one
        tilt = -np.arcsin((GAP - W) / H)
        push = Arrow([x0 - 1.3, floor_y + H * 0.85, 0], [x0 - 0.2, floor_y + H * 0.85, 0], buff=0, color=ACCENT, stroke_width=5)
        self.play(GrowArrow(push), run_time=0.5)
        self.play(FadeOut(push), run_time=0.2)
        for k in range(N):
            pivot = dominoes[k].get_corner(DR)
            a = tilt if k < N - 1 else -PI / 2 + 0.02
            self.play(Rotate(dominoes[k], a, about_point=pivot), run_time=0.28, rate_func=rate_functions.rush_into)

        allp = MathTex(r"P(n)\ \ \forall n", color=SECONDARY, font_size=48).move_to([-1.0, 1.6, 0])
        self.play(Write(allp))
        ex = MathTex(r"1 + 2 + \ldots + n = \frac{n(n+1)}{2}", font_size=42).to_edge(DOWN, buff=0.6)
        self.play(Write(ex))
        self.wait(2)
