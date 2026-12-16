from manim import *

from shared.style import *

O = np.array([-6.3, -3.0, 0])  # vertex of the angle α


def frac(n: int, d: int, cn: str, cd: str) -> MathTex:
    """\\frac{n}{d} with a coloured numerator and denominator."""
    f = MathTex(rf"\frac{{{n}}}{{{d}}}", font_size=BODY_SIZE + 4)
    k = len(str(n))
    f[0][:k].set_color(cn)
    f[0][k + 1:].set_color(cd)
    return f


def triangle(k: int, u: float = 0.4) -> VGroup:
    """The 3-4-5 triangle scaled by k: opposite side (red), adjacent side (green), hypotenuse (blue)."""
    B = O + RIGHT * 4 * k * u
    C = B + UP * 3 * k * u
    adj = Line(O, B, color=SECONDARY, stroke_width=6)
    opp = Line(B, C, color=HIGHLIGHT, stroke_width=6)
    hyp = Line(O, C, color=PRIMARY, stroke_width=6)
    fill = Polygon(O, B, C, stroke_width=0, fill_color=PRIMARY, fill_opacity=0.12)
    s = 0.25
    corner = VMobject(color=TEXT_COLOR, stroke_width=3).set_points_as_corners([B + LEFT * s, B + LEFT * s + UP * s, B + UP * s])
    alpha_arc = Arc(radius=0.75, start_angle=0, angle=np.arctan2(3, 4), arc_center=O, color=ACCENT, stroke_width=5)
    alpha = MathTex(r"\alpha", color=ACCENT, font_size=40).move_to(O + 1.1 * np.array([np.cos(0.32), np.sin(0.32), 0]))
    labs = VGroup(MathTex(str(4 * k), color=SECONDARY, font_size=36).next_to(adj, DOWN, buff=0.15),
                  MathTex(str(3 * k), color=HIGHLIGHT, font_size=36).next_to(opp, RIGHT, buff=0.15),
                  MathTex(str(5 * k), color=PRIMARY, font_size=36).move_to(hyp.get_center() + np.array([-0.3, 0.4, 0])))
    return VGroup(fill, adj, opp, hyp, corner, alpha_arc, alpha, labs)


class RatiosStayFixed(Scene):
    """The triangle grows, its sides change, but the ratios of its sides stay the same."""

    def construct(self):
        tri = triangle(1)
        self.play(Create(tri[:4]), run_time=1.5)
        self.play(FadeIn(tri[4:]))

        rows = [(r"\sin\alpha", 3, 5, HIGHLIGHT, PRIMARY, "0{,}6"),
                (r"\cos\alpha", 4, 5, SECONDARY, PRIMARY, "0{,}8"),
                (r"\frac{\sin\alpha}{\cos\alpha}", 3, 4, HIGHLIGHT, SECONDARY, "0{,}75")]
        left, fracs, right = VGroup(), VGroup(), VGroup()
        for name, n, d, cn, cd, val in rows:
            left.add(MathTex(name, "=", font_size=BODY_SIZE + 4))
            fracs.add(frac(n, d, cn, cd))
            right.add(MathTex("=", val, font_size=BODY_SIZE + 4))
        table = VGroup()
        for l, f, r in zip(left, fracs, right):
            table.add(VGroup(l, f, r).arrange(RIGHT, buff=0.2))
        table.arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 0.3)
        for row in table:
            self.play(Write(row[0]), Write(row[1]), run_time=0.8)
            self.play(Write(row[2]), run_time=0.6)
        self.wait(0.5)

        # Scale the triangle: the fractions change, the decimals do not
        for k in (2, 3):
            new = triangle(k)
            new_fracs = VGroup(*[frac(n * k, d * k, cn, cd).move_to(f) for (_, n, d, cn, cd, _), f in zip(rows, fracs)])
            self.play(Transform(tri, new), *[Transform(f, nf) for f, nf in zip(fracs, new_fracs)], run_time=1.6)
            self.play(*[Indicate(r[2][1], color=ACCENT) for r in table], run_time=0.9)
            self.wait(0.4)
        self.wait(2)
