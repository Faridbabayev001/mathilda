from manim import *

from shared.style import *


def make_plane(xr, yr, unit):
    return ComplexPlane(
        x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1],
        x_length=(xr[1] - xr[0]) * unit, y_length=(yr[1] - yr[0]) * unit,
        background_line_style={"stroke_color": MUTED, "stroke_width": 1, "stroke_opacity": 0.35},
        axis_config={"stroke_color": TEXT_COLOR, "stroke_width": 2},
    )


class PointInPlane(Scene):
    """z = 3 + 2i is the point (3, 2); its length is sqrt(13) and its conjugate is the mirror image."""

    def construct(self):
        plane = make_plane((-3, 4), (-3, 3), 1.1).shift(LEFT * 2.9 + DOWN * 0.1)
        labels = VGroup(
            *[MathTex(str(k), font_size=28, color=MUTED).next_to(plane.n2p(k), DOWN, buff=0.12) for k in (1, 2, 3)],
            *[MathTex(f"{k}i" if k != 1 else "i", font_size=28, color=MUTED).next_to(plane.n2p(k * 1j), LEFT, buff=0.12)
              for k in (1, 2)],
        )
        self.play(Create(plane), FadeIn(labels))

        z = 3 + 2j
        p = plane.n2p(z)
        hx = DashedLine(plane.n2p(3), p, color=PRIMARY, stroke_width=3)
        hy = DashedLine(plane.n2p(2j), p, color=SECONDARY, stroke_width=3)
        re = Line(plane.n2p(0), plane.n2p(3), color=PRIMARY, stroke_width=7)
        im = Line(plane.n2p(0), plane.n2p(2j), color=SECONDARY, stroke_width=7)

        f = MathTex("z", "=", "3", "+", "2", "i", font_size=52).move_to(RIGHT * 3.9 + UP * 2.5)
        f[2].set_color(PRIMARY)
        f[4].set_color(SECONDARY)
        f[5].set_color(SECONDARY)
        self.play(Write(f))
        self.play(Create(re), Indicate(f[2], color=PRIMARY))
        self.play(Create(im), Indicate(f[4:], color=SECONDARY))
        dot = Dot(p, color=ACCENT, radius=0.11)
        self.play(Create(hx), Create(hy), FadeIn(dot, scale=2))
        zl = MathTex("3+2i", font_size=36, color=ACCENT).next_to(p, UR, buff=0.1)
        pair = MathTex("(3,\\ 2)", font_size=44, color=ACCENT).next_to(f, DOWN, buff=0.45)
        self.play(Write(zl), Write(pair))
        self.wait(0.5)

        # modulus
        arrow = Arrow(plane.n2p(0), p, buff=0, color=ACCENT, stroke_width=6)
        self.play(GrowArrow(arrow))
        mod = MathTex(r"|z| = \sqrt{3^2 + 2^2} = \sqrt{13}", font_size=42).next_to(pair, DOWN, buff=0.45)
        self.play(Write(mod))
        self.wait(0.6)

        # conjugate
        q = plane.n2p(z.conjugate())
        mirror = arrow.copy().set_color(HIGHLIGHT)
        cdot = Dot(q, color=HIGHLIGHT, radius=0.11)
        cl = MathTex("3-2i", font_size=36, color=HIGHLIGHT).next_to(q, DR, buff=0.1)
        conj = MathTex(r"\bar z = 3 - 2i", font_size=44, color=HIGHLIGHT).next_to(mod, DOWN, buff=0.45)
        self.play(Transform(mirror, Arrow(plane.n2p(0), q, buff=0, color=HIGHLIGHT, stroke_width=6)),
                  FadeIn(cdot), Write(cl), Write(conj), run_time=1.5)
        self.wait(0.5)

        # more points
        others = [(-2 + 1j, "-2+i"), (-1 - 2j, "-1-2i"), (2, "2")]
        grp = VGroup()
        for w, t in others:
            d = Dot(plane.n2p(w), color=PRIMARY, radius=0.09)
            lab = MathTex(t, font_size=32, color=PRIMARY).next_to(d, UL if w.real < 0 else UP, buff=0.1) \
                if isinstance(w, complex) else MathTex(t, font_size=32, color=PRIMARY).next_to(d, UR, buff=0.1)
            grp.add(d, lab)
        self.play(LaggedStart(*[FadeIn(m) for m in grp], lag_ratio=0.15), run_time=1.5)
        self.wait(1.5)
