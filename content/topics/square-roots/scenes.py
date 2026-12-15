from manim import *

from shared.style import *


class SideFromArea(Scene):
    """A square of area 16 has side 4; a square of area 2 has side √2."""

    def construct(self):
        c = 0.6
        grid = VGroup(*[Square(c, color=TEXT_COLOR, stroke_width=1.5, fill_color=PRIMARY, fill_opacity=0.55)
                        .move_to(RIGHT * c * (i + 0.5) + UP * c * (j + 0.5)) for i in range(4) for j in range(4)])
        grid.move_to(LEFT * 4.2 + UP * 0.3)
        self.play(LaggedStart(*[FadeIn(s, scale=0.6) for s in grid], lag_ratio=0.04))
        area = MathTex("16", color=TEXT_COLOR, font_size=TITLE_SIZE).move_to(grid)
        self.play(Write(area))

        brace = Brace(grid, DOWN, color=ACCENT)
        side = MathTex("4", color=ACCENT, font_size=BODY_SIZE).next_to(brace, DOWN)
        self.play(GrowFromCenter(brace), Write(side))
        f1 = MathTex(r"\sqrt{16}", "=", "4", font_size=TITLE_SIZE)
        f1[0].set_color(PRIMARY)
        f1[2].set_color(ACCENT)
        f1.next_to(brace, DOWN, buff=0.9)
        sq = MathTex("4^2 = 16", font_size=BODY_SIZE, color=MUTED).next_to(f1, DOWN, buff=0.3)
        self.play(Write(f1), FadeIn(sq))
        self.wait(0.8)

        # A square of area 2: inside a 2×2 block, through the midpoints of its sides
        u = 1.3
        o = RIGHT * 0.4 + DOWN * 0.9  # bottom-left corner of the 2×2 block
        block = VGroup(*[Square(u, color=MUTED, stroke_width=2).move_to(o + RIGHT * u * (i + 0.5) + UP * u * (j + 0.5))
                         for i in range(2) for j in range(2)])
        self.play(Create(block))
        pts = [o + RIGHT * u, o + RIGHT * 2 * u + UP * u, o + RIGHT * u + UP * 2 * u, o + UP * u]
        tilted = Polygon(*pts, color=SECONDARY, stroke_width=4, fill_color=SECONDARY, fill_opacity=0.55)
        self.play(DrawBorderThenFill(tilted))

        # Each unit square is cut in half by the diagonal: 4 halves = 2
        halves = VGroup(*[MathTex(r"\tfrac{1}{2}", color=BG_COLOR, font_size=30).move_to(
            (pts[k] + pts[(k + 1) % 4] + (o + RIGHT * u + UP * u)) / 3) for k in range(4)])
        self.play(FadeIn(halves))
        a2 = MathTex("4 \\cdot \\tfrac{1}{2} = 2", color=SECONDARY, font_size=BODY_SIZE).next_to(block, UP, buff=0.4)
        self.play(Write(a2))

        edge = Line(pts[0], pts[1], color=ACCENT, stroke_width=7)
        self.play(Create(edge))
        f2 = MathTex(r"\sqrt{2}", r"\approx", "1{,}41", font_size=TITLE_SIZE)
        f2[0].set_color(ACCENT)
        f2.next_to(block, RIGHT, buff=0.5).shift(DOWN * 0.3)
        self.play(Write(f2))
        self.wait(2)
