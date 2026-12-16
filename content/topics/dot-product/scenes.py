from manim import *

from shared.style import *

LA, LB = 3.6, 2.4  # lengths of a and b (scene units = units)


def fmt(v: float, d: int = 1) -> str:
    """A decimal with a comma: 4{,}3."""
    s = f"{v:.{d}f}"
    if s.startswith("-") and float(s) == 0:
        s = s[1:]
    return s.replace(".", "{,}")


class Projection(Scene):
    """b turns around a; its shadow on a gives a·b = |a|·|b|·cos θ: positive, zero at 90°, negative beyond."""

    def construct(self):
        O = np.array([-2.6, -0.8, 0])
        line = DashedLine(O + LEFT * 3.2, O + RIGHT * 4.4, color=MUTED, stroke_width=2)
        a = Arrow(O, O + RIGHT * LA, buff=0, color=ACCENT, stroke_width=7, max_tip_length_to_length_ratio=0.1)
        la = MathTex(r"\vec a", color=ACCENT, font_size=44).next_to(a.get_end(), DOWN, buff=0.2)
        self.play(Create(line), GrowArrow(a), Write(la))

        t = ValueTracker(40.0)
        B = lambda: O + LB * np.array([np.cos(t.get_value() * DEGREES), np.sin(t.get_value() * DEGREES), 0])

        def picture():
            th = t.get_value() * DEGREES
            b = B()
            foot = np.array([b[0], O[1], 0])
            proj = LB * np.cos(th)
            col = SECONDARY if proj > 0.05 else HIGHLIGHT if proj < -0.05 else MUTED
            g = VGroup(Arrow(O, b, buff=0, color=PRIMARY, stroke_width=7, max_tip_length_to_length_ratio=0.15),
                       DashedLine(b, foot, color=MUTED, stroke_width=2),
                       Line(O, foot, color=col, stroke_width=10),
                       Arc(radius=0.6, start_angle=0, angle=th, arc_center=O, color=TEXT_COLOR, stroke_width=3),
                       MathTex(r"\theta", font_size=34).move_to(O + 0.95 * np.array([np.cos(th / 2), np.sin(th / 2), 0])),
                       MathTex(r"\vec b", color=PRIMARY, font_size=44).move_to(O + (LB + 0.4) * np.array([np.cos(th), np.sin(th), 0])))
            return g

        pic = always_redraw(picture)
        self.play(FadeIn(pic))

        law = MathTex(r"\vec a \cdot \vec b = |\vec a|\,|\vec b|\cos\theta", font_size=BODY_SIZE + 4).to_corner(UR, buff=0.45)

        def readout():
            th = t.get_value()
            val = LA * LB * np.cos(th * DEGREES)
            col = SECONDARY if val > 0.05 else HIGHLIGHT if val < -0.05 else TEXT_COLOR
            return VGroup(MathTex(rf"\theta = {round(th)}^\circ", font_size=40),
                          MathTex(rf"\vec a \cdot \vec b = {fmt(val)}", color=col, font_size=44)
                          ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(law, DOWN, buff=0.5).align_to(law, LEFT)

        vals = always_redraw(readout)
        self.play(Write(law), FadeIn(vals))
        for target in (90, 140, 180, 60):
            self.play(t.animate.set_value(target), run_time=2, rate_func=smooth)
            if target == 90:
                perp = MathTex(r"\vec a \perp \vec b \iff \vec a \cdot \vec b = 0", font_size=38).to_corner(DR, buff=0.5)
                self.play(FadeIn(perp))
            self.wait(0.5)
        coords = MathTex(r"\vec a \cdot \vec b = a_x b_x + a_y b_y", color=MUTED, font_size=38).next_to(perp, UP, buff=0.3, aligned_edge=RIGHT)
        self.play(FadeIn(coords))
        self.wait(2)
