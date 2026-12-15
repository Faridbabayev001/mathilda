from manim import *

from shared.style import *

A, B = 2.6, 1.4


class SquareSplits(Scene):
    """A square of side a + b splits into a², two ab rectangles and b²."""

    def construct(self):
        o = LEFT * 5.6 + DOWN * 2.0  # bottom-left corner
        S = A + B

        def rect(x0, y0, w, h, color, opacity=0.6):
            return Rectangle(width=w, height=h, stroke_width=3, color=TEXT_COLOR, fill_color=color, fill_opacity=opacity) \
                .move_to(o + RIGHT * (x0 + w / 2) + UP * (y0 + h / 2))

        whole = rect(0, 0, S, S, MUTED, 0.2)
        self.play(Create(whole))
        brace_b = Brace(whole, DOWN, color=TEXT_COLOR)
        side = MathTex("a", "+", "b", font_size=44).next_to(brace_b, DOWN, buff=0.1)
        side[0].set_color(SECONDARY)
        side[2].set_color(HIGHLIGHT)
        self.play(GrowFromCenter(brace_b), Write(side))
        area = MathTex("(a+b)^2", font_size=60, color=TEXT_COLOR).move_to(whole)
        self.play(Write(area))
        self.wait(0.5)

        # Cut along a from the left and from the bottom
        cuts = VGroup(Line(o + RIGHT * A, o + RIGHT * A + UP * S, color=TEXT_COLOR, stroke_width=3),
                      Line(o + UP * A, o + UP * A + RIGHT * S, color=TEXT_COLOR, stroke_width=3))
        self.play(FadeOut(area), Create(cuts))

        parts = [
            (rect(0, 0, A, A, SECONDARY), "a^2", SECONDARY),
            (rect(A, 0, B, A, ACCENT), "ab", ACCENT),
            (rect(0, A, A, B, ACCENT), "ab", ACCENT),
            (rect(A, A, B, B, HIGHLIGHT), "b^2", HIGHLIGHT),
        ]
        labels = VGroup()
        for r, tex, color in parts:
            lbl = MathTex(tex, color=BG_COLOR if tex != "ab" else BG_COLOR, font_size=48).move_to(r)
            self.play(FadeIn(r), Write(lbl), run_time=0.6)
            labels.add(lbl)

        formula = MathTex("(a+b)^2", "=", "a^2", "+", "2ab", "+", "b^2", font_size=56)
        formula[2].set_color(SECONDARY)
        formula[4].set_color(ACCENT)
        formula[6].set_color(HIGHLIGHT)
        formula.move_to(RIGHT * 2.9 + UP * 0.8)
        self.play(Write(formula))
        example = MathTex("(3+2)^2 = 9 + 12 + 4 = 25", font_size=BODY_SIZE, color=MUTED).next_to(formula, DOWN, buff=0.7)
        self.play(FadeIn(example))
        self.wait(2)
