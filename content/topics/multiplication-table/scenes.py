from manim import *

from shared.style import *

N = 9
CELL = 0.62


class TableSymmetry(Scene):
    """The 9×9 table: squares on the diagonal, and each half mirrors the other."""

    def construct(self):
        origin = LEFT * 5.6 + UP * 2.8  # top-left corner of the header cell

        def pos(r, c):  # r, c in 0..N (0 = header)
            return origin + RIGHT * (c + 0.5) * CELL + DOWN * (r + 0.5) * CELL

        frame = VGroup(*[
            Square(CELL, stroke_width=1, color=MUTED).move_to(pos(r, c))
            for r in range(N + 1) for c in range(N + 1) if (r, c) != (0, 0)
        ])
        times = MathTex(r"\times", color=MUTED, font_size=30).move_to(pos(0, 0))
        headers = VGroup(*[MathTex(str(k), color=PRIMARY, font_size=26).move_to(pos(0, k)) for k in range(1, N + 1)],
                         *[MathTex(str(k), color=PRIMARY, font_size=26).move_to(pos(k, 0)) for k in range(1, N + 1)])
        self.play(Create(frame, lag_ratio=0.01), Write(times), Write(headers), run_time=2)

        cells = {}
        for r in range(1, N + 1):
            row = VGroup()
            for c in range(1, N + 1):
                m = MathTex(str(r * c), color=TEXT_COLOR, font_size=24).move_to(pos(r, c))
                cells[r, c] = m
                row.add(m)
            self.play(LaggedStart(*[FadeIn(m) for m in row], lag_ratio=0.08), run_time=0.45)
        self.wait(0.5)

        # Squares on the diagonal
        diag = VGroup(*[Square(CELL, color=ACCENT, fill_color=ACCENT, fill_opacity=0.3, stroke_width=2).move_to(pos(k, k))
                        for k in range(1, N + 1)])
        self.play(LaggedStart(*[FadeIn(d) for d in diag], lag_ratio=0.1))
        squares = MathTex(r"n \cdot n = n^2", color=ACCENT, font_size=BODY_SIZE).move_to(RIGHT * 4 + UP * 2)
        self.play(Write(squares))
        self.wait(0.5)

        # One pair: 3·4 and 4·3
        a = SurroundingRectangle(cells[3, 4], color=HIGHLIGHT, buff=0.08)
        b = SurroundingRectangle(cells[4, 3], color=HIGHLIGHT, buff=0.08)
        pair = colored_tex(r"3 \cdot 4", "=", r"4 \cdot 3", "=", "12", colors={0: HIGHLIGHT, 2: HIGHLIGHT}).move_to(RIGHT * 4)
        self.play(Create(a), Create(b), Write(pair))
        self.wait(0.8)

        # The upper half folds onto the lower half
        mirror = DashedLine(pos(1, 1) + UL * CELL / 2, pos(N, N) + DR * CELL / 2, color=ACCENT)
        self.play(FadeOut(a), FadeOut(b), Create(mirror))
        upper = VGroup(*[cells[r, c] for r in range(1, N + 1) for c in range(r + 1, N + 1)])
        ghosts = VGroup(*[cells[r, c].copy().set_color(SECONDARY) for r in range(1, N + 1) for c in range(r + 1, N + 1)])
        targets = [pos(c, r) for r in range(1, N + 1) for c in range(r + 1, N + 1)]
        self.play(upper.animate.set_color(SECONDARY))
        self.play(*[g.animate.move_to(t) for g, t in zip(ghosts, targets)], run_time=2)
        rule = colored_tex("a", r"\cdot", "b", "=", "b", r"\cdot", "a", colors={0: SECONDARY, 2: PRIMARY, 4: PRIMARY, 6: SECONDARY},
                           size=TITLE_SIZE).move_to(RIGHT * 4 + DOWN * 2)
        self.play(Write(rule))
        self.wait(2)
