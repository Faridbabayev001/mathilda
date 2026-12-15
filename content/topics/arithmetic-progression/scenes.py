from manim import *

from shared.style import *

N = 8
U = 0.42


class GaussStaircase(Scene):
    """1 + 2 + … + 8 as a staircase; a rotated copy completes an 8 × 9 rectangle, so the sum is 8·9/2 = 36."""

    def staircase(self, color):
        g = VGroup()
        for i in range(N):
            col = VGroup(*[Square(U, stroke_width=1.5, color=BG_COLOR, fill_color=color, fill_opacity=0.9) for _ in range(i + 1)])
            col.arrange(UP, buff=0)
            g.add(col)
        g.arrange(RIGHT, buff=0, aligned_edge=DOWN)
        return g

    def construct(self):
        st = self.staircase(PRIMARY).move_to(LEFT * 3.2 + DOWN * 0.2)
        nums = VGroup(*[MathTex(str(i + 1), font_size=28, color=MUTED).next_to(c, DOWN, buff=0.15) for i, c in enumerate(st)])
        sum_tex = MathTex("1 + 2 + 3 + \\dots + 8", font_size=BODY_SIZE + 4).to_corner(UR, buff=0.7)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in st], lag_ratio=0.12), FadeIn(nums), Write(sum_tex))
        self.wait(0.5)

        copy = self.staircase(SECONDARY)
        copy.rotate(PI)
        copy.move_to(st.get_center() + UP * 3)
        self.play(FadeIn(copy))
        # Nest the rotated copy on top so the two fill an 8 × 9 rectangle
        top_left = st.get_corner(DL) + UP * (N + 1) * U
        self.play(copy.animate.move_to(top_left, aligned_edge=UL), run_time=1.5)

        bw = Brace(VGroup(st, copy), DOWN, color=TEXT_COLOR, buff=0.55)
        w = MathTex("8", font_size=40).next_to(bw, DOWN, buff=0.1)
        bh = Brace(VGroup(st, copy), LEFT, color=TEXT_COLOR)
        h = MathTex("9", font_size=40).next_to(bh, LEFT, buff=0.1)
        self.play(GrowFromCenter(bw), Write(w), GrowFromCenter(bh), Write(h))

        steps = VGroup(
            MathTex(r"2S = 8 \cdot 9", font_size=48),
            MathTex(r"S = \frac{8 \cdot 9}{2} = 36", font_size=48, color=ACCENT),
            MathTex(r"S_n = \frac{(a_1 + a_n)\,n}{2}", font_size=48, color=PRIMARY),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).next_to(sum_tex, DOWN, buff=0.8).align_to(sum_tex, LEFT)
        for s in steps:
            self.play(Write(s), run_time=0.9)
        self.wait(2)
