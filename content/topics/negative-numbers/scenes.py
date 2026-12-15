from manim import *

from shared.style import *


class BelowZero(Scene):
    """The number line mirrored to the left of zero; 2 − 5 = −3; −5 < −2."""

    def construct(self):
        full = NumberLine(x_range=[-6, 6, 1], length=12, color=TEXT_COLOR).shift(DOWN * 0.3)
        right = Line(full.n2p(0), full.n2p(6), color=TEXT_COLOR, stroke_width=full.stroke_width)
        pos = VGroup(*[MathTex(str(k), font_size=32, color=PRIMARY).next_to(full.n2p(k), DOWN) for k in range(0, 7)])
        ticks_r = VGroup(*[Line(full.n2p(k) + UP * 0.1, full.n2p(k) + DOWN * 0.1, color=TEXT_COLOR) for k in range(0, 7)])
        self.play(Create(right), FadeIn(ticks_r), FadeIn(pos))
        self.wait(0.3)

        # Extend to the left and mirror the numbers
        ticks_l = VGroup(*[Line(full.n2p(-k) + UP * 0.1, full.n2p(-k) + DOWN * 0.1, color=TEXT_COLOR) for k in range(1, 7)])
        left = Line(full.n2p(0), full.n2p(-6), color=TEXT_COLOR, stroke_width=full.stroke_width)
        self.play(Create(left), FadeIn(ticks_l))
        neg = VGroup(*[MathTex(f"-{k}", font_size=32, color=HIGHLIGHT).next_to(full.n2p(-k), DOWN) for k in range(1, 7)])
        mirror = DashedLine(full.n2p(0) + UP * 1.5, full.n2p(0) + DOWN * 1.2, color=MUTED)
        self.play(Create(mirror))
        self.play(*[TransformFromCopy(pos[k], neg[k - 1], path_arc=PI / 2) for k in range(1, 7)], run_time=1.6)
        self.play(FadeOut(mirror))

        # 2 − 5 = −3
        dot = Dot(full.n2p(2), radius=0.12, color=ACCENT)
        f = colored_tex("2", "-", "5", "=", "-3", colors={0: PRIMARY, 2: SECONDARY, 4: HIGHLIGHT}, size=TITLE_SIZE).to_edge(UP, buff=0.7)
        self.play(FadeIn(dot, scale=2), Write(f[:3]))
        arcs = VGroup()
        for i in range(5):
            arc = ArcBetweenPoints(full.n2p(2 - i), full.n2p(1 - i), angle=PI / 2, color=SECONDARY, stroke_width=4)
            self.play(Create(arc), MoveAlongPath(dot, arc), run_time=0.45)
            arcs.add(arc)
        self.play(Write(f[3:]), Indicate(dot, color=HIGHLIGHT))
        self.wait(0.8)

        # −5 < −2: further left is smaller
        self.play(FadeOut(arcs), FadeOut(dot), FadeOut(f))
        a = Dot(full.n2p(-5), radius=0.12, color=HIGHLIGHT)
        b = Dot(full.n2p(-2), radius=0.12, color=ACCENT)
        cmp = colored_tex("-5", "<", "-2", colors={0: HIGHLIGHT, 2: ACCENT}, size=TITLE_SIZE).to_edge(UP, buff=0.7)
        arrow = Arrow(full.n2p(2) + DOWN * 1.4, full.n2p(-4) + DOWN * 1.4, color=MUTED, buff=0)
        self.play(FadeIn(a, scale=2), FadeIn(b, scale=2), Write(cmp))
        self.play(GrowArrow(arrow))
        self.wait(2)
