from manim import *

from shared.style import *

N = 16


class SectorsToRectangle(Scene):
    """A circle cut into 16 sectors, laid alternately up and down: almost a rectangle πr × r."""

    def construct(self):
        r = 1.6
        C = LEFT * 4.2 + UP * 0.8
        ang = TAU / N
        secs = VGroup(*[Sector(radius=r, start_angle=k * ang, angle=ang, arc_center=C,
                               fill_color=PRIMARY if k % 2 == 0 else SECONDARY, fill_opacity=0.85, stroke_color=BG_COLOR, stroke_width=2)
                        for k in range(N)])
        self.play(FadeIn(secs))
        rl = Line(C, C + RIGHT * r, color=ACCENT, stroke_width=4)
        rlab = MathTex("r", color=ACCENT, font_size=40).next_to(rl, UP, buff=0.05)
        self.play(Create(rl), Write(rlab))
        self.wait(0.4)
        self.play(FadeOut(rl), FadeOut(rlab))

        # Lay the sectors in a row: even ones point up, odd ones point down
        w = r * ang  # approximate arc width of one sector
        base = np.array([-3.4, -2.6, 0])
        anims = []
        for k, s in enumerate(secs):
            mid = k * ang + ang / 2
            if k % 2 == 0:  # tip up: rotate so the arc points down
                rot = -PI / 2 - mid
                tip = base + RIGHT * (k // 2) * w + RIGHT * w / 2 + UP * r
            else:  # tip down: arc up
                rot = PI / 2 - mid
                tip = base + RIGHT * (k // 2 + 1) * w + DOWN * 0
            target = s.copy().rotate(rot, about_point=C).shift(tip - C)
            anims.append(Transform(s, target))
        self.play(LaggedStart(*anims, lag_ratio=0.05), run_time=3)

        bw = Brace(secs, DOWN, buff=0.15, color=TEXT_COLOR)
        lw = MathTex(r"\pi r", font_size=44).next_to(bw, DOWN, buff=0.1)
        bh = Brace(secs, LEFT, buff=0.15, color=TEXT_COLOR)
        lh = MathTex("r", font_size=44).next_to(bh, LEFT, buff=0.1)
        self.play(GrowFromCenter(bw), Write(lw), GrowFromCenter(bh), Write(lh))
        res = VGroup(MathTex(r"S = \pi r \cdot r", font_size=48),
                     MathTex(r"S = \pi r^2", font_size=TITLE_SIZE, color=PRIMARY)).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        res.move_to(RIGHT * 4.4 + UP * 1.6)
        self.play(Write(res[0]))
        self.play(Write(res[1]))
        self.wait(2)
