from manim import *

from shared.style import *

X, H = 2.6, 1.2  # length of x and of 3 (half of 6)


def rect(o, x0, y0, w, h, color, opacity=0.6):
    return Rectangle(width=w, height=h, stroke_width=3, color=TEXT_COLOR, fill_color=color, fill_opacity=opacity) \
        .move_to(o + RIGHT * (x0 + w / 2) + UP * (y0 + h / 2))


class MissingCorner(Scene):
    """x² + 6x: split 6x into two strips of 3x; the gap in the corner is 3² = 9, so x² + 6x = (x + 3)² − 9."""

    def construct(self):
        o = LEFT * 5.6 + DOWN * 2.2
        sq = rect(o, 0, 0, X, X, PRIMARY)
        strip = Rectangle(width=2 * H, height=X, stroke_width=3, color=TEXT_COLOR, fill_color=SECONDARY, fill_opacity=0.6)
        strip.next_to(sq, RIGHT, buff=0.8)
        lx = MathTex("x^2", color=BG_COLOR, font_size=48).move_to(sq)
        l6 = MathTex("6x", color=BG_COLOR, font_size=48).move_to(strip)
        top = MathTex("x^2", "+", "6x", font_size=TITLE_SIZE).to_corner(UR, buff=0.7)
        top[0].set_color(PRIMARY)
        top[2].set_color(SECONDARY)
        self.play(FadeIn(sq), Write(lx), FadeIn(strip), Write(l6), Write(top))
        self.wait(0.5)

        # Halve the 6x strip and put one half on the right, the other on top
        right = rect(o, X, 0, H, X, SECONDARY)
        up = rect(o, 0, X, X, H, SECONDARY)
        halves = VGroup(strip.copy().stretch(0.5, 0).align_to(strip, LEFT), strip.copy().stretch(0.5, 0).align_to(strip, RIGHT))
        self.remove(strip, l6)
        self.add(halves)
        self.play(halves[0].animate.move_to(right), run_time=1)
        self.play(Rotate(halves[1], PI / 2), run_time=0.6)
        self.play(halves[1].animate.move_to(up), run_time=1)
        lr = MathTex("3x", color=BG_COLOR, font_size=40).move_to(right)
        lu = MathTex("3x", color=BG_COLOR, font_size=40).move_to(up)
        self.play(Write(lr), Write(lu))

        # The missing corner
        corner = rect(o, X, X, H, H, ACCENT, 0)
        corner.set_stroke(ACCENT, 3)
        dashed = DashedVMobject(corner, num_dashes=24)
        self.play(Create(dashed))
        self.play(corner.animate.set_fill(ACCENT, 0.8), FadeOut(dashed))
        l9 = MathTex("9", color=BG_COLOR, font_size=44).move_to(corner)
        self.play(Write(l9))
        bw = Brace(VGroup(sq, right), DOWN, color=TEXT_COLOR)
        w = MathTex("x + 3", font_size=44).next_to(bw, DOWN, buff=0.1)
        self.play(GrowFromCenter(bw), Write(w))

        result = MathTex("x^2", "+", "6x", "=", "(x+3)^2", "-", "9", font_size=TITLE_SIZE - 4)
        result[0].set_color(PRIMARY)
        result[2].set_color(SECONDARY)
        result[6].set_color(ACCENT)
        result.to_corner(UR, buff=0.7)
        self.play(TransformMatchingTex(top, result))

        solve = VGroup(
            MathTex("x^2 + 6x = 16", font_size=44),
            MathTex("(x+3)^2 = 25", font_size=44),
            MathTex(r"x + 3 = \pm 5", font_size=44),
            MathTex(r"x = 2,\; x = -8", font_size=44, color=ACCENT),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(result, DOWN, buff=0.7).align_to(result, LEFT)
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.2) for s in solve], lag_ratio=0.5), run_time=2.5)
        self.wait(2)
