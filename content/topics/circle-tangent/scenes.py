from manim import *

from shared.style import *


class SecantBecomesTangent(Scene):
    """A secant through T turns until its second point Q merges with T: the tangent, perpendicular to the radius OT."""

    def construct(self):
        O = LEFT * 2.2
        R = 2.4
        circle = Circle(radius=R, color=TEXT_COLOR, stroke_width=4).move_to(O)
        self.play(Create(circle))
        pt = lambda a: O + R * np.array([np.cos(a), np.sin(a), 0])
        T = pt(PI / 2)
        td = Dot(T, color=ACCENT, radius=0.11)
        od = Dot(O, color=MUTED)
        self.play(FadeIn(td), FadeIn(od), FadeIn(MathTex("T", font_size=40, color=ACCENT).next_to(T, UP, buff=0.15)),
                  FadeIn(MathTex("O", font_size=40, color=MUTED).next_to(O, DOWN, buff=0.15)))
        q = ValueTracker(-0.6)  # angle of the second point Q

        def secant():
            Q = pt(q.get_value())
            d = Q - T
            n = np.linalg.norm(d)
            d = d / n if n > 1e-6 else RIGHT
            return VGroup(Line(T - 4.0 * d, T + 4.0 * d, color=PRIMARY, stroke_width=5), Dot(Q, color=PRIMARY, radius=0.1))

        sec = always_redraw(secant)
        self.play(Create(sec))
        self.play(q.animate.set_value(PI / 2 - 0.02), run_time=3.5, rate_func=smooth)
        sec.clear_updaters()
        tangent = Line(T + LEFT * 4.0, T + RIGHT * 4.0, color=PRIMARY, stroke_width=6)
        self.play(Transform(sec, VGroup(tangent, Dot(T, color=PRIMARY, radius=0.1))))
        radius = Line(O, T, color=ACCENT, stroke_width=5)
        ra = RightAngle(Line(T, T + DOWN), Line(T, T + RIGHT), length=0.35, color=ACCENT)
        self.play(Create(radius), Create(ra))
        res = MathTex(r"OT \perp \ell", font_size=TITLE_SIZE - 6, color=ACCENT).move_to(RIGHT * 4.4 + UP * 1.0)
        ell = MathTex(r"\ell", font_size=44, color=PRIMARY).next_to(tangent.get_end(), DOWN, buff=0.15)
        self.play(Write(res), FadeIn(ell))
        self.wait(2)
