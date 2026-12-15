from manim import *

from shared.style import *


class HowManyFit(Scene):
    """2 : 1/3 asks how many thirds fit into 2: six."""

    def construct(self):
        unit = 3.0
        wholes = VGroup(*[Rectangle(width=unit, height=0.9, color=TEXT_COLOR, stroke_width=3,
                                    fill_color=PRIMARY, fill_opacity=0.35) for _ in range(2)]).arrange(RIGHT, buff=0)
        wholes.move_to(UP * 1.2)
        ones = VGroup(*[MathTex("1", color=PRIMARY).next_to(w, UP) for w in wholes])
        q = colored_tex("2", ":", r"\frac{1}{3}", "=", "?", colors={0: PRIMARY, 2: SECONDARY, 4: ACCENT}, size=TITLE_SIZE)
        q.to_edge(DOWN, buff=0.7)
        self.play(FadeIn(wholes), Write(ones))
        self.play(Write(q))

        # One third, then cut both wholes into thirds
        piece = Rectangle(width=unit / 3, height=0.9, color=SECONDARY, fill_color=SECONDARY, fill_opacity=0.8)
        piece.next_to(wholes, DOWN, buff=0.6).align_to(wholes, LEFT)
        third = MathTex(r"\frac{1}{3}", color=SECONDARY).next_to(piece, LEFT, buff=0.3)
        self.play(FadeIn(piece), Write(third))
        cuts = VGroup(*[Line(wholes.get_corner(DL) + RIGHT * unit / 3 * k, wholes.get_corner(UL) + RIGHT * unit / 3 * k,
                             color=TEXT_COLOR, stroke_width=3) for k in (1, 2, 4, 5)])
        self.play(Create(cuts))

        # Lay the third into each slot and count
        counts = VGroup()
        for k in range(6):
            slot = wholes.get_corner(UL) + RIGHT * unit / 3 * (k + 0.5) + DOWN * 0.45
            copy = piece.copy()
            n = MathTex(str(k + 1), color=ACCENT, font_size=36).move_to(slot)
            self.play(copy.animate.move_to(slot).set_fill(SECONDARY, 0.55), run_time=0.4)
            self.add(n)
            counts.add(copy, n)
        answer = colored_tex("2", ":", r"\frac{1}{3}", "=", "2", r"\cdot", "3", "=", "6",
                             colors={0: PRIMARY, 2: SECONDARY, 4: PRIMARY, 6: SECONDARY, 8: ACCENT}, size=TITLE_SIZE)
        answer.move_to(q)
        self.play(TransformMatchingShapes(q, answer))
        self.wait(2)
