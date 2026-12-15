from manim import *

from shared.style import *

X, U = 2.4, 0.6  # length of x and of 1


def tile(w, h, color, opacity=0.6):
    return Rectangle(width=w, height=h, stroke_width=2, color=TEXT_COLOR, fill_color=color, fill_opacity=opacity)


class AreaTiles(Scene):
    """x² + 5x + 6 laid out as tiles fills a rectangle (x + 2) by (x + 3)."""

    def construct(self):
        sq = tile(X, X, PRIMARY)
        bars = VGroup(*[tile(U, X, SECONDARY) for _ in range(5)])
        units = VGroup(*[tile(U, U, ACCENT, 0.8) for _ in range(6)])
        loose = VGroup(sq, bars.copy().arrange(RIGHT, buff=0.15), units.copy().arrange_in_grid(rows=2, buff=0.15))
        loose.arrange(RIGHT, buff=0.6, aligned_edge=DOWN).move_to(LEFT * 1.5 + DOWN * 0.3)
        bars, units = loose[1], loose[2]

        expr = MathTex("x^2", "+", "5x", "+", "6", font_size=TITLE_SIZE).to_edge(UP, buff=0.6)
        expr[0].set_color(PRIMARY)
        expr[2].set_color(SECONDARY)
        expr[4].set_color(ACCENT)
        self.play(FadeIn(sq), Write(expr[0]))
        self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.1), Write(expr[1:3]))
        self.play(LaggedStart(*[FadeIn(u) for u in units], lag_ratio=0.1), Write(expr[3:]))
        self.wait(0.5)

        # Arrange into one rectangle
        o = LEFT * 5.2 + DOWN * 2.2
        at = lambda x, y, w, h: o + RIGHT * (x + w / 2) + UP * (y + h / 2)
        moves = [sq.animate.move_to(at(0, 0, X, X))]
        for i in range(3):  # vertical bars to the right of x²
            moves.append(bars[i].animate.move_to(at(X + i * U, 0, U, X)))
        for i in range(2):  # horizontal bars above x²
            moves.append(bars[3 + i].animate.rotate(PI / 2).move_to(at(0, X + i * U, X, U)))
        for r in range(2):
            for c in range(3):
                moves.append(units[3 * r + c].animate.move_to(at(X + c * U, X + r * U, U, U)))
        self.play(*moves, run_time=2)

        rect = VGroup(sq, bars, units)
        bw = Brace(rect, DOWN, color=TEXT_COLOR)
        w = MathTex("x + 3", font_size=44, color=TEXT_COLOR).next_to(bw, DOWN, buff=0.1)
        bh = Brace(rect, LEFT, color=TEXT_COLOR)
        h = MathTex("x + 2", font_size=44, color=TEXT_COLOR).next_to(bh, LEFT, buff=0.1)
        self.play(GrowFromCenter(bw), Write(w), GrowFromCenter(bh), Write(h))

        result = MathTex("x^2", "+", "5x", "+", "6", "=", "(x+2)(x+3)", font_size=52)
        result[0].set_color(PRIMARY)
        result[2].set_color(SECONDARY)
        result[4].set_color(ACCENT)
        result.move_to(RIGHT * 3.4 + UP * 0.6)
        self.play(TransformMatchingTex(expr, result))
        hint = MathTex(r"2 + 3 = 5 \qquad 2 \cdot 3 = 6", font_size=BODY_SIZE, color=MUTED).next_to(result, DOWN, buff=0.7)
        self.play(FadeIn(hint))
        self.wait(2)
