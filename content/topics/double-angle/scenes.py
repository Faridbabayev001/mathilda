from manim import *

from shared.style import *


def sum_formula(first: str, x: str, color: str) -> MathTex:
    """sin(α+x) or cos(α+x) expanded, with every x coloured."""
    if first == "sin":
        parts = [r"\sin(\alpha", "+", x, ")", "=", r"\sin\alpha", r"\cos", x, "+", r"\cos\alpha", r"\sin", x]
    else:
        parts = [r"\cos(\alpha", "+", x, ")", "=", r"\cos\alpha", r"\cos", x, "-", r"\sin\alpha", r"\sin", x]
    tex = MathTex(*parts, font_size=BODY_SIZE + 2)
    for i in (2, 7, 11):
        tex[i].set_color(color)
    return tex


class EqualAngles(Scene):
    """Put β = α into the addition formulas; then check sin 2x = 2 sin x cos x on the graphs."""

    def construct(self):
        s1 = sum_formula("sin", r"\beta", HIGHLIGHT)
        c1 = sum_formula("cos", r"\beta", HIGHLIGHT)
        VGroup(s1, c1).arrange(DOWN, buff=0.45).to_edge(UP, buff=0.5)
        self.play(Write(s1))
        self.play(Write(c1))
        self.wait(0.5)

        s2 = sum_formula("sin", r"\alpha", ACCENT).move_to(s1)
        c2 = sum_formula("cos", r"\alpha", ACCENT).move_to(c1)
        self.play(*[Transform(s1[i], s2[i]) for i in (2, 7, 11)], *[Transform(c1[i], c2[i]) for i in (2, 7, 11)], run_time=1.5)
        self.wait(0.5)

        s3 = MathTex(r"\sin 2\alpha", "=", r"2\sin\alpha\cos\alpha", font_size=BODY_SIZE + 6).move_to(s1)
        c3 = MathTex(r"\cos 2\alpha", "=", r"\cos^2\alpha - \sin^2\alpha", font_size=BODY_SIZE + 6).move_to(c1)
        s3[2].set_color(ACCENT)
        c3[2].set_color(PRIMARY)
        self.play(ReplacementTransform(s1, s3), run_time=1.3)
        self.play(ReplacementTransform(c1, c3), run_time=1.3)
        self.wait(0.5)

        # Check on the graphs: the product 2 sin x cos x is the same wave as sin 2x
        axes = Axes(x_range=[0, TAU + 0.2, PI / 2], y_range=[-1.3, 1.3, 1], x_length=11.5, y_length=3.6, tips=False,
                    axis_config={"color": MUTED}).to_edge(DOWN, buff=0.4)
        xl = VGroup(*[MathTex(s, font_size=28, color=MUTED).next_to(axes.c2p(v, 0), DOWN, buff=0.15)
                      for v, s in [(PI / 2, r"\tfrac{\pi}{2}"), (PI, r"\pi"), (3 * PI / 2, r"\tfrac{3\pi}{2}"), (TAU, r"2\pi")]])
        self.play(Create(axes), FadeIn(xl))
        sx = axes.plot(np.sin, x_range=[0, TAU], color=MUTED, stroke_width=3)
        prod = axes.plot(lambda x: 2 * np.sin(x) * np.cos(x), x_range=[0, TAU], color=ACCENT, stroke_width=8)
        dbl = DashedVMobject(axes.plot(lambda x: np.sin(2 * x), x_range=[0, TAU], color=HIGHLIGHT, stroke_width=4), num_dashes=70)
        self.play(Create(sx), run_time=1.2)
        self.play(Create(prod), run_time=2)
        self.play(Create(dbl), run_time=2)
        self.play(Indicate(s3, color=ACCENT))
        self.wait(2)
