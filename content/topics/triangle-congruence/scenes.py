from manim import *

from shared.style import *


def marks(P, Q, n, color):
    """n small ticks across the middle of segment PQ (equal-side marks)."""
    mid, d = (P + Q) / 2, (Q - P) / np.linalg.norm(Q - P)
    nrm = np.array([-d[1], d[0], 0])
    return VGroup(*[Line(mid + (k - (n - 1) / 2) * 0.12 * d - 0.15 * nrm, mid + (k - (n - 1) / 2) * 0.12 * d + 0.15 * nrm,
                         color=color, stroke_width=4) for k in range(n)])


class MoveOntoOther(Scene):
    """Two triangles with equal sides (SSS): one is moved, turned and flipped onto the other and covers it exactly."""

    def construct(self):
        A, B, C = np.array([-6.0, -1.6, 0]), np.array([-2.4, -1.6, 0]), np.array([-4.9, 1.4, 0])
        t1 = Polygon(A, B, C, color=PRIMARY, fill_opacity=0.35, stroke_width=5)
        # The second one: rotated by 150° and mirrored, placed on the right
        M = np.array([[-1, 0, 0], [0, 1, 0], [0, 0, 1]])  # mirror
        R = rotation_matrix(25 * DEGREES, OUT)
        pts = [R @ (M @ (P - A)) + np.array([4.6, -1.8, 0]) for P in (A, B, C)]
        t2 = Polygon(*pts, color=SECONDARY, fill_opacity=0.35, stroke_width=5)
        m1 = VGroup(marks(A, B, 1, TEXT_COLOR), marks(B, C, 2, TEXT_COLOR), marks(C, A, 3, TEXT_COLOR))
        m2 = VGroup(marks(pts[0], pts[1], 1, TEXT_COLOR), marks(pts[1], pts[2], 2, TEXT_COLOR), marks(pts[2], pts[0], 3, TEXT_COLOR))
        self.play(Create(t1), Create(t2))
        self.play(LaggedStart(*[Create(m) for m in (*m1, *m2)], lag_ratio=0.15))
        self.wait(0.5)

        moving = VGroup(t1.copy().set_fill(PRIMARY, 0.6), m1.copy())
        self.add(moving)
        # translate so A lands on A'
        self.play(moving.animate.shift(pts[0] - A), run_time=1.3)
        # flip over the vertical line through A'
        self.play(moving.animate.apply_matrix(M, about_point=pts[0]), run_time=1.3)
        # rotate about A'
        self.play(Rotate(moving, 25 * DEGREES, about_point=pts[0]), run_time=1.3)
        self.play(Indicate(t2, color=ACCENT, scale_factor=1.05))
        res = MathTex(r"\triangle ABC = \triangle A'B'C'", font_size=TITLE_SIZE - 8).to_edge(UP, buff=0.7)
        self.play(Write(res))
        self.wait(2)
