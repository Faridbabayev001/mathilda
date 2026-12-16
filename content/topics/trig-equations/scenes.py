from manim import *

from shared.style import *

X0, X1 = -4.2, 13.6


def fmt(v: float, d: int = 2) -> str:
    """A decimal with a comma: 0{,}50."""
    s = f"{v:.{d}f}"
    if s.startswith("-") and float(s) == 0:
        s = s[1:]
    return s.replace(".", "{,}")


def roots(a: float) -> list[float]:
    """All x in [X0, X1] with sin x = a."""
    if abs(a) > 1:
        return []
    base = np.arcsin(a)
    out = []
    for k in range(-2, 4):
        for x in (base + TAU * k, PI - base + TAU * k):
            if X0 <= x <= X1 and all(abs(x - y) > 1e-6 for y in out):
                out.append(x)
    return out


class LineCutsWave(Scene):
    """The line y = a cuts the sine wave again and again (or never, if |a| > 1); the solutions repeat every 2π."""

    def construct(self):
        axes = Axes(x_range=[X0, X1, PI], y_range=[-1.6, 1.6, 1], x_length=13.2, y_length=3.8, tips=False,
                    axis_config={"color": MUTED}).shift(DOWN * 0.6)
        wave = axes.plot(np.sin, x_range=[X0, X1], color=PRIMARY, stroke_width=5)
        self.play(Create(axes), Create(wave, run_time=2))

        a = ValueTracker(0.5)
        line = always_redraw(lambda: DashedLine(axes.c2p(X0, a.get_value()), axes.c2p(X1, a.get_value()), color=ACCENT, stroke_width=4))
        dots = always_redraw(lambda: VGroup(*[Dot(axes.c2p(x, a.get_value()), color=HIGHLIGHT, radius=0.1) for x in roots(a.get_value())]))
        eq = always_redraw(lambda: MathTex(rf"\sin x = {fmt(a.get_value())}", font_size=TITLE_SIZE - 8).to_edge(UP, buff=0.6))
        self.play(Create(line), FadeIn(eq))
        self.play(FadeIn(dots))
        for target in (-0.8, 1.0, 1.35, 0.5):
            self.play(a.animate.set_value(target), run_time=1.6)
            self.wait(0.5)

        # Back at a = 1/2: name the two basic solutions and the 2π step
        half = MathTex(r"\sin x = \tfrac12", font_size=TITLE_SIZE - 8).move_to(eq)
        self.remove(eq)
        self.add(half)
        x1, x2 = PI / 6, 5 * PI / 6
        labs = VGroup(MathTex(r"\tfrac{\pi}{6}", color=HIGHLIGHT, font_size=34).next_to(axes.c2p(x1, 0), DOWN, buff=0.2),
                      MathTex(r"\tfrac{5\pi}{6}", color=HIGHLIGHT, font_size=34).next_to(axes.c2p(x2, 0), DOWN, buff=0.2))
        drops = VGroup(*[DashedLine(axes.c2p(x, 0.5), axes.c2p(x, 0), color=HIGHLIGHT, stroke_width=2) for x in (x1, x2)])
        self.play(Create(drops), Write(labs))
        jumps = VGroup()
        for x in (x1, x2):
            for k in (-1, 1):
                if X0 <= x + TAU * k <= X1:
                    s, e = (x, x + TAU * k)
                    arc = CurvedArrow(axes.c2p(s, 0.5) + UP * 0.15, axes.c2p(e, 0.5) + UP * 0.15, angle=-PI / 3 * k,
                                      color=SECONDARY, stroke_width=3, tip_length=0.18)
                    jumps.add(arc)
        step = MathTex(r"2\pi", color=SECONDARY, font_size=34).move_to(axes.c2p(x1 + PI, 1.75))
        self.play(LaggedStart(*[Create(j) for j in jumps], lag_ratio=0.25), FadeIn(step), run_time=2)

        res = MathTex(r"x = \tfrac{\pi}{6} + 2\pi k,\quad x = \tfrac{5\pi}{6} + 2\pi k", font_size=BODY_SIZE + 2)
        res.to_edge(DOWN, buff=0.25)
        self.play(Write(res))
        self.wait(2)
