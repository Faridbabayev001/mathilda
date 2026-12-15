from manim import *

from shared.style import *


def ray(line, start, direction, color, closed):
    """A shaded ray on the number line from start towards +1 or −1."""
    end = line.x_range[1] if direction > 0 else line.x_range[0]
    band = Line(line.n2p(start), line.n2p(end), color=color, stroke_width=10).set_opacity(0.8)
    tip = Arrow(line.n2p(end - 0.6 * direction), line.n2p(end + 0.3 * direction), buff=0, color=color,
                stroke_width=10, max_tip_length_to_length_ratio=0.5)
    dot = Dot(line.n2p(start), radius=0.13, color=color) if closed else \
        Circle(radius=0.13, color=color, stroke_width=4, fill_color=BG_COLOR, fill_opacity=1).move_to(line.n2p(start))
    return VGroup(band, tip, dot)


class ShadedRay(Scene):
    """2x − 1 > 5 gives x > 3; dividing by a negative flips the sign: −2x < 6 gives x > −3."""

    def construct(self):
        line = NumberLine(x_range=[-5, 7, 1], length=12, include_numbers=True, font_size=28, color=TEXT_COLOR)
        line.shift(DOWN * 1.8)
        self.play(Create(line))

        steps = VGroup(MathTex("2x - 1", ">", "5"), MathTex("2x", ">", "6"), MathTex("x", ">", "3"))
        for s in steps:
            s.set_font_size(56)
            s[1].set_color(ACCENT)
        steps.arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_corner(UL, buff=0.6).shift(RIGHT * 0.6)
        self.play(Write(steps[0]))
        for a, b in zip(steps[:-1], steps[1:]):
            self.play(TransformFromCopy(a, b), run_time=0.8)
        r = ray(line, 3, +1, SECONDARY, closed=False)
        self.play(TransformFromCopy(steps[2], r[2]), Create(r[0]), GrowArrow(r[1]))

        checks = VGroup()
        for v, ok in ((5, True), (1, False), (3, False)):
            mark = MathTex(r"\checkmark" if ok else r"\times", color=SECONDARY if ok else HIGHLIGHT, font_size=48)
            mark.next_to(line.n2p(v), UP, buff=0.35)
            checks.add(mark)
            self.play(FadeIn(mark, shift=DOWN * 0.2), run_time=0.5)
        self.wait(0.8)
        self.play(FadeOut(checks), FadeOut(r))

        # Dividing by a negative number flips the sign
        flip = VGroup(MathTex("-2x", "<", "6"), MathTex("x", ">", "-3"))
        for s in flip:
            s.set_font_size(56)
            s[1].set_color(HIGHLIGHT)
        flip.arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_corner(UR, buff=0.6).shift(LEFT * 2.2)
        div = MathTex(r":\,(-2)", color=HIGHLIGHT, font_size=40).next_to(flip[0], RIGHT, buff=0.4)
        self.play(Write(flip[0]))
        self.play(FadeIn(div))
        self.play(TransformFromCopy(flip[0], flip[1]), run_time=1)
        self.play(Indicate(flip[1][1], color=HIGHLIGHT, scale_factor=1.6))
        r2 = ray(line, -3, +1, PRIMARY, closed=False)
        self.play(Create(r2[0]), GrowArrow(r2[1]), FadeIn(r2[2]))
        self.wait(2)
