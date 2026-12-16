from manim import *

from shared.style import *

ROWS = 10
BALLS = 600
rng = np.random.default_rng(5)
STEPS = rng.integers(0, 2, (BALLS, ROWS))
BINS = np.bincount(STEPS.sum(axis=1), minlength=ROWS + 1)


class GaltonBoard(Scene):
    """Balls bounce left or right at every peg; the bins fill up into a bell curve."""

    def construct(self):
        dx, dy = 0.42, 0.36
        top = np.array([-3.0, 3.3, 0])
        peg = lambda r, k: top + np.array([(k - r / 2) * dx, -r * dy, 0])
        pegs = VGroup(*[Dot(peg(r, k), radius=0.05, color=MUTED) for r in range(ROWS) for k in range(r + 1)])
        self.play(LaggedStart(*[FadeIn(p) for p in pegs], lag_ratio=0.01), run_time=1.2)

        floor_y = top[1] - ROWS * dy - 3.0
        bin_x = lambda k: peg(ROWS, k)[0]
        walls = VGroup(*[Line([bin_x(k) - dx / 2, floor_y, 0], [bin_x(k) - dx / 2, top[1] - ROWS * dy, 0], color=MUTED, stroke_width=2)
                         for k in range(ROWS + 2)])
        floor = Line([bin_x(0) - dx / 2, floor_y, 0], [bin_x(ROWS) + dx / 2, floor_y, 0], color=MUTED, stroke_width=2)
        self.play(Create(walls), Create(floor))

        # A few balls bounce through the pegs
        for b in range(6):
            pts, k = [top + UP * 0.4], 0
            for r in range(ROWS):
                pts.append(peg(r, k) + UP * 0.12)
                k += STEPS[b, r]
            pts.append(np.array([bin_x(k), floor_y + 0.12, 0]))
            ball = Dot(pts[0], radius=0.1, color=ACCENT)
            route = VMobject().set_points_as_corners(pts)
            self.play(MoveAlongPath(ball, route), run_time=0.9 if b < 2 else 0.5, rate_func=linear)
            self.remove(ball)

        # All the balls: each bin grows to its count
        h = 2.9 / BINS.max()
        bars = VGroup(*[Rectangle(width=dx * 0.9, height=max(c * h, 0.01), stroke_width=0, fill_color=PRIMARY, fill_opacity=0.85)
                        .move_to([bin_x(k), floor_y, 0], aligned_edge=DOWN) for k, c in enumerate(BINS)])
        self.play(LaggedStart(*[GrowFromEdge(bar, DOWN) for bar in bars], lag_ratio=0.05), run_time=2.5)
        counts = VGroup(*[MathTex(str(c), font_size=20, color=MUTED).next_to(bar, UP, buff=0.05) for c, bar in zip(BINS, bars)])
        self.play(FadeIn(counts))

        # The bell curve: mean 5, standard deviation √(10/4)
        mu, sd = ROWS / 2, np.sqrt(ROWS / 4)
        bell = ParametricFunction(lambda t: np.array([bin_x(0) + t * dx, floor_y + BALLS * h * np.exp(-((t - mu) ** 2) / (2 * sd ** 2))
                                                      / (sd * np.sqrt(TAU)), 0]), t_range=[-0.5, ROWS + 0.5], color=ACCENT, stroke_width=5)
        self.play(Create(bell), run_time=2)
        law = MathTex(r"f(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x - \mu)^2}{2\sigma^2}}", color=ACCENT, font_size=40)
        law.to_corner(UR, buff=0.5)
        rule = VGroup(MathTex(r"\mu \pm \sigma:\ \approx 68\%", font_size=36),
                      MathTex(r"\mu \pm 2\sigma:\ \approx 95\%", font_size=36)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        rule.next_to(law, DOWN, buff=0.6).align_to(law, LEFT)
        self.play(Write(law))
        self.play(FadeIn(rule))
        self.wait(2)
