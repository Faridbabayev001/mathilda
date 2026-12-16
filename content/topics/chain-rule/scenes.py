from manim import *

from shared.style import *


def gear(r: float, color: str, teeth: int) -> VGroup:
    """A simple gear: a toothed outline, a hub and one spoke that shows the turning."""
    pts = []
    for i in range(teeth * 4):
        a = i * TAU / (teeth * 4)
        rr = r + 0.13 if i % 4 in (1, 2) else r - 0.05
        pts.append(rr * np.array([np.cos(a), np.sin(a), 0]))
    body = Polygon(*pts, color=color, stroke_width=3, fill_color=color, fill_opacity=0.25)
    spoke = Line(ORIGIN, RIGHT * (r - 0.15), color=color, stroke_width=6)
    hub = Dot(ORIGIN, color=color, radius=0.08)
    return VGroup(body, spoke, hub)


class Gears(Scene):
    """x turns gear 1; u turns 3 times faster, y turns 2 times faster than u: rates multiply, dy/dx = 3 · 2 = 6."""

    def construct(self):
        # Radii 2.1 : 0.7 : 0.35, so gear 2 turns 3 times faster than gear 1 and gear 3 twice as fast as gear 2
        r1, r2, r3 = 2.1, 0.7, 0.35
        c1 = np.array([-4.5, -0.9, 0])
        c2 = c1 + RIGHT * (r1 + r2 + 0.08)
        c3 = c2 + (r2 + r3 + 0.08) * np.array([np.cos(PI / 3), np.sin(PI / 3), 0])
        g1 = gear(r1, PRIMARY, 30).move_to(c1)
        g2 = gear(r2, SECONDARY, 10).move_to(c2)
        g3 = gear(r3, ACCENT, 5).move_to(c3)
        labs = VGroup(MathTex("x", color=PRIMARY, font_size=44).next_to(g1, DOWN, buff=0.2),
                      MathTex("u", color=SECONDARY, font_size=44).next_to(g2, DOWN, buff=0.2),
                      MathTex("y", color=ACCENT, font_size=44).next_to(g3, UP, buff=0.2))
        self.play(FadeIn(g1), FadeIn(g2), FadeIn(g3), Write(labs))

        w = 0.9  # angular speed of gear 1 (rad/s)
        g1.add_updater(lambda m, dt: m.rotate(-w * dt, about_point=c1))
        g2.add_updater(lambda m, dt: m.rotate(3 * w * dt, about_point=c2))
        g3.add_updater(lambda m, dt: m.rotate(-6 * w * dt, about_point=c3))
        self.wait(2.5)

        rates = VGroup(MathTex(r"\frac{du}{dx} = 3", color=SECONDARY, font_size=BODY_SIZE + 4),
                       MathTex(r"\frac{dy}{du} = 2", color=ACCENT, font_size=BODY_SIZE + 4),
                       MathTex(r"\frac{dy}{dx}", "=", r"\frac{dy}{du}", r"\cdot", r"\frac{du}{dx}", "=", "6", font_size=BODY_SIZE + 4))
        rates[2][2].set_color(ACCENT)
        rates[2][4].set_color(SECONDARY)
        rates.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 3.3 + UP * 0.6)
        self.play(Write(rates[0]))
        self.wait(1)
        self.play(Write(rates[1]))
        self.wait(1)
        self.play(Write(rates[2]))
        self.wait(1)
        ex = MathTex(r"\left(\sin x^2\right)' = \cos x^2 \cdot 2x", color=MUTED, font_size=BODY_SIZE).next_to(rates, DOWN, buff=0.7).align_to(rates, LEFT)
        self.play(FadeIn(ex))
        self.wait(3)
        for g in (g1, g2, g3):
            g.clear_updaters()
