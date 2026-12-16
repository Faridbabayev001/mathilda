from manim import *

from shared.style import *

A, B = 12, 18   # gcd 6, lcm 36


class RhythmsAndSquares(Scene):
    """LCM: beats every 12 and every 18 first meet at 36. GCD: the largest square that tiles a 12×18 rectangle is 6×6."""

    def construct(self):
        line = NumberLine(x_range=[0, 72, 6], length=12.5, include_numbers=True, font_size=24, color=MUTED).to_edge(UP, buff=1.0)
        self.play(Create(line))
        beats_a = VGroup(*[Dot(line.n2p(k) + UP * 0.35, radius=0.11, color=PRIMARY) for k in range(0, 73, A)])
        beats_b = VGroup(*[Dot(line.n2p(k) + UP * 0.7, radius=0.11, color=SECONDARY) for k in range(0, 73, B)])
        la = MathTex("12", color=PRIMARY, font_size=34).next_to(beats_a, LEFT, buff=0.3)
        lb = MathTex("18", color=SECONDARY, font_size=34).next_to(beats_b, LEFT, buff=0.3)
        la.next_to(line.n2p(0) + UP * 0.35, LEFT, buff=0.3)
        lb.next_to(line.n2p(0) + UP * 0.7, LEFT, buff=0.3)
        self.play(FadeIn(la), FadeIn(lb))
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in beats_a], lag_ratio=0.25),
                  LaggedStart(*[FadeIn(d, scale=0.3) for d in beats_b], lag_ratio=0.35), run_time=2.4)
        meets = VGroup(*[SurroundingRectangle(VGroup(beats_a[k // A], beats_b[k // B]), color=ACCENT, buff=0.08) for k in (36, 72)])
        lcm = MathTex(r"[12, 18] = 36", color=ACCENT, font_size=BODY_SIZE + 2).next_to(line, DOWN, buff=0.5).align_to(line, RIGHT)
        self.play(Create(meets))
        self.play(Write(lcm))
        self.wait(0.5)

        # Tiling a 12 × 18 rectangle with equal squares
        u = 0.19
        origin = np.array([-6.2, -3.4, 0])
        rect = Rectangle(width=B * u, height=A * u, color=TEXT_COLOR, stroke_width=3).move_to(origin + np.array([B * u / 2, A * u / 2, 0]))
        self.play(Create(rect))
        tiles = None
        for side, color in ((2, MUTED), (3, PRIMARY), (6, ACCENT)):
            g = VGroup(*[Square(side * u, stroke_color=BG_COLOR, stroke_width=2, fill_color=color, fill_opacity=0.75)
                         .move_to(origin + np.array([(i + 0.5) * side * u, (j + 0.5) * side * u, 0]))
                         for i in range(B // side) for j in range(A // side)])
            lab = MathTex(rf"{side}\times{side}", color=color, font_size=34).next_to(rect, RIGHT, buff=0.4)
            if tiles is None:
                self.play(FadeIn(g, lag_ratio=0.02), FadeIn(lab), run_time=1)
            else:
                self.play(ReplacementTransform(tiles, g), ReplacementTransform(tiles_lab, lab), run_time=1)
            tiles, tiles_lab = g, lab
            self.wait(0.4)
        gcd = MathTex(r"(12, 18) = 6", color=ACCENT, font_size=BODY_SIZE + 2).next_to(tiles_lab, DOWN, buff=0.4).align_to(tiles_lab, LEFT)
        self.play(Write(gcd))

        prod = MathTex(r"6 \cdot 36 = 12 \cdot 18 = 216", font_size=BODY_SIZE + 2).to_edge(RIGHT, buff=0.6).shift(DOWN * 2.2)
        self.play(Write(prod))
        self.wait(2)
