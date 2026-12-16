from manim import *

from shared.style import *


def make_plane(xr, yr, unit, **kw):
    return ComplexPlane(
        x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1],
        x_length=(xr[1] - xr[0]) * unit, y_length=(yr[1] - yr[0]) * unit,
        background_line_style={"stroke_color": MUTED, "stroke_width": 1, "stroke_opacity": 0.35},
        axis_config={"stroke_color": TEXT_COLOR, "stroke_width": 2},
        **kw,
    )


class TurnByI(Scene):
    """Multiplying by i turns 2 + i by 90 degrees four times; then the whole grid with a shape turns."""

    def construct(self):
        plane = make_plane((-3, 3), (-3, 3), 1.1).shift(LEFT * 3.1)
        o = plane.n2p(0)
        self.play(Create(plane))

        z = 2 + 1j
        arrow = Arrow(o, plane.n2p(z), buff=0, color=ACCENT, stroke_width=6)
        dot = Dot(plane.n2p(z), color=ACCENT, radius=0.09)
        self.play(GrowArrow(arrow), FadeIn(dot))

        col = VGroup(
            MathTex(r"z = 2 + i", font_size=40, color=ACCENT),
            MathTex(r"iz = -1 + 2i", font_size=40),
            MathTex(r"i^2 z = -2 - i", font_size=40),
            MathTex(r"i^3 z = 1 - 2i", font_size=40),
            MathTex(r"i^4 z = 2 + i", font_size=40),
        ).arrange(DOWN, buff=0.32, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 0.9)
        self.play(Write(col[0]))

        ghosts = VGroup(dot.copy().set_opacity(0.5))
        w = z
        for k in range(1, 5):
            w = w * 1j
            arc = Arc(radius=abs(z) * plane.x_axis.get_unit_size(), start_angle=np.angle(w / 1j), angle=PI / 2,
                      arc_center=o, color=HIGHLIGHT, stroke_width=3)
            self.play(Rotate(arrow, PI / 2, about_point=o), Rotate(dot, PI / 2, about_point=o), Create(arc),
                      Write(col[k]), run_time=0.9)
            if k < 4:
                g = Dot(plane.n2p(w), color=HIGHLIGHT, radius=0.08)
                ghosts.add(g)
                self.add(g)
        self.wait(0.4)

        rule = MathTex(r"i(a + bi) = -b + ai", font_size=42, color=HIGHLIGHT).next_to(col, DOWN, buff=0.5)
        self.play(Write(rule))
        self.wait(0.4)

        # the whole plane turns
        self.play(*[FadeOut(m) for m in self.mobjects if m is not plane and m is not rule])
        grid = make_plane((-3, 3), (-3, 3), 1.1, faded_line_ratio=1).shift(LEFT * 3.1)
        grid.background_lines.set_stroke(PRIMARY, 1.5, 0.6)
        grid.axes.set_stroke(PRIMARY, 3, 0.9)
        house = Polygon(*[plane.n2p(c) for c in (0.5 + 0.5j, 2 + 0.5j, 2 + 1.5j, 1.25 + 2.2j, 0.5 + 1.5j)],
                        color=ACCENT, fill_opacity=0.5, stroke_width=4)
        mul = MathTex(r"\times\, i", font_size=60, color=HIGHLIGHT).move_to(RIGHT * 3.6 + UP * 2.4)
        self.play(FadeIn(grid), FadeIn(house), Write(mul))
        rot = [[0, -1], [1, 0]]
        for _ in range(2):
            self.play(ApplyMatrix(rot, VGroup(grid, house), about_point=o), run_time=1.5)
            self.wait(0.3)
        minus = MathTex(r"\times\, i^2 = \times(-1)", font_size=44, color=HIGHLIGHT).next_to(mul, DOWN, buff=0.4)
        self.play(Write(minus))
        self.wait(1.5)
