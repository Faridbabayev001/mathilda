from manim import *

from shared.style import *

PLACES = [16, 8, 4, 2, 1]


class BinaryLights(Scene):
    """Five lamps worth 16, 8, 4, 2, 1: counting up switches them like an odometer; 13 = 01101₂ = 8 + 4 + 1."""

    def construct(self):
        xs = [-4.4 + k * 2.2 for k in range(5)]
        y = 0.6
        lamps = VGroup(*[Circle(radius=0.7, color=MUTED, stroke_width=4, fill_color=BG_COLOR, fill_opacity=1).move_to([x, y, 0]) for x in xs])
        vals = VGroup(*[MathTex(str(p), color=MUTED, font_size=40).move_to([x, y - 1.3, 0]) for p, x in zip(PLACES, xs)])
        pows = VGroup(*[MathTex(rf"2^{{{4 - k}}}", color=MUTED, font_size=30).move_to([x, y + 1.15, 0]) for k, x in enumerate(xs)])
        self.play(FadeIn(lamps), FadeIn(vals), FadeIn(pows))

        bits = VGroup(*[MathTex("0", font_size=52).move_to([x, y, 0]) for x in xs])
        self.add(bits)

        def show(n):
            anims = []
            for k, p in enumerate(PLACES):
                on = bool(n & p)
                anims.append(lamps[k].animate.set_fill(ACCENT if on else BG_COLOR, 1).set_stroke(ACCENT if on else MUTED))
                anims.append(Transform(bits[k], MathTex("1" if on else "0", font_size=52, color=BG_COLOR if on else TEXT_COLOR).move_to([xs[k], y, 0])))
                anims.append(vals[k].animate.set_color(ACCENT if on else MUTED))
            return anims

        dec = MathTex("0", font_size=TITLE_SIZE + 10).move_to([0, 2.9, 0])
        self.add(dec)
        for n in range(1, 14):
            self.play(*show(n), Transform(dec, MathTex(str(n), font_size=TITLE_SIZE + 10).move_to([0, 2.9, 0])),
                      run_time=0.45 if n < 13 else 0.8)
            self.wait(0.15 if n < 13 else 0.5)

        res = MathTex("13", "=", r"8 + 4 + 1", "=", r"1101_2", font_size=TITLE_SIZE - 4).to_edge(DOWN, buff=0.6)
        res[2].set_color(ACCENT)
        res[4].set_color(ACCENT)
        self.play(Write(res))
        self.wait(1)
        other = MathTex(r"13 = 1\cdot 10 + 3 \cdot 1 = 13_{10}", color=MUTED, font_size=36).next_to(res, UP, buff=0.3)
        self.play(FadeIn(other))
        self.wait(2)
