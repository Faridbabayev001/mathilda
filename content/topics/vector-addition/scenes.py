from manim import *

from shared.style import *

A_ = np.array([3.0, 1.0, 0])
B_ = np.array([1.0, 2.2, 0])


def arrow(start, vec, color, width=6):
    return Arrow(start, start + vec, buff=0, color=color, stroke_width=width, max_tip_length_to_length_ratio=0.15)


class TriangleAndParallelogram(Scene):
    """Put b at the tip of a: the arrow from the start of a to the tip of b is a + b. Both orders give the same diagonal."""

    def construct(self):
        grid = NumberPlane(x_range=[-7.5, 7.5, 1], y_range=[-4.5, 4.5, 1],
                           background_line_style={"stroke_color": MUTED, "stroke_width": 1, "stroke_opacity": 0.35},
                           axis_config={"stroke_opacity": 0})
        self.add(grid)
        O = np.array([-3.0, -2.2, 0])

        a = arrow(O, A_, ACCENT)
        b = arrow(np.array([-6.5, 0.5, 0]), B_, PRIMARY)
        la = MathTex(r"\vec a", color=ACCENT, font_size=46).next_to(a.get_center(), DOWN, buff=0.2)
        lb = always_redraw(lambda: MathTex(r"\vec b", color=PRIMARY, font_size=46).next_to(b.get_center(), RIGHT, buff=0.2))
        self.play(GrowArrow(a), GrowArrow(b), Write(la), FadeIn(lb))

        # Triangle rule: move b to the tip of a
        self.play(b.animate.shift(O + A_ - b.get_start()), run_time=1.5)
        s = arrow(O, A_ + B_, SECONDARY, width=7)
        ls = MathTex(r"\vec a + \vec b", color=SECONDARY, font_size=46).move_to(s.get_center() + rotate_vector(normalize(A_ + B_), -PI / 2) * 0.55)
        self.play(GrowArrow(s), Write(ls))
        self.wait(0.6)

        # Parallelogram rule: the other order ends at the same point
        b2 = arrow(O, B_, PRIMARY).set_opacity(0.8)
        a2 = arrow(O + B_, A_, ACCENT).set_opacity(0.8)
        self.play(TransformFromCopy(b, b2), run_time=1)
        self.play(TransformFromCopy(a, a2), run_time=1)
        para = Polygon(O, O + A_, O + A_ + B_, O + B_, stroke_width=0, fill_color=SECONDARY, fill_opacity=0.15)
        self.play(FadeIn(para))

        law = VGroup(MathTex(r"\vec a + \vec b = \vec b + \vec a", font_size=BODY_SIZE + 4),
                     MathTex(r"\vec a - \vec b = \vec a + (-\vec b)", color=MUTED, font_size=BODY_SIZE))
        law.arrange(DOWN, buff=0.4, aligned_edge=LEFT).to_corner(UR, buff=0.5)
        law.add_background_rectangle(color=BG_COLOR, opacity=0.85, buff=0.15)
        self.play(FadeIn(law[0]), Write(law[1]))
        self.play(FadeIn(law[2]))
        self.wait(2)
