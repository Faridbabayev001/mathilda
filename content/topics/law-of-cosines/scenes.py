from manim import *

from shared.style import *

U = 0.85                      # scene units per unit length
Cv = np.array([-4.4, -2.4, 0])  # vertex with the angle γ
A_LEN, B_LEN = 3, 4


def fmt(v: float, d: int = 1) -> str:
    """A decimal with a comma: 13{,}0."""
    return f"{v:.{d}f}".replace(".", "{,}")


class CorrectionTerm(Scene):
    """Sides a = 3 and b = 4 hinge at the angle γ; c² equals a² + b² only at 90°, otherwise the term −2ab cos γ corrects it."""

    def construct(self):
        g = ValueTracker(90.0)
        Bp = Cv + RIGHT * A_LEN * U
        Ap = lambda: Cv + B_LEN * U * np.array([np.cos(g.get_value() * DEGREES), np.sin(g.get_value() * DEGREES), 0])

        def tri():
            a = Ap()
            gm = g.get_value() * DEGREES
            side_a = Line(Cv, Bp, color=SECONDARY, stroke_width=7)
            side_b = Line(Cv, a, color=PRIMARY, stroke_width=7)
            side_c = Line(a, Bp, color=ACCENT, stroke_width=7)
            ang = Sector(radius=0.55, start_angle=0, angle=gm, arc_center=Cv, color=HIGHLIGHT, fill_opacity=0.8, stroke_width=0)
            mid = Cv + 0.85 * np.array([np.cos(gm / 2), np.sin(gm / 2), 0])
            labs = VGroup(MathTex("a", color=SECONDARY, font_size=40).next_to(side_a, DOWN, buff=0.15),
                          MathTex("b", color=PRIMARY, font_size=40).move_to((Cv + a) / 2 + rotate_vector(normalize(a - Cv), PI / 2) * 0.35),
                          MathTex("c", color=ACCENT, font_size=40).move_to((a + Bp) / 2 + rotate_vector(normalize(Bp - a), PI / 2) * 0.35),
                          MathTex(r"\gamma", color=HIGHLIGHT, font_size=34).move_to(mid))
            return VGroup(Polygon(Cv, Bp, a, stroke_width=0, fill_color=PRIMARY, fill_opacity=0.1),
                          side_a, side_b, side_c, ang, labs)

        triangle = always_redraw(tri)
        self.play(FadeIn(triangle))

        law = MathTex("c^2", "=", "a^2", "+", "b^2", "-", r"2ab\cos\gamma", font_size=TITLE_SIZE - 6)
        law[0].set_color(ACCENT)
        law[2].set_color(SECONDARY)
        law[4].set_color(PRIMARY)
        law[6].set_color(HIGHLIGHT)
        law.move_to(RIGHT * 2.9 + UP * 2.6)
        nums = MathTex("c^2", "=", "9", "+", "16", "-", r"24\cos\gamma", font_size=BODY_SIZE + 4)
        nums[0].set_color(ACCENT)
        nums[2].set_color(SECONDARY)
        nums[4].set_color(PRIMARY)
        nums[6].set_color(HIGHLIGHT)
        nums.next_to(law, DOWN, buff=0.5)
        self.play(Write(law))
        self.play(Write(nums))

        def readout():
            gm = g.get_value()
            c2 = 25 - 24 * np.cos(gm * DEGREES)
            r = VGroup(MathTex(rf"\gamma = {round(gm)}^\circ", color=HIGHLIGHT, font_size=BODY_SIZE + 4),
                       MathTex(rf"c^2 = {fmt(c2)}", color=ACCENT, font_size=BODY_SIZE + 4))
            return r.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(RIGHT * 2.9 + DOWN * 1.3)

        vals = always_redraw(readout)
        self.play(FadeIn(vals))
        pyth = MathTex(r"\cos 90^\circ = 0", font_size=BODY_SIZE, color=MUTED).move_to(RIGHT * 2.9 + DOWN * 3.0)
        self.play(FadeIn(pyth))
        self.wait(0.8)
        self.play(FadeOut(pyth))
        for target in (60, 120, 150, 90):
            self.play(g.animate.set_value(target), run_time=1.8, rate_func=smooth)
            self.wait(0.6)
        self.wait(1.5)
