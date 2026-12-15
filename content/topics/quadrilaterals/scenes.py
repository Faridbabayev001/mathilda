from manim import *

from shared.style import *

SHAPES = [
    ("square", [(-1.5, -1.5), (1.5, -1.5), (1.5, 1.5), (-1.5, 1.5)], PRIMARY),
    ("rectangle", [(-2.2, -1.2), (2.2, -1.2), (2.2, 1.2), (-2.2, 1.2)], SECONDARY),
    ("parallelogram", [(-2.6, -1.2), (1.6, -1.2), (2.6, 1.2), (-1.6, 1.2)], ACCENT),
    ("rhombus", [(0, -1.9), (1.4, 0), (0, 1.9), (-1.4, 0)], HIGHLIGHT),
    ("trapezoid", [(-2.4, -1.2), (2.4, -1.2), (1.1, 1.2), (-1.1, 1.2)], PRIMARY),
]
PROPS = {
    "square": [r"a = b", r"90^\circ", r"\parallel\;\parallel"],
    "rectangle": [r"90^\circ", r"\parallel\;\parallel"],
    "parallelogram": [r"\parallel\;\parallel"],
    "rhombus": [r"a = b", r"\parallel\;\parallel"],
    "trapezoid": [r"\parallel"],
}


class Family(Scene):
    """A square morphs into a rectangle, a parallelogram, a rhombus and a trapezoid; their symbols update."""

    def construct(self):
        shift = LEFT * 2.6
        shapes = [Polygon(*[np.array([x, y, 0]) for x, y in pts], color=c, stroke_width=6, fill_color=c, fill_opacity=0.35).shift(shift)
                  for _, pts, c in SHAPES]
        cur = shapes[0]
        self.play(Create(cur), cur.animate.set_fill(SHAPES[0][2], 0.35))
        props = self.props_for(SHAPES[0][0], SHAPES[0][2])
        self.play(FadeIn(props))
        for (name, _, c), shp in zip(SHAPES[1:], shapes[1:]):
            new_props = self.props_for(name, c)
            self.play(Transform(cur, shp), FadeOut(props), FadeIn(new_props), run_time=1.6)
            props = new_props
            self.wait(0.8)
        self.wait(1.5)

    def props_for(self, name, color):
        g = VGroup(*[MathTex(t, color=color, font_size=48) for t in PROPS[name]]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        return g.move_to(RIGHT * 4.2)
