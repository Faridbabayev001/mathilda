from manim import *

from shared.style import *


class SpringAndWave(Scene):
    """A mass on a spring bobs up and down; its height traced over time is a cosine wave; the force is -kx."""

    def construct(self):
        U = 1.5           # scene units per unit of displacement
        MX = -5.4         # x of the mass
        TOP = 3.3         # ceiling
        t = ValueTracker(0)

        def pos():
            return U * np.cos(t.get_value())

        ceiling = Line([MX - 0.9, TOP, 0], [MX + 0.9, TOP, 0], color=MUTED, stroke_width=6)
        hatch = VGroup(*[Line([x, TOP, 0], [x + 0.2, TOP + 0.2, 0], color=MUTED, stroke_width=2)
                         for x in np.arange(MX - 0.85, MX + 0.8, 0.25)])
        eqline = DashedLine([MX - 1.0, 0, 0], [6.6, 0, 0], color=MUTED, stroke_width=2, dash_length=0.1)

        def spring():
            y1 = pos() + 0.4
            n = 14
            ys = np.linspace(TOP, y1, 2 * n + 1)
            pts = [[MX, TOP, 0]]
            for i, y in enumerate(ys[1:-1]):
                pts.append([MX + (0.3 if i % 2 == 0 else -0.3), y, 0])
            pts.append([MX, y1, 0])
            return VMobject(color=TEXT_COLOR, stroke_width=3).set_points_as_corners(pts)

        spr = always_redraw(spring)
        mass = always_redraw(lambda: Square(0.8, color=ACCENT, fill_opacity=0.8).move_to([MX, pos(), 0]))
        force = always_redraw(lambda: Arrow([MX + 0.75, pos(), 0], [MX + 0.75, pos() - 0.8 * pos(), 0], buff=0,
                                            color=HIGHLIGHT, stroke_width=5, max_tip_length_to_length_ratio=0.35)
                              if abs(pos()) > 0.15 else VectorizedPoint([MX + 0.75, pos(), 0]))
        self.play(Create(ceiling), Create(hatch), Create(eqline))
        self.add(spr, mass)
        self.wait(0.3)

        axes = Axes(x_range=[0, 4 * PI, PI], y_range=[-1.3, 1.3, 1], x_length=9.2, y_length=2.6 * U,
                    axis_config={"stroke_color": MUTED, "stroke_width": 2, "include_tip": False})
        axes.shift(np.array([-3.6, 0, 0]) - axes.c2p(0, 0))
        tlab = MathTex("t", font_size=34, color=MUTED).next_to(axes.x_axis.get_end(), UP, buff=0.1)
        eq = MathTex("m", "x''", "=", "-k", "x", font_size=48).move_to(RIGHT * 2.0 + UP * 3.2)
        eq[1].set_color(ACCENT)
        eq[3].set_color(HIGHLIGHT)
        self.play(Create(axes), FadeIn(tlab), Write(eq))
        self.add(force)

        wave = always_redraw(lambda: axes.plot(np.cos, x_range=[0, max(t.get_value(), 0.01), 0.02],
                                               color=PRIMARY, stroke_width=5))
        pen = always_redraw(lambda: Dot(axes.c2p(t.get_value(), np.cos(t.get_value())), color=PRIMARY, radius=0.09))
        link = always_redraw(lambda: DashedLine([MX + 0.45, pos(), 0], axes.c2p(t.get_value(), np.cos(t.get_value())),
                                                color=ACCENT, stroke_width=2, stroke_opacity=0.6))
        self.add(wave, link, pen)
        self.play(t.animate.set_value(2 * PI), run_time=4.5, rate_func=linear)
        sol = MathTex(r"x = A\cos\omega t", font_size=44, color=PRIMARY).next_to(eq, RIGHT, buff=0.8)
        self.play(t.animate.set_value(3 * PI), Write(sol), run_time=2.25, rate_func=linear)
        omega = MathTex(r"\omega = \sqrt{\frac{k}{m}}", font_size=40).move_to(RIGHT * 2.0 + DOWN * 2.9)
        period = MathTex(r"T = 2\pi\sqrt{\frac{m}{k}}", font_size=40).next_to(omega, RIGHT, buff=0.9)
        self.play(t.animate.set_value(4 * PI), Write(omega), Write(period), run_time=2.25, rate_func=linear)
        brace = BraceBetweenPoints(axes.c2p(0, -1.15), axes.c2p(2 * PI, -1.15), DOWN, color=ACCENT)
        bl = MathTex("T", font_size=36, color=ACCENT).next_to(brace, DOWN, buff=0.1)
        self.play(FadeIn(brace), Write(bl))
        self.wait(1.5)
