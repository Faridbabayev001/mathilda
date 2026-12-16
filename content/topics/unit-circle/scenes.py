from manim import *

from shared.style import *


def fmt(v: float, d: int = 2) -> str:
    """A decimal with a comma: 0{,}50."""
    s = f"{v:.{d}f}"
    if s.startswith("-") and float(s) == 0:
        s = s[1:]
    return s.replace(".", "{,}")


class RotatingPoint(Scene):
    """A point runs around the unit circle; its x-coordinate is cos θ and its y-coordinate is sin θ."""

    def construct(self):
        axes = Axes(x_range=[-1.4, 1.4, 1], y_range=[-1.4, 1.4, 1], x_length=7, y_length=7, tips=False,
                    axis_config={"color": MUTED}).shift(LEFT * 2.8)
        Oc = axes.c2p(0, 0)
        R = axes.x_axis.unit_size
        circle = Circle(radius=R, color=TEXT_COLOR, stroke_width=4).move_to(Oc)
        ticks = VGroup(MathTex("1", font_size=28, color=MUTED).next_to(axes.c2p(1, 0), DR, buff=0.1),
                       MathTex("-1", font_size=28, color=MUTED).next_to(axes.c2p(-1, 0), DL, buff=0.1),
                       MathTex("1", font_size=28, color=MUTED).next_to(axes.c2p(0, 1), UL, buff=0.1),
                       MathTex("-1", font_size=28, color=MUTED).next_to(axes.c2p(0, -1), DL, buff=0.1))
        self.play(Create(axes), Create(circle), FadeIn(ticks))

        t = ValueTracker(0.0)  # degrees
        P = lambda: axes.c2p(np.cos(t.get_value() * DEGREES), np.sin(t.get_value() * DEGREES))
        foot = lambda: axes.c2p(np.cos(t.get_value() * DEGREES), 0)

        def angle_arc():
            a = (t.get_value() % 360) * DEGREES
            return Arc(radius=0.6, start_angle=0, angle=max(a, 1e-3), arc_center=Oc, color=ACCENT, stroke_width=5)

        radius = always_redraw(lambda: Line(Oc, P(), color=TEXT_COLOR, stroke_width=4))
        cos_seg = always_redraw(lambda: Line(Oc, foot(), color=PRIMARY, stroke_width=8))
        sin_seg = always_redraw(lambda: Line(foot(), P(), color=SECONDARY, stroke_width=8))
        arc = always_redraw(angle_arc)
        dot = always_redraw(lambda: Dot(P(), color=ACCENT, radius=0.12))
        one = always_redraw(lambda: MathTex("1", font_size=34).move_to(
            Oc + (P() - Oc) * 0.55 + rotate_vector((P() - Oc) / R, PI / 2) * 0.3))
        self.play(Create(radius), FadeIn(dot), FadeIn(one))
        self.add(cos_seg, sin_seg, arc, dot)

        formula = MathTex(r"P", "=", r"(\cos\theta", ";", r"\sin\theta)", font_size=TITLE_SIZE - 6)
        formula[2].set_color(PRIMARY)
        formula[4].set_color(SECONDARY)
        formula.move_to(RIGHT * 3.9 + UP * 2.4)

        def readout():
            a = t.get_value()
            g = VGroup(MathTex(rf"\theta = {round(a)}^\circ", color=ACCENT, font_size=BODY_SIZE + 4),
                       MathTex(rf"\cos\theta = {fmt(np.cos(a * DEGREES))}", color=PRIMARY, font_size=BODY_SIZE + 4),
                       MathTex(rf"\sin\theta = {fmt(np.sin(a * DEGREES))}", color=SECONDARY, font_size=BODY_SIZE + 4))
            return g.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.9 + DOWN * 0.6)

        values = always_redraw(readout)
        self.play(Write(formula), FadeIn(values))
        for target in (30, 120, 225, 330, 360):
            self.play(t.animate.set_value(target), run_time=1.8, rate_func=smooth)
            self.wait(0.5)
        self.wait(1.5)
