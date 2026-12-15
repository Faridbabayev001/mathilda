from manim import *

from shared.style import *


class TooShortToClose(Scene):
    """Two sticks hinged at the ends of a base swing up: 3 and 4 on a base of 6 meet; 2 and 3 on 6 never reach."""

    def attempt(self, base, a, b, y, ok):
        P = np.array([-6.2, y, 0])
        Q = P + RIGHT * base * 0.75
        bl = Line(P, Q, color=TEXT_COLOR, stroke_width=6)
        lb = MathTex(str(base), font_size=36, color=TEXT_COLOR).next_to(bl, DOWN, buff=0.12)
        s = 0.75
        t = ValueTracker(0)  # opening angle from flat (0 = lying on the base)

        def left():
            ang = t.get_value()
            return Line(P, P + s * a * np.array([np.cos(ang), np.sin(ang), 0]), color=PRIMARY, stroke_width=6)

        def right():
            ang = t.get_value()
            return Line(Q, Q + s * b * np.array([-np.cos(ang), np.sin(ang), 0]), color=SECONDARY, stroke_width=6)

        L, R = always_redraw(left), always_redraw(right)
        self.play(Create(bl), FadeIn(lb), Create(L), Create(R), run_time=0.8)
        if ok:
            # Opening where the two free ends meet: solve with the actual triangle
            c = base
            cosA = (a * a + c * c - b * b) / (2 * a * c)
            ang_a = np.arccos(cosA)
            apex = P + s * a * np.array([np.cos(ang_a), np.sin(ang_a), 0])
            self.play(t.animate.set_value(PI / 2), run_time=1.2)
            L.clear_updaters()
            R.clear_updaters()
            self.play(L.animate.put_start_and_end_on(P, apex), R.animate.put_start_and_end_on(Q, apex), run_time=1.2)
            self.play(Flash(apex, color=ACCENT))
        else:
            self.play(t.animate.set_value(PI / 2), run_time=1.4)
            self.play(t.animate.set_value(0.05), run_time=1.4)
            gap = Line(P + RIGHT * s * a, Q - RIGHT * s * b, color=HIGHLIGHT, stroke_width=10)
            self.play(Create(gap))
        return VGroup(bl, lb, L, R)

    def construct(self):
        self.attempt(6, 3, 4, 0.7, ok=True)
        t1 = MathTex(r"3 + 4 > 6", color=SECONDARY, font_size=TITLE_SIZE - 8).move_to(RIGHT * 3.6 + UP * 1.3)
        self.play(Write(t1))
        self.attempt(6, 2, 3, -2.4, ok=False)
        t2 = MathTex(r"2 + 3 < 6", color=HIGHLIGHT, font_size=TITLE_SIZE - 8).move_to(RIGHT * 3.6 + DOWN * 1.9)
        self.play(Write(t2))
        rule = MathTex(r"a + b > c", font_size=TITLE_SIZE, color=ACCENT).move_to(RIGHT * 3.6 + DOWN * 0.3)
        self.play(Write(rule))
        self.wait(2)
