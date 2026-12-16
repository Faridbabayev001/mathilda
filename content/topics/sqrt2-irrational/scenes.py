from manim import *

from shared.style import *

U = 2.4  # scene units per unit


class Diagonal(Scene):
    """The diagonal of the unit square swings onto the number line at √2; assuming √2 = p/q leads to a contradiction."""

    def construct(self):
        O = np.array([-6.2, -2.6, 0])
        line = NumberLine(x_range=[0, 2, 1], length=2 * U, include_numbers=True, font_size=30, color=MUTED)
        line.shift(O - line.n2p(0))
        sq = Square(U, color=PRIMARY, stroke_width=4, fill_color=PRIMARY, fill_opacity=0.2).move_to(O + np.array([U / 2, U / 2, 0]))
        ones = VGroup(MathTex("1", font_size=34).next_to(sq, LEFT, buff=0.1), MathTex("1", font_size=34).next_to(sq, UP, buff=0.1))
        self.play(Create(line), DrawBorderThenFill(sq), FadeIn(ones))
        diag = Line(O, O + np.array([U, U, 0]), color=ACCENT, stroke_width=6)
        ld = MathTex(r"\sqrt{1^2 + 1^2} = \sqrt2", color=ACCENT, font_size=34).next_to(sq, UP, buff=0.55).shift(RIGHT * 0.6)
        self.play(Create(diag), Write(ld))

        arc = Arc(radius=np.sqrt(2) * U, start_angle=PI / 4, angle=-PI / 4, arc_center=O, color=ACCENT, stroke_width=2)
        arc = DashedVMobject(arc, num_dashes=20)
        self.play(Rotate(diag, -PI / 4, about_point=O), Create(arc), run_time=1.8)
        mark = Dot(line.n2p(np.sqrt(2)), color=ACCENT, radius=0.1)
        lm = MathTex(r"\sqrt2 \approx 1{,}414", color=ACCENT, font_size=34).next_to(mark, DOWN, buff=0.45)
        self.play(FadeIn(mark), Write(lm))

        steps = VGroup(
            MathTex(r"\sqrt2 = \frac{p}{q}", r",\quad (p, q) = 1", font_size=40),
            MathTex(r"p^2 = 2q^2", font_size=40),
            MathTex(r"p = 2k", r"\;\Rightarrow\;", r"4k^2 = 2q^2", font_size=40),
            MathTex(r"q^2 = 2k^2", r"\;\Rightarrow\;", r"q = 2m", font_size=40),
            MathTex(r"2 \mid p,\ \ 2 \mid q", font_size=44, color=HIGHLIGHT),
        ).arrange(DOWN, buff=0.38, aligned_edge=LEFT).to_edge(RIGHT, buff=0.6).shift(UP * 0.3)
        steps[0][1].set_color(SECONDARY)
        steps[2][0].set_color(PRIMARY)
        steps[3][2].set_color(PRIMARY)
        for s in steps:
            self.play(Write(s), run_time=1.0)
            self.wait(0.25)
        cross = Cross(steps[0][1], stroke_color=HIGHLIGHT, stroke_width=6)
        self.play(Create(cross))
        res = MathTex(r"\sqrt2 \notin \mathbb{Q}", color=ACCENT, font_size=TITLE_SIZE).next_to(steps, DOWN, buff=0.5)
        self.play(Write(res))
        self.wait(2)
