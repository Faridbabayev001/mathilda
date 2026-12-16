from manim import *

from shared.style import *

# Four land masses: north bank N, south bank S, island I, east land E
POS = {"N": np.array([-3.2, 2.2, 0]), "S": np.array([-3.2, -2.6, 0]), "I": np.array([-3.2, -0.2, 0]), "E": np.array([0.4, -0.2, 0])}
# Seven bridges: two N–I, two S–I, one each N–E, S–E, I–E
BRIDGES = [("N", "I", 0.35), ("N", "I", -0.35), ("S", "I", 0.35), ("S", "I", -0.35), ("N", "E", 0.0), ("S", "E", 0.0), ("I", "E", 0.0)]
COLORS = {"N": PRIMARY, "S": SECONDARY, "I": ACCENT, "E": HIGHLIGHT}


class KonigsbergBridges(Scene):
    """The seven bridges of Königsberg become a graph; all four vertices have odd degree, so no walk crosses each bridge once."""

    def construct(self):
        # A rough map: river, two banks, an island and the eastern land
        water = Rectangle(width=6.8, height=3.6, stroke_width=0, fill_color=PRIMARY, fill_opacity=0.18).move_to([-1.6, -0.2, 0])
        north = Rectangle(width=6.8, height=1.2, stroke_width=0, fill_color=MUTED, fill_opacity=0.5).move_to([-1.6, 2.2, 0])
        south = Rectangle(width=6.8, height=1.2, stroke_width=0, fill_color=MUTED, fill_opacity=0.5).move_to([-1.6, -2.6, 0])
        island = Ellipse(width=2.0, height=1.1, stroke_width=0, fill_color=MUTED, fill_opacity=0.7).move_to(POS["I"])
        east = Ellipse(width=1.3, height=2.2, stroke_width=0, fill_color=MUTED, fill_opacity=0.7).move_to(POS["E"])
        land = VGroup(water, north, south, island, east)
        self.play(FadeIn(land))

        def bridge_line(a, b, bend):
            p, q = POS[a], POS[b]
            if bend == 0:
                return Line(p, q, color=TEXT_COLOR, stroke_width=5)
            return ArcBetweenPoints(p, q, angle=bend * 2, color=TEXT_COLOR, stroke_width=5)

        edges = VGroup(*[bridge_line(*b) for b in BRIDGES])
        self.play(LaggedStart(*[Create(e) for e in edges], lag_ratio=0.15), run_time=2)
        self.wait(0.4)

        # Strip the map away: only the graph remains
        verts = VGroup(*[Dot(POS[k], radius=0.18, color=COLORS[k]) for k in POS])
        self.play(FadeOut(land), FadeIn(verts), run_time=1.5)

        deg = {k: sum((a == k) + (b == k) for a, b, _ in BRIDGES) for k in POS}
        offs = {"N": UP, "S": DOWN, "I": LEFT, "E": RIGHT}
        labels = VGroup(*[MathTex(str(deg[k]), color=COLORS[k], font_size=44).next_to(POS[k], offs[k], buff=0.3) for k in POS])
        self.play(LaggedStart(*[Write(l) for l in labels], lag_ratio=0.2))

        side = VGroup(MathTex(r"\sum \deg v = 2|E|", font_size=40),
                      MathTex(r"5 + 3 + 3 + 3 = 14 = 2 \cdot 7", font_size=38),
                      MathTex(r"5,\ 3,\ 3,\ 3", color=HIGHLIGHT, font_size=44))
        side.arrange(DOWN, buff=0.45, aligned_edge=LEFT).to_edge(RIGHT, buff=0.6).shift(UP * 0.8)
        for s in side:
            self.play(Write(s), run_time=0.9)
        cross = Cross(VGroup(edges, verts), stroke_color=HIGHLIGHT, stroke_width=6).scale(0.6)
        self.play(Create(cross))
        self.wait(2)
