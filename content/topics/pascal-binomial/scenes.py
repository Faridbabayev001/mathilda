from math import comb

from manim import *

from shared.style import *

ROWS = 7
DX, DY = 0.62, 0.62


class PathsAndCoefficients(Scene):
    """Each number is the sum of the two above it; row 4 gives the coefficients of (a + b)⁴."""

    def construct(self):
        top = np.array([-3.0, 3.2, 0])
        pos = lambda n, k: top + np.array([(k - n / 2) * DX * 1.35, -n * DY * 1.05, 0])
        cells = {}
        for n in range(ROWS):
            row_anims = []
            for k in range(n + 1):
                t = MathTex(str(comb(n, k)), font_size=34).move_to(pos(n, k))
                cells[(n, k)] = t
                if 0 < k < n:
                    a, b = cells[(n - 1, k - 1)], cells[(n - 1, k)]
                    row_anims.append(AnimationGroup(Indicate(a, color=SECONDARY, scale_factor=1.15),
                                                    Indicate(b, color=SECONDARY, scale_factor=1.15),
                                                    TransformFromCopy(VGroup(a, b), t)))
                else:
                    row_anims.append(FadeIn(t))
            self.play(*row_anims, run_time=0.8 if n < 4 else 0.6)

        # Row 4 = coefficients of (a + b)^4
        row4 = VGroup(*[cells[(4, k)] for k in range(5)])
        box = SurroundingRectangle(row4, color=ACCENT, buff=0.12)
        self.play(Create(box), row4.animate.set_color(ACCENT))
        expand = MathTex("(a+b)^4", "=", "1", "a^4", "+", "4", "a^3b", "+", "6", "a^2b^2", "+", "4", "ab^3", "+", "1", "b^4",
                         font_size=40).to_edge(DOWN, buff=0.5)
        for i in (2, 5, 8, 11, 14):
            expand[i].set_color(ACCENT)
        self.play(Write(expand[:2]))
        self.play(*[TransformFromCopy(cells[(4, k)], expand[i]) for k, i in enumerate((2, 5, 8, 11, 14))],
                  FadeIn(VGroup(*[expand[i] for i in (3, 4, 6, 7, 9, 10, 12, 13, 15)])), run_time=1.6)

        # Paths: C(4, 2) = 6 ways down to the middle of row 4
        paths = [[0, 0, 1, 1], [0, 1, 0, 1], [0, 1, 1, 0], [1, 0, 0, 1], [1, 0, 1, 0], [1, 1, 0, 0]]
        side = VGroup(MathTex(r"C_n^k", font_size=44), MathTex(r"C_4^2 = 6", color=SECONDARY, font_size=44),
                      MathTex(r"2^4 = 1 + 4 + 6 + 4 + 1", font_size=36)).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        side.to_edge(RIGHT, buff=0.5).shift(UP * 1.3)
        self.play(Write(side[0]))
        for p in paths[:3]:
            k, pts = 0, [pos(0, 0)]
            for step in p:
                k += step
                pts.append(pos(len(pts), k))
            line = VMobject(color=SECONDARY, stroke_width=5).set_points_as_corners(pts)
            self.play(Create(line), run_time=0.5)
            self.play(FadeOut(line), run_time=0.2)
        self.play(Write(side[1]))
        self.play(Write(side[2]))
        self.wait(2)
