from manim import *

from shared.style import *


def jump(line, a, b, color, label_tex):
    """An arc above the number line from a to b with a small label."""
    arc = ArcBetweenPoints(line.n2p(a), line.n2p(b), angle=-PI / 2 if b > a else PI / 2, color=color, stroke_width=4)
    lbl = MathTex(label_tex, color=color, font_size=26).next_to(arc, UP, buff=0.05)
    return arc, lbl


class JumpsOnNumberLine(Scene):
    """5 + 4 as four jumps to the right, 9 − 6 as six jumps to the left."""

    def construct(self):
        line = NumberLine(x_range=[0, 12, 1], length=12, include_numbers=True, font_size=30,
                          color=TEXT_COLOR, numbers_to_exclude=[]).shift(DOWN * 0.5)
        self.play(Create(line), run_time=1.5)

        dot = Dot(line.n2p(5), radius=0.12, color=ACCENT)
        self.play(FadeIn(dot, scale=2))

        formula = colored_tex("5", "+", "4", "=", "9", colors={0: ACCENT, 2: SECONDARY, 4: PRIMARY}, size=TITLE_SIZE)
        formula.to_edge(UP, buff=0.8)
        self.play(Write(formula[:3]))

        arcs = VGroup()
        for i in range(4):
            arc, lbl = jump(line, 5 + i, 6 + i, SECONDARY, "+1")
            self.play(Create(arc), MoveAlongPath(dot, arc), FadeIn(lbl), run_time=0.6)
            arcs.add(arc, lbl)
        self.play(Write(formula[3:]), Indicate(dot, color=PRIMARY))
        self.wait(1)

        # Subtraction: jumps to the left
        minus = colored_tex("9", "-", "6", "=", "3", colors={0: PRIMARY, 2: HIGHLIGHT, 4: ACCENT}, size=TITLE_SIZE)
        minus.move_to(formula)
        self.play(FadeOut(arcs), ReplacementTransform(formula, minus[:3]))
        self.remove(*minus[3:])
        back = VGroup()
        for i in range(6):
            arc, lbl = jump(line, 9 - i, 8 - i, HIGHLIGHT, "-1")
            self.play(Create(arc), MoveAlongPath(dot, arc), FadeIn(lbl), run_time=0.45)
            back.add(arc, lbl)
        self.play(Write(minus[3:]), Indicate(dot, color=ACCENT))
        self.wait(2)
