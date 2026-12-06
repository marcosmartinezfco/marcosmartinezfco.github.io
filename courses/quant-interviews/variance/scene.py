"""Step 6, Variance: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from math import sqrt

import numpy as np
from manim import (
    DOWN,
    LEFT,
    UL,
    UP,
    Arrow,
    Create,
    DashedLine,
    FadeIn,
    FadeOut,
    Indicate,
    MathTex,
    Rectangle,
    Text,
    Triangle,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, LessonScene

SEED = 2026
DICE = 100
FEW, MANY = 50, 3000  # repeats drawn first, then the full simulation
BIN = 4  # width of a histogram bar in the 100-dice picture
UNIT = 0.8  # screen distance per payout in the two small charts
BASE = 0.6  # screen height of their number line
NARROW = (0.4, 8, 0.3)  # the same, for charts that span eleven values
SQUARE = 0.25  # screen side of a square per unit of distance
Pmf = dict[int, Fraction]


def die() -> Pmf:
    return {f: Fraction(1, 6) for f in range(1, 7)}


def coin() -> Pmf:
    return {1: Fraction(1, 2), 6: Fraction(1, 2)}


def mean(pmf: Pmf) -> Fraction:
    return sum(x * p for x, p in pmf.items())


def variance(pmf: Pmf) -> Fraction:
    return sum(x * x * p for x, p in pmf.items()) - mean(pmf) ** 2


def squared_distances(pmf: Pmf) -> dict[int, Fraction]:
    return {x: (x - mean(pmf)) ** 2 for x in pmf}


def two_dice() -> Pmf:
    """X + Y for two separate dice."""
    out: Pmf = {}
    for a, pa in die().items():
        for b, pb in die().items():
            out[a + b] = out.get(a + b, 0) + pa * pb
    return out


def doubled_die() -> Pmf:
    return {2 * x: p for x, p in die().items()}


def dice_sum_mean(n: int = DICE) -> Fraction:
    return n * mean(die())


def dice_sum_variance(n: int = DICE) -> Fraction:
    return n * variance(die())


def dice_sum_std(n: int = DICE) -> float:
    return sqrt(dice_sum_variance(n))


def dice_sums(repeats: int = MANY, seed: int = SEED) -> np.ndarray:
    return np.random.default_rng(seed).integers(1, 7, size=(repeats, DICE)).sum(axis=1)


def binned(repeats: int) -> dict[int, float]:
    """Share of the first `repeats` totals in each bar of width BIN, keyed by the bar's centre."""
    sums = dice_sums()[:repeats]
    shares = {}
    for low in range(300, 400, BIN):
        shares[low + BIN // 2] = float(np.mean((sums >= low) & (sums < low + BIN)))
    return shares


def bars(pmf: dict, geometry: tuple[float, float, float], colour: object, centre: float) -> VGroup:
    """Bars for a pmf; `geometry` is (screen distance per value, height per unit chance, bar width)."""
    unit, scale, width = geometry
    group = VGroup()
    for x, p in pmf.items():
        bar = Rectangle(width=width, height=float(p) * scale, stroke_width=0).set_fill(colour, 0.85)
        group.add(bar.move_to([(x - centre) * unit, 0, 0], aligned_edge=DOWN))
    return group


def labelled(group: VGroup, keys: list, font: int = 22) -> VGroup:
    """Number labels under the bars of `group`, which stand on y = 0."""
    return VGroup(
        *(
            Text(str(k), font_size=font, color=GHOST).next_to(b, DOWN, 0.15)
            for k, b in zip(keys, group, strict=True)
        )
    )


def pointer(x: float, y: float) -> Triangle:
    return Triangle(stroke_width=0).scale(0.2).set_fill(PEACH, 1).move_to([x, y, 0], aligned_edge=UP)


def squares(pmf: Pmf, centre: float, colour: object) -> VGroup:
    """A square per outcome whose side is its distance from the mean, in a row below the bars."""
    row = VGroup()
    for x, d2 in squared_distances(pmf).items():
        side = sqrt(d2) * SQUARE
        row.add(
            Rectangle(width=side, height=side, stroke_width=0)
            .set_fill(colour, 0.7)
            .move_to([(x - centre) * UNIT, 0, 0])
        )
    return row


class Variance(LessonScene):
    def construct(self) -> None:
        self.add(Text("Variance", font_size=30, color=GHOST).to_corner(UL))
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.back_to_the_question()
        self.recap()

    def question(self) -> None:
        a = Text("Game A: a fair die", font_size=40, color=MINT)
        b = Text("Game B: £1 on heads, £6 on tails", font_size=40, color=LAVENDER)
        VGroup(a, b).arrange(DOWN, buff=0.5, aligned_edge=LEFT).shift(UP * 0.4)
        same = Text("both pay 3.5 on average", font_size=34, color=INK).move_to([0, -1.3, 0])
        self.say(FadeIn(same))
        self.say(Write(a), Write(b), run_time=2)
        self.say(Indicate(same, color=PEACH))
        wide = Text("Then: 100 dice added up. How wide is the total?", font_size=34, color=PEACH)
        self.say(FadeIn(wide.move_to([0, -2.3, 0])))
        self.asked = VGroup(a, b, same, wide)

    def chart(
        self, pmf: Pmf, colour: object, title: str, side: float, geometry: tuple = (UNIT, 3.5, 0.5)
    ) -> VGroup:
        """Bars, number labels, a pointer at the mean and a title, centred at x = `side * 3.5`."""
        keys = sorted(pmf)
        body = bars(pmf, geometry, colour, mean(pmf)).shift([side * 3.5, BASE, 0])
        nums = labelled(body, keys)
        tip = pointer(side * 3.5, BASE - 0.55)
        name = Text(title, font_size=28, color=colour).move_to([side * 3.5, 2.8, 0])
        return VGroup(body, nums, tip, name)

    def intuition(self) -> None:
        self.die_chart = self.chart(die(), MINT, "Game A: die", -1)
        self.coin_chart = self.chart(coin(), LAVENDER, "Game B: coin", 1)
        for side, group in ((-1, self.die_chart), (1, self.coin_chart)):
            group.add(Text("3.5", font_size=26, color=PEACH).move_to([side * 3.5, BASE - 1.15, 0]))
        self.say(FadeOut(self.asked), FadeIn(self.die_chart), FadeIn(self.coin_chart))
        self.say(Indicate(self.die_chart[0], color=INK))
        self.say(Indicate(self.coin_chart[0], color=INK))
        self.say(Indicate(self.die_chart[2], color=INK), Indicate(self.coin_chart[2], color=INK))

    def derivation(self) -> None:
        c_body = self.coin_chart[0]
        reach = VGroup(
            *(
                Arrow(c_body[i].get_bottom() + DOWN * 0.6, [3.5, BASE - 1.15, 0], buff=0, color=PEACH)
                for i in (0, 1)
            )
        )
        gap_note = Text("2.5", font_size=26, color=PEACH).move_to([3.5, BASE - 1.45, 0])
        self.say(Create(reach), FadeIn(gap_note), FadeOut(self.die_chart[4], self.coin_chart[4]))
        sq_die = squares(die(), 3.5, MINT).shift([-3.5, -1.9, 0])
        sq_coin = squares(coin(), 3.5, LAVENDER).shift([3.5, -1.9, 0])
        self.say(FadeOut(reach, gap_note), FadeIn(sq_die), FadeIn(sq_coin))
        coin_area = Text(f"{float(squared_distances(coin())[1]):g} each", font_size=26, color=LAVENDER)
        self.say(Indicate(sq_coin, color=INK), FadeIn(coin_area.move_to([3.5, -2.65, 0])))
        var = variance(die())
        die_area = Text(f"average area 35/12 ≈ {float(var):.2f}", font_size=26, color=MINT).move_to(
            [-3.5, -2.65, 0]
        )
        self.say(Indicate(sq_die, color=INK), FadeIn(die_area))
        rows = self.formula()
        self.say(FadeOut(sq_die, sq_coin, coin_area, die_area), FadeIn(rows[0]))
        self.say(FadeIn(rows[1]))
        self.say(FadeIn(rows[2]))

    def formula(self) -> VGroup:
        """The three lines of the shortcut, kept in `formula_rows` so each can appear on its own line."""
        top = MathTex(r"\operatorname{Var}(X)=E[X^2]-E[X]^2", color=PEACH, font_size=38)
        mid = MathTex(r"\tfrac{91}{6}-3.5^2=\tfrac{35}{12}\approx 2.92", color=MINT, font_size=36)
        low = MathTex(r"\sigma=\sqrt{35/12}\approx 1.71", color=INK, font_size=36)
        rows = VGroup(top, mid, low).arrange(DOWN, buff=0.25).move_to([0, -2.0, 0])
        self.formula_rows = rows
        return rows

    def demonstration(self) -> None:
        old = VGroup(self.die_chart, self.coin_chart, self.formula_rows)
        two = self.chart(two_dice(), MINT, "two dice, X + Y", -1, NARROW)
        twice = self.chart(doubled_die(), LAVENDER, "one die doubled, 2X", 1, NARROW)
        for pair, pmf in ((two, two_dice()), (twice, doubled_die())):
            pair.add(self.variance_note(pmf, pair[3].get_center()[0]))
        bridge = Text("add games: X + Y      scale a game: 2X", font_size=36, color=PEACH)
        self.say(FadeOut(old), FadeIn(bridge))
        self.say(FadeOut(bridge), FadeIn(two))
        self.say(FadeIn(twice))
        self.say(Indicate(two[2], color=INK), Indicate(twice[2], color=INK))
        self.hundred_dice(VGroup(two, twice))

    def variance_note(self, pmf: Pmf, x: float) -> Text:
        v = variance(pmf)
        return Text(f"variance {float(v):.2f}", font_size=28, color=INK).move_to([x, -2.4, 0])

    def hundred_dice(self, old: VGroup) -> None:
        self.bell_few = self.histogram(binned(FEW))
        self.bell_many = self.histogram(binned(MANY))
        self.say(FadeOut(old), FadeIn(self.bell_few))
        self.say(self.bell_few.animate.become(self.bell_many), run_time=3)

    def histogram(self, shares: dict[int, float]) -> VGroup:
        body = bars(shares, (0.1, 30, 0.36), PEACH, 350).shift([0, -0.6, 0])
        ticks = VGroup(
            *(
                Text(str(v), font_size=24, color=GHOST).move_to([(v - 350) * 0.1, -1.0, 0])
                for v in (300, 350, 400)
            )
        )
        return VGroup(body, ticks)

    def back_to_the_question(self) -> None:
        a, b = float(variance(die())), float(variance(coin()))
        bar_a = (
            Rectangle(width=a * 0.8, height=0.7, stroke_width=0)
            .set_fill(MINT, 0.85)
            .move_to([-3, 0.6, 0], aligned_edge=LEFT)
        )
        bar_b = (
            Rectangle(width=b * 0.8, height=0.7, stroke_width=0)
            .set_fill(LAVENDER, 0.85)
            .move_to([-3, -0.6, 0], aligned_edge=LEFT)
        )
        note_a = Text(f"die  {a:.2f}", font_size=28, color=MINT).next_to(bar_a, UP, 0.15, LEFT)
        note_b = Text(f"coin  {b:.2f}", font_size=28, color=LAVENDER).next_to(bar_b, DOWN, 0.15, LEFT)
        self.cmp = VGroup(bar_a, bar_b, note_a, note_b)
        self.say(FadeOut(self.bell_few), FadeIn(self.cmp))
        self.say(Indicate(bar_b, color=INK))
        mean_line = DashedLine([0, -0.6, 0], [0, 2.0, 0], color=MINT)
        mean_text = MathTex(rf"{DICE}\times3.5={float(dice_sum_mean()):g}", color=MINT).move_to([0, 2.7, 0])
        self.say(FadeOut(self.cmp), FadeIn(self.bell_few), Create(mean_line), Write(mean_text))
        var_text = MathTex(
            rf"{DICE}\times\tfrac{{35}}{{12}}\approx{float(dice_sum_variance()):.1f}", color=PEACH
        ).move_to([0, 2.7, 0])
        self.say(FadeOut(mean_text), Write(var_text), hold=1.0)
        sd = dice_sum_std()
        band = VGroup(
            *(DashedLine([s * sd * 0.1, -0.6, 0], [s * sd * 0.1, 1.6, 0], color=LAVENDER) for s in (-1, 1))
        )
        sd_text = MathTex(
            rf"\sigma=\sqrt{{{float(dice_sum_variance()):.1f}}}\approx{sd:.2f}", color=LAVENDER
        ).move_to([0, 2.7, 0])
        self.say(FadeOut(var_text), Write(sd_text), Create(band))
        grow = MathTex(r"\text{mean}\propto n,\quad\text{spread}\propto\sqrt{n}", color=INK).move_to(
            [0, -2.2, 0]
        )
        self.say(FadeIn(grow))
        self.finale = VGroup(self.bell_few, mean_line, sd_text, band, grow)

    def recap(self) -> None:
        points = [
            "Variance: the average squared distance from the mean.",
            "Var(X) = E[X²] − E[X]²; the square root is in payout units.",
            "Independent variances add. Var(aX) = a² Var(X).",
            "100 dice: mean 350, standard deviation ≈ 17.08.",
        ]
        rows = VGroup(*(Text(p, font_size=32, color=INK) for p in points)).arrange(DOWN, aligned_edge=LEFT)
        rows.shift(UP * 0.5)
        more = Text("Page: the spread demo · Notebook: the exercises", font_size=28, color=PEACH)
        more.next_to(rows, DOWN, 0.8)
        self.say(FadeOut(self.finale), FadeIn(rows[0]))
        for row in rows[1:]:
            self.say(FadeIn(row))
        self.say(FadeIn(more))
