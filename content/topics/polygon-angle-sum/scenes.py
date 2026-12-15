from manim import *

from shared.style import *

COLS = [PRIMARY, SECONDARY, ACCENT, HIGHLIGHT]


class SplitIntoTriangles(Scene):
    """Diagonals from one vertex split an n-gon into n − 2 triangles, each worth 180°."""

    def ngon(self, n, center, r):
        return [center + r * np.array([np.cos(PI / 2 + TAU * k / n), np.sin(PI / 2 + TAU * k / n), 0]) for k in range(n)]

    def construct(self):
        formula = None
        prev = None
        for n in (4, 5, 6):
            pts = self.ngon(n, LEFT * 2.6 + DOWN * 0.2, 2.8)
            poly = Polygon(*pts, color=TEXT_COLOR, stroke_width=5)
            tris = VGroup(*[Polygon(pts[0], pts[k], pts[k + 1], stroke_width=0, fill_color=COLS[(k - 1) % 4], fill_opacity=0.65)
                            for k in range(1, n - 1)])
            diags = VGroup(*[Line(pts[0], pts[k], color=TEXT_COLOR, stroke_width=3) for k in range(2, n - 1)])
            eq = MathTex(rf"{n - 2} \cdot 180^\circ = {(n - 2) * 180}^\circ", font_size=48)
            nlab = MathTex(rf"n = {n}", font_size=48, color=ACCENT)
            col = VGroup(nlab, eq).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(RIGHT * 3.8 + UP * 1.6)
            if prev is None:
                self.play(Create(poly), FadeIn(nlab))
            else:
                self.play(ReplacementTransform(prev[0], poly), FadeOut(prev[1]), FadeOut(prev[2]), FadeOut(prev[3]), FadeIn(nlab))
            self.play(Create(diags), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(t) for t in tris], lag_ratio=0.3), Write(eq))
            self.wait(0.6)
            prev = (poly, VGroup(diags, tris), eq, nlab)
        formula = MathTex(r"(n - 2) \cdot 180^\circ", font_size=TITLE_SIZE, color=PRIMARY).move_to(RIGHT * 3.8 + DOWN * 1.2)
        self.play(Write(formula))
        self.wait(2)
