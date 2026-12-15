from manim import *

from shared.style import *

ROWS = [("3", "-6", -6), ("2", "-4", -4), ("1", "-2", -2), ("0", "0", 0), ("(-1)", "2", 2), ("(-2)", "4", 4)]


class PatternContinues(Scene):
    """3·(−2), 2·(−2), … grows by 2 each step; the pattern continues past zero, so (−1)·(−2) = 2."""

    def construct(self):
        line = NumberLine(x_range=[-6, 6, 1], length=11, color=TEXT_COLOR, include_numbers=True, font_size=26)
        line.to_edge(DOWN, buff=0.8)
        self.play(Create(line))

        eqs = VGroup()
        for a, r, _ in ROWS:
            neg_a = a.startswith("(")
            eq = MathTex(a, r"\cdot", "(-2)", "=", r, font_size=BODY_SIZE + 4, color=TEXT_COLOR)
            eq[0].set_color(HIGHLIGHT if neg_a else PRIMARY)
            eq[2].set_color(HIGHLIGHT)
            eq[4].set_color(ACCENT)
            eqs.add(eq)
        eqs.arrange(DOWN, buff=0.28, aligned_edge=RIGHT)
        for eq in eqs:  # align on the "=" sign
            eq.shift(RIGHT * (eqs[0][3].get_x() - eq[3].get_x()))
        eqs.to_corner(UL, buff=0.5).shift(RIGHT * 0.8)

        dot = Dot(line.n2p(-6), radius=0.13, color=ACCENT)
        for i, (eq, (_, _, value)) in enumerate(zip(eqs, ROWS)):
            if i < 4:
                self.play(Write(eq), dot.animate.move_to(line.n2p(value)) if i else FadeIn(dot, scale=2), run_time=0.8)
            else:
                self.play(Write(eq[:4]), run_time=0.6)
                arc = ArcBetweenPoints(line.n2p(value - 2), line.n2p(value), angle=-PI / 2, color=SECONDARY)
                plus = MathTex("+2", color=SECONDARY, font_size=28).next_to(arc, UP, buff=0.05)
                self.play(Create(arc), FadeIn(plus), MoveAlongPath(dot, arc), run_time=0.8)
                self.play(TransformFromCopy(dot, eq[4]))
                self.play(FadeOut(arc), FadeOut(plus), run_time=0.3)
            if i == 2:
                step = MathTex("+2", color=SECONDARY, font_size=32).next_to(eqs[:3], RIGHT, buff=0.5)
                self.play(FadeIn(step))
        self.play(Circumscribe(eqs[4:], color=ACCENT))

        rules = VGroup(
            MathTex("+", r"\cdot", "+", "=", "+"),
            MathTex("+", r"\cdot", "-", "=", "-"),
            MathTex("-", r"\cdot", "+", "=", "-"),
            MathTex("-", r"\cdot", "-", "=", "+"),
        ).arrange(DOWN, buff=0.3).move_to(RIGHT * 4 + UP * 1.4)
        for rule in rules:
            rule.set_font_size(TITLE_SIZE)
            for k in (0, 2, 4):
                rule[k].set_color(PRIMARY if rule[k].get_tex_string() == "+" else HIGHLIGHT)
        rules.arrange(DOWN, buff=0.25).move_to(RIGHT * 4 + UP * 1.4)
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.3) for r in rules], lag_ratio=0.25))
        self.play(Indicate(rules[3], color=ACCENT))
        self.wait(2)
