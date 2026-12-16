from manim import *

from shared.style import *


def make_plane(xr, yr, unit):
    return ComplexPlane(
        x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1],
        x_length=(xr[1] - xr[0]) * unit, y_length=(yr[1] - yr[0]) * unit,
        background_line_style={"stroke_color": MUTED, "stroke_width": 1, "stroke_opacity": 0.35},
        axis_config={"stroke_color": TEXT_COLOR, "stroke_width": 2},
    )


def polar(r, deg):
    return r * np.exp(1j * np.deg2rad(deg))


class AnglesAdd(Scene):
    """z1 = 2 at 30 degrees, z2 = 1,5 at 45 degrees: the product turns by 45 more and stretches 1,5 times."""

    def construct(self):
        plane = make_plane((-1, 3.5), (-0.5, 3.5), 1.5).shift(LEFT * 3.2 + DOWN * 0.1)
        o = plane.n2p(0)
        u = plane.x_axis.get_unit_size()
        self.play(Create(plane))

        gen = MathTex(r"z = r(\cos\varphi + i\sin\varphi)", font_size=40).move_to(RIGHT * 3.6 + UP * 3.0)
        self.play(Write(gen))

        z1, z2 = polar(2, 30), polar(1.5, 45)
        a1 = Arrow(o, plane.n2p(z1), buff=0, color=PRIMARY, stroke_width=6)
        arc1 = Arc(radius=0.8, start_angle=0, angle=np.deg2rad(30), arc_center=o, color=PRIMARY, stroke_width=4)
        t1 = MathTex(r"30^\circ", font_size=28, color=PRIMARY).move_to(o + 1.15 * np.array([np.cos(0.26), np.sin(0.26), 0]))
        r1 = MathTex("2", font_size=32, color=PRIMARY).next_to(a1.get_center(), DR, buff=0.08)
        f1 = MathTex(r"z_1 = 2(\cos 30^\circ + i\sin 30^\circ)", font_size=36, color=PRIMARY)
        self.play(GrowArrow(a1), Create(arc1), Write(t1), Write(r1))

        a2 = Arrow(o, plane.n2p(z2), buff=0, color=SECONDARY, stroke_width=6)
        f2 = MathTex(r"z_2 = 1{,}5(\cos 45^\circ + i\sin 45^\circ)", font_size=36, color=SECONDARY)
        VGroup(f1, f2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(gen, DOWN, buff=0.5)
        self.play(Write(f1))
        arc2 = Arc(radius=0.55, start_angle=0, angle=np.deg2rad(45), arc_center=o, color=SECONDARY, stroke_width=4)
        r2 = MathTex("1{,}5", font_size=30, color=SECONDARY).next_to(a2.get_center(), UL, buff=0.05)
        self.play(GrowArrow(a2), Create(arc2), Write(r2), Write(f2))
        self.wait(0.5)

        # multiply: turn z1 by 45 degrees ...
        prod = a1.copy().set_color(ACCENT)
        self.play(FadeOut(a2), FadeOut(arc2), FadeOut(r2))
        arc_add = Arc(radius=1.0, start_angle=np.deg2rad(30), angle=np.deg2rad(45), arc_center=o,
                      color=SECONDARY, stroke_width=5)
        self.play(Rotate(prod, np.deg2rad(45), about_point=o), Create(arc_add), run_time=1.5)
        ang = MathTex(r"30^\circ + 45^\circ = 75^\circ", font_size=38).next_to(f2, DOWN, buff=0.5).align_to(f2, LEFT)
        self.play(Write(ang))
        # ... then stretch 1,5 times
        target = Arrow(o, plane.n2p(polar(3, 75)), buff=0, color=ACCENT, stroke_width=7)
        self.play(Transform(prod, target), run_time=1.5)
        rr = MathTex(r"2 \cdot 1{,}5 = 3", font_size=38).next_to(ang, DOWN, buff=0.3).align_to(ang, LEFT)
        r3 = MathTex("3", font_size=34, color=ACCENT).next_to(target.get_center(), LEFT, buff=0.15)
        self.play(Write(rr), Write(r3))
        res = MathTex(r"z_1 z_2 = 3(\cos 75^\circ + i\sin 75^\circ)", font_size=38, color=ACCENT)
        res.next_to(rr, DOWN, buff=0.5).align_to(rr, LEFT)
        self.play(Write(res))
        self.play(Circumscribe(res, color=ACCENT))
        self.wait(1.5)
