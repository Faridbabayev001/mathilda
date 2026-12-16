from manim import *

from shared.style import *

S = 0.62
SIEVE = [(2, PRIMARY), (3, SECONDARY), (5, HIGHLIGHT), (7, MUTED)]


class Sieve(Scene):
    """The sieve of Eratosthenes on 1..100: cross out the multiples of 2, 3, 5 and 7; what stays are the primes."""

    def construct(self):
        origin = np.array([-6.6, 2.9, 0])
        cells, nums = VGroup(), VGroup()
        for n in range(1, 101):
            r, c = (n - 1) // 10, (n - 1) % 10
            p = origin + np.array([c * S, -r * S, 0])
            cells.add(Square(S, stroke_color=MUTED, stroke_width=1.5, fill_color=BG_COLOR, fill_opacity=0).move_to(p))
            nums.add(MathTex(str(n), font_size=26).move_to(p))
        self.play(FadeIn(cells), LaggedStart(*[FadeIn(t) for t in nums], lag_ratio=0.01), run_time=2)
        cell = lambda n: cells[n - 1]
        num = lambda n: nums[n - 1]

        self.play(num(1).animate.set_opacity(0.25), run_time=0.4)
        legend = VGroup()
        for p, color in SIEVE:
            self.play(cell(p).animate.set_fill(ACCENT, 0.9), num(p).animate.set_color(BG_COLOR), run_time=0.5)
            multiples = [m for m in range(p * p, 101, p) if cell(m).get_fill_opacity() < 0.1]
            self.play(LaggedStart(*[AnimationGroup(cell(m).animate.set_fill(color, 0.35), num(m).animate.set_opacity(0.3))
                                    for m in multiples], lag_ratio=0.03), run_time=1.4)
            legend.add(MathTex(rf"{p}k", color=color, font_size=36))

        primes = [n for n in range(2, 101) if all(n % d for d in range(2, int(n ** 0.5) + 1))]
        self.play(*[cell(p).animate.set_fill(ACCENT, 0.9) for p in primes], *[num(p).animate.set_color(BG_COLOR) for p in primes])

        side = VGroup(MathTex(r"2,\,3,\,5,\,7,\,11,\,13,\ldots", color=ACCENT, font_size=40),
                      MathTex(r"\sqrt{100} = 10", font_size=40),
                      MathTex(r"25", color=ACCENT, font_size=TITLE_SIZE)).arrange(DOWN, buff=0.6)
        side.to_edge(RIGHT, buff=0.5)
        legend.arrange(RIGHT, buff=0.4).next_to(side, UP, buff=0.6)
        self.play(FadeIn(legend))
        for s in side:
            self.play(Write(s), run_time=0.9)
        self.wait(2)
