from manim import *

from shared.style import *

S = 6.0       # side of the sheet
U = 0.62      # scene units per unit of the sheet
V = lambda x: x * (S - 2 * x) ** 2


def fmt(v: float, d: int = 1) -> str:
    """A decimal with a comma: 16{,}0."""
    return f"{v:.{d}f}".replace(".", "{,}")


class FoldedBox(Scene):
    """Cut squares of side x from the corners of a 6×6 sheet and fold: the volume x(6−2x)² is largest at x = 1."""

    def construct(self):
        C = np.array([-4.4, -0.4, 0])
        x = ValueTracker(0.4)

        def sheet():
            xv = x.get_value()
            h = S / 2 * U
            c = xv * U
            outer = [C + np.array(p) for p in [(-h + c, -h, 0), (h - c, -h, 0), (h - c, -h + c, 0), (h, -h + c, 0), (h, h - c, 0),
                                                (h - c, h - c, 0), (h - c, h, 0), (-h + c, h, 0), (-h + c, h - c, 0), (-h, h - c, 0),
                                                (-h, -h + c, 0), (-h + c, -h + c, 0)]]
            body = Polygon(*outer, color=TEXT_COLOR, stroke_width=3, fill_color=PRIMARY, fill_opacity=0.35)
            base = Square((S - 2 * xv) * U, color=PRIMARY, stroke_width=2, fill_color=PRIMARY, fill_opacity=0.5).move_to(C)
            cuts = VGroup(*[Square(c, color=HIGHLIGHT, stroke_width=2).set_stroke(opacity=0.8).move_to(C + np.array([sx * (h - c / 2), sy * (h - c / 2), 0]))
                            for sx in (-1, 1) for sy in (-1, 1)])
            lx = MathTex("x", color=HIGHLIGHT, font_size=32).next_to(cuts[3], UP, buff=0.08)
            lb = MathTex("6 - 2x", color=PRIMARY, font_size=30).next_to(base, DOWN, buff=0.1).shift(DOWN * c)
            return VGroup(body, base, cuts, lx, lb)

        sh = always_redraw(sheet)
        six = MathTex("6", font_size=34).next_to(C + np.array([0, S / 2 * U, 0]), UP, buff=0.45)
        self.play(FadeIn(sh), FadeIn(six))

        axes = Axes(x_range=[0, 3.1, 1], y_range=[0, 18, 4], x_length=6.0, y_length=4.6, tips=False,
                    axis_config={"color": MUTED, "include_numbers": True, "font_size": 26}).move_to(RIGHT * 3.4 + DOWN * 0.6)
        vf = MathTex(r"V(x) = x\,(6 - 2x)^2", color=ACCENT, font_size=BODY_SIZE + 2).next_to(axes, UP, buff=0.5)
        self.play(Create(axes), Write(vf))
        curve = always_redraw(lambda: axes.plot(V, x_range=[0, max(x.get_value(), 0.01)], color=ACCENT, stroke_width=5))
        dot = always_redraw(lambda: Dot(axes.c2p(x.get_value(), V(x.get_value())), color=ACCENT, radius=0.1))
        read = always_redraw(lambda: MathTex(rf"x = {fmt(x.get_value(), 2)}", r"\quad", rf"V = {fmt(V(x.get_value()))}", font_size=36)
                             .next_to(axes, DOWN, buff=0.35))
        x.set_value(0.0)
        self.add(curve, dot, read)
        self.play(x.animate.set_value(2.2), run_time=4, rate_func=linear)
        self.play(x.animate.set_value(1.0), run_time=2.5, rate_func=smooth)

        peak = VGroup(DashedLine(axes.c2p(1, 0), axes.c2p(1, 16), color=SECONDARY, stroke_width=3),
                      Line(axes.c2p(0.55, 16), axes.c2p(1.45, 16), color=SECONDARY, stroke_width=4))
        res = MathTex(r"V'(x) = 0 \;\Rightarrow\; x = 1,\; V = 16", color=SECONDARY, font_size=36).next_to(vf, DOWN, buff=0.2)
        self.play(Create(peak), Write(res))
        self.wait(2)
