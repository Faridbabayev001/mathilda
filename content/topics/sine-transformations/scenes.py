from manim import *

from shared.style import *


def fmt(v: float, d: int = 1) -> str:
    """A decimal with a comma: 1{,}5."""
    s = f"{v:.{d}f}"
    if s.startswith("-") and float(s) == 0:
        s = s[1:]
    return s.replace(".", "{,}")


class AmplitudePeriodPhase(Scene):
    """y = A sin(kx + φ): A stretches the wave up and down, k squeezes it, φ slides it sideways."""

    def construct(self):
        law = MathTex("y", "=", "A", r"\sin(", "k", "x", "+", r"\varphi", ")", font_size=TITLE_SIZE)
        law[2].set_color(HIGHLIGHT)
        law[4].set_color(SECONDARY)
        law[7].set_color(PRIMARY)
        law.to_edge(UP, buff=0.4)
        axes = Axes(x_range=[-0.5, 4 * PI + 0.3, PI], y_range=[-2.3, 2.3, 1], x_length=12.6, y_length=4.6, tips=False,
                    axis_config={"color": MUTED, "include_numbers": False}).to_edge(DOWN, buff=0.4)
        xl = VGroup(*[MathTex(s, font_size=28, color=MUTED).next_to(axes.c2p(v, 0), DOWN, buff=0.15).shift(RIGHT * 0.2)
                      for v, s in [(PI, r"\pi"), (TAU, r"2\pi"), (3 * PI, r"3\pi"), (4 * PI, r"4\pi")]])
        yl = VGroup(*[MathTex(str(v), font_size=26, color=MUTED).next_to(axes.c2p(0, v), LEFT, buff=0.12) for v in (-2, -1, 1, 2)])
        self.play(Write(law), Create(axes), FadeIn(xl), FadeIn(yl))

        A, k, ph = ValueTracker(1.0), ValueTracker(1.0), ValueTracker(0.0)
        base = axes.plot(np.sin, x_range=[-0.5, 4 * PI + 0.3], color=MUTED, stroke_width=3)
        curve = always_redraw(lambda: axes.plot(lambda x: A.get_value() * np.sin(k.get_value() * x + ph.get_value()),
                                                x_range=[-0.5, 4 * PI + 0.3], color=ACCENT, stroke_width=6))
        self.play(Create(base), run_time=1.2)
        self.add(curve)

        def readout():
            items = [("A", A, HIGHLIGHT), ("k", k, SECONDARY), (r"\varphi", ph, PRIMARY)]
            g = VGroup(*[MathTex(rf"{n} = {fmt(t.get_value())}", color=c, font_size=BODY_SIZE) for n, t, c in items])
            return g.arrange(RIGHT, buff=0.9).next_to(law, DOWN, buff=0.35)

        vals = always_redraw(readout)
        self.play(FadeIn(vals))

        def focus(i):
            return Indicate(law[[2, 4, 7][i]], color=ACCENT, scale_factor=1.4)

        # Amplitude
        self.play(focus(0))
        for v in (2.0, 0.5, 1.0):
            self.play(A.animate.set_value(v), run_time=1.0)
        # Period T = 2π / k
        self.play(focus(1))
        for v in (2.0, 0.5, 1.0):
            self.play(k.animate.set_value(v), run_time=1.0)
        # Phase shift
        self.play(focus(2))
        for v in (1.5, -1.5, 0.0):
            self.play(ph.animate.set_value(v), run_time=1.0)

        # All together
        self.play(A.animate.set_value(1.5), k.animate.set_value(2.0), ph.animate.set_value(1.0), run_time=2)
        period = MathTex(r"T = \frac{2\pi}{k}", color=SECONDARY, font_size=BODY_SIZE + 4).to_corner(UR, buff=0.4).shift(DOWN * 0.1)
        self.play(Write(period))
        self.wait(2)
