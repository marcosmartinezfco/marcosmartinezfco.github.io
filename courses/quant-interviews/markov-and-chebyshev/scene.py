"""Step 34, A guarantee with no distribution: the video for the page here (see `script.md`)."""

from fractions import Fraction
from math import comb, erfc, sqrt
from pathlib import Path

import manim as mn
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, LessonScene
from voice_track import script_lines

TITLE = "A guarantee with no distribution: Markov and Chebyshev"
ROLLS, WIN, LOSE = 100, 3, -2
FILL_MEAN, FILL_LEVEL, DIE_MEAN = 2, 10, Fraction(7, 2)
THREE = ((-2, Fraction(1, 8)), (0, Fraction(3, 4)), (2, Fraction(1, 8)))


def chip_game() -> tuple[Fraction, Fraction, float]:
    """Average, variance and standard deviation of the total of a hundred rolls."""
    mean = Fraction(WIN + LOSE, 2)
    var = Fraction(WIN**2 + LOSE**2, 2) - mean**2
    return ROLLS * mean, ROLLS * var, sqrt(ROLLS * var)


def behind_exact() -> Fraction:
    """The total is 5 * evens - 200, below 0 when evens <= 39 (step 20's binomial)."""
    return Fraction(sum(comb(ROLLS, k) for k in range(40)), 2**ROLLS)


def chebyshev(k: int) -> Fraction:
    return Fraction(1, k * k)


def markov(mean: Fraction | int, level: int) -> Fraction:
    return Fraction(mean) / level


def normal_tail(k: int) -> float:
    return erfc(k / sqrt(2))


def three_point() -> tuple[Fraction, Fraction, Fraction]:
    mean = sum(x * p for x, p in THREE)
    return mean, sum(x * x * p for x, p in THREE) - mean**2, sum(p for x, p in THREE if abs(x) >= 2)


def fr(v: Fraction) -> str:
    return rf"\frac{{{v.numerator}}}{{{v.denominator}}}" if v.denominator > 1 else str(v.numerator)


def tx(text: str, size: int = 32, colour: mn.ManimColor = INK) -> mn.Text:
    return mn.Text(text, font_size=size, color=colour)


def mx(tex: str, size: int = 40, colour: mn.ManimColor = INK) -> mn.MathTex:
    return mn.MathTex(tex, color=colour, font_size=size)


def number_line(lo: float, hi: float, step: float, length: float) -> mn.NumberLine:
    line = mn.NumberLine(x_range=[lo, hi, step], length=length, include_numbers=True, font_size=28)
    return line.set_color(GHOST)


def totals_axis() -> tuple[mn.VGroup, mn.NumberLine]:
    """The total of the chip game on a line, with its average and the level 0 marked."""
    ax = number_line(-50, 150, 25, 10)
    mean = mn.VGroup(
        mn.Dot(ax.n2p(50), color=PEACH), tx("average 50", 28, PEACH).next_to(ax.n2p(50), mn.UP, 0.5)
    )
    zero = mn.VGroup(
        mn.Line(ax.n2p(0), ax.n2p(0) + mn.UP * 0.3, color=PEACH),
        tx("0: behind below", 28, PEACH).next_to(ax.n2p(0), mn.UP, 0.5).shift(mn.LEFT * 0.6),
    )
    return mn.VGroup(ax, mean, zero), ax


def bar_chart(points: list[tuple[int, Fraction]], lo: int, hi: int, scale: float, hot: set[int]) -> mn.VGroup:
    ax = number_line(lo, hi, 1, 8).shift(mn.DOWN * 0.8)
    bars = mn.VGroup()
    for x, p in points:
        colour = PEACH if x in hot else MINT
        bar = mn.Rectangle(width=0.7, height=float(p) * scale, stroke_width=0).set_fill(colour, 0.85)
        bar.move_to(ax.n2p(x), mn.DOWN).shift(mn.UP * 0.02)
        bars.add(bar, mx(fr(p), 32).next_to(bar, mn.UP, 0.15))
    return mn.VGroup(ax, bars)


SECTIONS = "question fill markov chebyshev tight uses answer"


