from manim import *

from shared.style import *


def bar(parts, shaded, width=7, height=0.8, color=PRIMARY):
    cells = VGroup(*[
        Rectangle(width=width / parts, height=height, stroke_width=3, color=TEXT_COLOR,
                  fill_color=color, fill_opacity=0.75 if i < shaded else 0)
        for i in range(parts)
    ]).arrange(RIGHT, buff=0)
    return cells


class PartsOfWhole(Scene):
    """3/4 of a bar; then 1/2, 1/3, 1/4, 1/6: more parts means smaller parts."""

    def construct(self):
        whole = Rectangle(width=7, height=0.8, color=TEXT_COLOR, stroke_width=3).move_to(UP * 1.5)
        self.play(Create(whole))
        b = bar(4, 0).move_to(whole)
        self.play(FadeIn(b), FadeOut(whole))

        frac = MathTex(r"\frac{3}{4}", font_size=96).next_to(b, DOWN, buff=0.6)
        num, line, den = frac[0][0], frac[0][1], frac[0][2]
        num.set_color(PRIMARY)
        den.set_color(ACCENT)
        braces = Brace(b, UP, color=ACCENT)
        four = MathTex("4", color=ACCENT).next_to(braces, UP)
        self.play(GrowFromCenter(braces), Write(four))
        self.play(Write(line), TransformFromCopy(four, den))
        for i in range(3):
            self.play(b[i].animate.set_fill(PRIMARY, 0.75), run_time=0.4)
        self.play(TransformFromCopy(VGroup(*b[:3]), num))
        self.wait(1)

        self.play(FadeOut(VGroup(braces, four)), VGroup(b, frac).animate.scale(0.6).to_corner(UL, buff=0.6))

        # Unit fractions
        rows = VGroup()
        for n in (2, 3, 4, 6):
            r = bar(n, 1, width=6, height=0.6, color=SECONDARY)
            lbl = MathTex(rf"\frac{{1}}{{{n}}}", color=SECONDARY, font_size=40).next_to(r, LEFT, buff=0.4)
            rows.add(VGroup(lbl, r))
        rows.arrange(DOWN, buff=0.35, aligned_edge=RIGHT).move_to(RIGHT * 0.8 + DOWN * 0.6)
        for row in rows:
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)

        chain = MathTex(r"\frac{1}{2}", ">", r"\frac{1}{3}", ">", r"\frac{1}{4}", ">", r"\frac{1}{6}",
                        color=SECONDARY, font_size=44).to_corner(UR, buff=0.6)
        self.play(Write(chain))
        self.wait(2)
