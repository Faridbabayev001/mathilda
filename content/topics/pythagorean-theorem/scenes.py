from manim import *

from shared.style import *

A_, B_ = 1.5, 2.6  # legs a, b (scene units)


def tri(P, Q, R):
    return Polygon(P, Q, R, color=TEXT_COLOR, stroke_width=3, fill_color=PRIMARY, fill_opacity=0.85)


class Rearrangement(Scene):
    """Two (a+b) squares, each holding four copies of the triangle: one leaves c², the other leaves a² + b²."""

    def construct(self):
        a, b = A_, B_
        s = a + b
        L = np.array([-6.6, -2.9, 0])  # bottom-left of the left big square
        R = np.array([-1.6, -2.9, 0])
        frameL = Square(s, color=TEXT_COLOR, stroke_width=4).move_to(L + np.array([s / 2, s / 2, 0]))
        frameR = Square(s, color=TEXT_COLOR, stroke_width=4).move_to(R + np.array([s / 2, s / 2, 0]))
        self.play(Create(frameL), Create(frameR))

        # Left: four triangles around a tilted square c²
        p = lambda x, y, O=L: O + np.array([x, y, 0])
        left = VGroup(tri(p(0, 0), p(b, 0), p(0, a)), tri(p(b, 0), p(s, 0), p(s, b)),
                      tri(p(s, b), p(s, s), p(a, s)), tri(p(a, s), p(0, s), p(0, a)))
        csq = Polygon(p(b, 0), p(s, b), p(a, s), p(0, a), color=TEXT_COLOR, stroke_width=3, fill_color=ACCENT, fill_opacity=0.8)
        # Right: same four triangles as two rectangles, leaving a² and b²
        q = lambda x, y: R + np.array([x, y, 0])
        right = VGroup(tri(q(0, 0), q(b, 0), q(b, a)), tri(q(0, 0), q(0, a), q(b, a)),
                       tri(q(b, a), q(s, a), q(s, s)), tri(q(b, a), q(b, s), q(s, s)))
        sa = Square(a, color=TEXT_COLOR, stroke_width=3, fill_color=SECONDARY, fill_opacity=0.8).move_to(q(b + a / 2, a / 2))
        sb = Square(b, color=TEXT_COLOR, stroke_width=3, fill_color=HIGHLIGHT, fill_opacity=0.8).move_to(q(b / 2, a + b / 2))

        self.play(LaggedStart(*[FadeIn(t) for t in left], lag_ratio=0.2))
        self.play(FadeIn(csq))
        lc = MathTex("c^2", color=BG_COLOR, font_size=48).move_to(csq)
        self.play(Write(lc))
        # Move copies of the triangles into the right frame
        copies = left.copy()
        self.play(*[Transform(c, t) for c, t in zip(copies, right)], run_time=2)
        self.play(FadeIn(sa), FadeIn(sb))
        la = MathTex("a^2", color=BG_COLOR, font_size=40).move_to(sa)
        lb = MathTex("b^2", color=BG_COLOR, font_size=48).move_to(sb)
        self.play(Write(la), Write(lb))

        # Labels of the triangle sides
        sides = VGroup(MathTex("a", font_size=44).next_to(Line(p(0, 0), p(0, a)), LEFT, buff=0.1),
                       MathTex("b", font_size=44).next_to(Line(p(0, 0), p(b, 0)), DOWN, buff=0.1),
                       MathTex("c", font_size=44, color=BG_COLOR).move_to(p(b / 2, a / 2) + np.array([0.1, 0.0, 0])))
        self.play(FadeIn(sides))
        res = MathTex("a^2", "+", "b^2", "=", "c^2", font_size=TITLE_SIZE).move_to(RIGHT * 5.4 + UP * 0.0)
        res[0].set_color(SECONDARY)
        res[2].set_color(HIGHLIGHT)
        res[4].set_color(ACCENT)
        res.move_to(RIGHT * 5.0 + UP * 0.6)
        self.play(Write(res))
        self.wait(2)