class MarkovChebyshev(LessonScene):
    def construct(self) -> None:
        self.script, self.said = script_lines(Path(__file__).parent), 0
        self.add(tx(TITLE, 30, GHOST).to_corner(mn.UL))
        self.stuff, self.fig, self.note = mn.VGroup(), mn.VGroup(), mn.VGroup()
        for name in SECTIONS.split():
            getattr(self, name)()

    def say(self, *animations: mn.Animation, **kw: float) -> None:
        words = len(self.script[self.said].split())
        self.said += 1
        kw.setdefault("hold", 0.9 if words > 34 else 0.4 if words > 22 else 0.0)
        super().say(*animations, **kw)

    def swap(self, *mobs: mn.Mobject, at: mn.Mobject | None = None, free: bool = False) -> list[mn.Animation]:
        new = mn.VGroup(*mobs)
        if not free:
            new.arrange(mn.DOWN, buff=0.4)
        if at is not None:
            new.move_to(at)
        old, self.stuff = self.stuff, new
        return [mn.Succession(mn.FadeOut(old, run_time=0.3), mn.FadeIn(new, run_time=0.7))]

    def new(self, *mobs: mn.Mobject, at: mn.Mobject | None = None, free: bool = False) -> None:
        self.say(*self.swap(*mobs, at=at, free=free))

    def plus(self, *mobs: mn.Mobject, below: bool = True) -> None:
        if below:
            mobs[0].next_to(self.stuff, mn.DOWN, buff=0.35)
        self.stuff.add(*mobs)
        self.say(mn.FadeIn(*mobs))

    def question(self) -> None:
        self.new(
            tx("Even roll: +3 chips", 38, MINT),
            tx("Odd roll: -2 chips", 38, LAVENDER),
            tx("100 independent rolls of a fair die", 32),
            tx("P(ending behind) at most ... ?", 38, PEACH),
        )
        group, _ = totals_axis()
        self.new(group, free=True)
        self.plus(tx("shape of the total: unknown", 34, LAVENDER).shift(mn.UP * 1.9), below=False)
        self.new(
            tx("Markov: an average alone", 40, PEACH), tx("Chebyshev: an average and a spread", 40, PEACH)
        )

    def fill(self) -> None:
        ax = number_line(0, 12, 2, 9)
        mean = mn.VGroup(mn.Dot(ax.n2p(FILL_MEAN), color=PEACH), tx("average 2 s", 28, PEACH))
        mean[1].next_to(ax.n2p(FILL_MEAN), mn.UP, 0.4)
        ten = mn.VGroup(
            mn.Line(ax.n2p(10), ax.n2p(10) + mn.UP * 0.3, color=LAVENDER),
            tx("10 s", 28, LAVENDER),
        )
        ten[1].next_to(ax.n2p(10), mn.UP, 0.4)
        self.new(tx("a fill time, never negative", 34), mn.VGroup(ax, mean, ten))
        self.plus(mx(r"\frac12 \times 10 = 5 > 2", 44, LAVENDER))
        self.new(
            mx(r"\text{share} \times 10 \le 2", 44),
            mx(
                rf"\text{{share}} \le \frac{{2}}{{10}} = {fr(markov(FILL_MEAN, FILL_LEVEL))}",
                44,
                PEACH,
            ),
        )
        self.new(tx("The general proof, in one line", 40, PEACH))

    def markov(self) -> None:
        ax = mn.Axes(x_range=[0, 8, 1], y_range=[0, 8, 1], x_length=5.6, y_length=4.2, tips=False)
        ax.set_color(GHOST).move_to([-3.3, -0.2, 0])
        line, level = ax.plot(lambda x: x, x_range=[0, 8], color=MINT), 4
        a_tick = mn.VGroup(
            mn.Line(ax.c2p(level, -0.15), ax.c2p(level, 0.15), color=PEACH),
            tx("a", 28, PEACH).move_to(ax.c2p(level, -0.55)),
        )
        labels = mn.VGroup(
            tx("value of X", 28, GHOST).next_to(ax, mn.DOWN, 0.5),
            tx("height", 28, GHOST).next_to(ax.c2p(0, 8), mn.UP, 0.2),
            tx("a", 28, PEACH).next_to(ax.c2p(0, level), mn.LEFT, 0.15),
        )
        self.fig = mn.VGroup(ax, line, tx("X", 28, MINT).move_to(ax.c2p(6.8, 7.5)), a_tick, labels)
        right = mn.RIGHT * 3.4
        self.say(mn.FadeIn(self.fig), *self.swap())
        high = mn.VGroup(
            mn.Line(ax.c2p(level, level), ax.c2p(8, level), color=PEACH, stroke_width=8),
            mn.DashedLine(ax.c2p(level, 0), ax.c2p(level, level), color=PEACH),
        )
        self.fig.add(high)
        self.say(
            mn.FadeIn(high), *self.swap(tx("X at least a:", 28), tx("step at a, X above it", 28), at=right)
        )
        low = mn.Line(ax.c2p(0, 0), ax.c2p(level, 0), color=PEACH, stroke_width=8)
        self.fig.add(low)
        self.say(mn.FadeIn(low), *self.swap(tx("X below a:", 28), tx("step at 0, X above it", 28), at=right))
        self.new(mx(r"a\,I(X \ge a) \le X", 44), at=right)
        self.plus(mx(r"a\,P(X \ge a) \le E[X]", 44))
        self.new(
            tx("Markov's inequality", 32, PEACH), mx(r"P(X \ge a) \le \frac{E[X]}{a}", 48, PEACH), at=right
        )
        self.plus(tx("needs only X at least 0", 28, GHOST))
        small = mn.VGroup(
            mx(rf"P(\text{{fill}} \ge 10) \le \frac{{2}}{{10}} = {fr(markov(2, 10))}", 44),
            mx(rf"\text{{at least }} {fr(1 - markov(2, 10))} \text{{ within 10 s}}", 40),
        )
        self.say(mn.FadeOut(self.fig), *self.swap(*small))
        die = bar_chart([(x, Fraction(1, 6)) for x in range(1, 7)], 0, 7, 6, {6})
        bound = markov(DIE_MEAN, 6)
        self.new(die, mx(rf"P(X \ge 6) \le \frac{{3.5}}{{6}} = {fr(bound)}", 44, PEACH))
        self.plus(mx(rf"\text{{truth: }} {fr(Fraction(1, 6))}", 44, LAVENDER))

    def chebyshev(self) -> None:
        self.new(mx(r"(X - \mu)^2 \ge 0", 52), tx("never negative: Markov applies", 32, GHOST))
        self.plus(mx(r"E\big[(X - \mu)^2\big] = \sigma^2", 48))
        self.new(
            mx(r"|X - \mu| \ge k\sigma", 48),
            mx(r"\Longleftrightarrow", 40, GHOST),
            mx(r"(X - \mu)^2 \ge k^2\sigma^2", 48),
        )
        self.new(
            mx(
                r"P(|X-\mu| \ge k\sigma) &= P\big((X-\mu)^2 \ge k^2\sigma^2\big) \\"
                r"&\le \frac{\sigma^2}{k^2\sigma^2} = \frac{1}{k^2}",
                38,
            )
        )
        self.new(
            tx("Chebyshev's inequality", 36, PEACH),
            mx(r"P(|X-\mu| \ge k\sigma) \le \frac{1}{k^2}", 52, PEACH),
            tx("both sides at once, any shape", 30, GHOST),
        )
        group, ax = totals_axis()
        arrow = mn.DoubleArrow(ax.n2p(0), ax.n2p(50), buff=0, color=INK).shift(mn.DOWN * 0.9)
        label = tx("50 = 2 standard deviations of 25", 30).next_to(arrow, mn.DOWN, 0.2)
        self.new(group, arrow, label, free=True)
        self.plus(
            mx(
                rf"P(\text{{total}} < 0) \le P(|\text{{total}} - 50| \ge 50)"
                rf" \le \frac{{1}}{{2^2}} = {fr(chebyshev(2))}",
                34,
            ).to_edge(mn.DOWN, 1.4),
            below=False,
        )
        self.new(
            mx(rf"P(\text{{behind}}) \le {fr(chebyshev(2))}", 60, PEACH), tx("whatever the shape", 32, GHOST)
        )

    def table(self, ks: tuple[int, ...]) -> mn.VGroup:
        out = mn.VGroup(
            *(
                tx(t, 28, GHOST).move_to([x, 2.0, 0])
                for t, x in (("outside k sd", -4), ("Chebyshev", -0.8), ("normal", 2.8))
            )
        )
        for i, k in enumerate(ks):
            y, digits = 1.0 - i, 4 if k < 4 else 6
            out.add(
                mx(str(k), 40).move_to([-4, y, 0]),
                mx(fr(chebyshev(k)), 40, PEACH).move_to([-0.8, y, 0]),
                mx(rf"\approx {normal_tail(k):.{digits}f}", 40, MINT).move_to([2.8, y, 0]),
            )
        return out

    def tight(self) -> None:
        self.new(bar_chart([(x, p) for x, p in THREE], -3, 3, 3.2, {-2, 2}), free=True)
        self.plus(
            mx(r"\text{average } 0, \quad \text{variance } 2^2 \times \frac14 = 1", 36).to_edge(mn.DOWN, 1.4),
            below=False,
        )
        self.note = mx(rf"P(|X| \ge 2) = \frac18 + \frac18 = {fr(three_point()[2])}", 38, PEACH).to_edge(
            mn.DOWN, 1.4
        )
        self.say(mn.FadeOut(self.stuff[-1], run_time=0.3), mn.FadeIn(self.note))
        fill = [(0, 1 - markov(2, 10)), (10, markov(2, 10))]
        self.say(mn.FadeOut(self.stuff, self.note), mn.FadeIn(chart := bar_chart(fill, -1, 11, 3.2, {10})))
        self.stuff = chart
        self.new(*self.compare(), at=mn.ORIGIN)
        self.new(self.table((2, 3)), free=True)
        self.plus(self.table((2, 3, 4))[-3:], below=False)
        self.new(
            tx("safe for every shape, loose for a nice one", 36),
            tx("step 37: the normal shape gets close to 0.0176", 30, GHOST),
        )

    def compare(self) -> list[mn.Mobject]:
        exact = behind_exact()
        rows = [(chebyshev(2), "guarantee 1/4", PEACH), (exact, "exact 0.0176", MINT)]
        bars = mn.VGroup(
            *(
                mn.VGroup(
                    mn.Rectangle(width=24 * float(v), height=0.5, stroke_width=0).set_fill(c, 0.85),
                    tx(t, 28, c),
                )
                for v, t, c in rows
            )
        )
        for bar in bars:
            bar[1].next_to(bar[0], mn.RIGHT, 0.2)
            bar[0].align_to(mn.LEFT * 5, mn.LEFT)
            bar[1].next_to(bar[0], mn.RIGHT, 0.2)
        bars.arrange(mn.DOWN, aligned_edge=mn.LEFT, buff=0.5)
        return [
            tx("the dice game, ending behind", 32),
            bars,
            mx(rf"\frac14 \div {float(exact):.4f} \approx {round(chebyshev(2) / exact)}", 40),
        ]

    def uses(self) -> None:
        self.new(
            tx("Only an average, or an average and a spread?", 36),
            tx("then a guarantee is the answer", 36, PEACH),
        )
        ax = number_line(4, 16, 2, 9)
        band = (
            mn.Rectangle(width=ax.n2p(14)[0] - ax.n2p(6)[0], height=0.5, stroke_width=0)
            .set_fill(PEACH, 0.35)
            .move_to((ax.n2p(6) + ax.n2p(14)) / 2)
        )
        dot = mn.VGroup(
            mn.Dot(ax.n2p(10), color=PEACH),
            tx("average 10, variance 4", 28, PEACH).next_to(ax.n2p(10), mn.UP, 0.5),
        )
        self.new(mn.VGroup(ax, band, dot), free=True)
        self.plus(
            mx(rf"P(6 < X < 14) \ge 1 - {fr(chebyshev(2))} = {fr(1 - chebyshev(2))}", 40).to_edge(
                mn.DOWN, 1.5
            ),
            below=False,
        )
        self.new(tx("X at least 0, average 1", 36), mx(r"P(X \ge 3) = \frac12 \; ?", 48))
        cap = mx(rf"P(X \ge 3) \le {fr(markov(1, 3))} < \frac12: \text{{ no}}", 44, PEACH)
        need = mx(rf"\frac12 \times 3 = {fr(Fraction(3, 2))} > 1", 36, GHOST)
        self.plus(mn.VGroup(cap, need.next_to(cap, mn.DOWN, 0.3)))

    def answer(self) -> None:
        self.new(
            mx(rf"P(\text{{behind}}) \le {fr(chebyshev(2))}", 56, PEACH),
            tx("two standard deviations below 50, any shape", 30, GHOST),
        )
        self.plus(mx(rf"\text{{exact: }} {float(behind_exact()):.4f} \approx \frac{{1}}{{57}}", 44, MINT))
        item = lambda t, f: mn.VGroup(tx(t, 30, PEACH), mx(f, 44)).arrange(mn.DOWN, buff=0.15)  # noqa: E731
        self.new(item("Markov, X never negative", r"P(X \ge a) \le \frac{E[X]}{a}"))
        self.plus(item("Chebyshev", r"P(|X-\mu| \ge k\sigma) \le \frac{1}{k^2}"))
        self.plus(tx("each reached by some distribution, loose for nice shapes", 28, GHOST))
        self.new(tx("Step 35: Jensen's inequality", 38), tx("Step 36: averages settle, by Chebyshev", 38))
