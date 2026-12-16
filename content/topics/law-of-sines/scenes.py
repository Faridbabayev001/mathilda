from manim import *

from shared.style import *

O = np.array([-2.9, -0.1, 0])
R = 2.9


def pt(deg: float) -> np.ndarray:
    return O + R * np.array([np.cos(deg * DEGREES), np.sin(deg * DEGREES), 0])


def angle_sector(V, P1, P2, r, color):
    a1 = np.arctan2(*(P1 - V)[1::-1])
    a2 = np.arctan2(*(P2 - V)[1::-1])
    start, sweep = a1, (a2 - a1) % TAU
    if sweep > PI:
        start, sweep = a2, TAU - sweep
    return Sector(radius=r, start_angle=start, angle=sweep, arc_center=V, color=color, fill_opacity=0.8, stroke_width=0)


class CircumscribedCircle(Scene):
    """Slide vertex A along the circumscribed circle until AB is a diameter: the angle stays α and a = 2R sin α."""

    def construct(self):
        B, C = pt(205), pt(335)
        circle = Circle(radius=R, color=MUTED, stroke_width=4).move_to(O)
        center = Dot(O, color=MUTED)
        lB = MathTex("B", font_size=38).next_to(B, DL, buff=0.1)
        lC = MathTex("C", font_size=38).next_to(C, DR, buff=0.1)
        BC = Line(B, C, color=SECONDARY, stroke_width=7)
        la = MathTex("a", color=SECONDARY, font_size=42).next_to(BC, DOWN, buff=0.15)
        self.play(Create(circle), FadeIn(center))

        t = ValueTracker(100.0)
        A = lambda: pt(t.get_value())

        def tri():
            a = A()
            return VGroup(Line(a, B, color=TEXT_COLOR, stroke_width=4), Line(a, C, color=TEXT_COLOR, stroke_width=4),
                          angle_sector(a, B, C, 0.6, ACCENT), Dot(a, color=ACCENT, radius=0.1),
                          MathTex(r"\alpha", color=BG_COLOR, font_size=30).move_to(a + 0.4 * normalize((B + C) / 2 - a)),
                          MathTex("A", font_size=38).move_to(a + 0.4 * normalize(a - O)))

        triangle = always_redraw(tri)
        self.play(Create(BC), Write(la), FadeIn(triangle), FadeIn(lB), FadeIn(lC))
        self.wait(0.4)
        self.play(t.animate.set_value(60), run_time=1.2)
        self.play(t.animate.set_value(140), run_time=1.4)

        # Move A to the point opposite B: BA becomes a diameter
        self.play(t.animate.set_value(25), run_time=2)
        diam = Line(B, pt(25), color=PRIMARY, stroke_width=6)
        l2r = MathTex("2R", color=PRIMARY, font_size=40).move_to(O + 0.45 * normalize(rotate_vector(pt(25) - B, PI / 2)))
        s = 0.25
        u, w = normalize(B - C) * s, normalize(pt(25) - C) * s
        right = VMobject(color=TEXT_COLOR, stroke_width=3).set_points_as_corners([C + u, C + u + w, C + w])
        self.play(Create(diam), Write(l2r))
        self.play(Create(right))

        res = VGroup(MathTex(r"\sin\alpha = \frac{a}{2R}", font_size=BODY_SIZE + 6),
                     MathTex(r"\frac{a}{\sin\alpha} = 2R", font_size=BODY_SIZE + 6),
                     MathTex(r"\frac{a}{\sin\alpha} = \frac{b}{\sin\beta} = \frac{c}{\sin\gamma}", font_size=BODY_SIZE + 2))
        res.arrange(DOWN, buff=0.55).move_to(RIGHT * 3.9 + UP * 0.6)
        res[0][0][0:4].set_color(ACCENT)
        res[0][0][5].set_color(SECONDARY)
        res[0][0][7:9].set_color(PRIMARY)
        res[1][0][-2:].set_color(PRIMARY)
        self.play(Write(res[0]))
        self.play(TransformFromCopy(res[0], res[1]))
        self.play(Write(res[2]))
        self.play(Circumscribe(res[1], color=PRIMARY))
        self.wait(2)
