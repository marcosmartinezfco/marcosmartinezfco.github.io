"""Step 22, Sample moments: the video for the page in this folder (see `script.md`)."""

import math
from fractions import Fraction
from itertools import product
from pathlib import Path

from manim import (
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    UL,
    UP,
    AnimationGroup,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    NumberLine,
    Square,
    Succession,
    Text,
    VGroup,
)
from video_style import GHOST as G
from video_style import INK as I
from video_style import LAVENDER as L
from video_style import MINT as M
from video_style import PEACH as P
from video_style import PINK as K
from video_style import LessonScene
from voice_track import script_lines

DATA, TRUE_MEAN = (2, -1, 4, 7), 2
DICE = range(1, 7)
RETURNS, SD_PCT, MEAN_BP, DAYS = 60, 1, 5, 20
AXIS_Y, ROW, CELL = 2.0, (0.6, -0.4, -1.4, -2.4), 0.6
GRID, PANEL = LEFT * 3.8 + DOWN * 0.2, RIGHT * 3.4


def mean(xs: tuple[int, ...]) -> Fraction:
    return Fraction(sum(xs), len(xs))


def sum_sq(xs: tuple[int, ...], centre: Fraction | int) -> Fraction:
    return sum((Fraction(x) - centre) ** 2 for x in xs)


def split_gap() -> Fraction:
    """The n times squared gap between the sample mean and the true mean."""
    return len(DATA) * (mean(DATA) - TRUE_MEAN) ** 2


def die_variance() -> Fraction:
    return Fraction(sum(d * d for d in DICE), 6) - Fraction(sum(DICE), 6) ** 2


def pair_ss(a: int, b: int) -> Fraction:
    return sum_sq((a, b), mean((a, b)))


def dice_average(divisor: int) -> Fraction:
    return sum(pair_ss(a, b) for a, b in product(DICE, DICE)) / 36 / divisor


def sd_of_average(n: int = RETURNS, sd: float = SD_PCT) -> float:
    return sd / math.sqrt(n)


def no_demean_factor() -> Fraction:
    mu = Fraction(MEAN_BP, 100)  # basis points to percent
    return (SD_PCT**2 + mu**2) / SD_PCT**2


def demean_factor(n: int = DAYS) -> Fraction:
    return Fraction(n - 1, n)


def frac(f: Fraction) -> str:
    return str(f.numerator) if f.denominator == 1 else rf"\frac{{{f.numerator}}}{{{f.denominator}}}"


def texts() -> dict[str, str]:
    """Every formula that carries a computed number, as maths source."""
    n, mu_bar = len(DATA), mean(DATA)
    around_mu, around_bar = sum_sq(DATA, TRUE_MEAN), sum_sq(DATA, mu_bar)
    return {
        "mu": "+".join(str((x - TRUE_MEAN) ** 2) for x in DATA) + f"={around_mu}",
        "bar": "+".join(str((x - mu_bar) ** 2) for x in DATA) + f"={around_bar}",
        "less": rf"{around_bar} < {around_mu}",
        "cancel": "".join(f"{x - mu_bar:+}" for x in DATA) + "=0",
        "check": rf"{around_mu} = {around_bar} + {n}\cdot({mu_bar}-{TRUE_MEAN})^2",
        "diff_var": rf"\operatorname{{Var}}(\text{{die}} - \text{{die}}) = 2 \cdot {frac(die_variance())}",
        "diff_sq": rf"\text{{squared difference averages}}\ {frac(2 * die_variance())}",
        "ss": rf"\text{{sum of squares averages}}\ {frac(dice_average(1))}",
        "four": rf"\frac{{{around_bar}}}{{{n - 1}}} \approx {float(around_bar / (n - 1)):.2f}",
        "four_n": rf"\frac{{{around_bar}}}{{{n}}} = {frac(around_bar / n)} = {float(around_bar / n)}",
        "dice_n": rf"\div n = 2:\ {frac(dice_average(2))}",
        "dice_n1": rf"\div (n-1) = 1:\ {frac(dice_average(1))}",
        "truth": rf"\text{{true variance}}\ {frac(die_variance())}",
        "sd": rf"\frac{{\sqrt{{{RETURNS}}}}}{{{RETURNS}}} \approx {sd_of_average():.3f}\%",
        "high": rf"\frac{{1 + 0.05^2}}{{1}} = {frac(no_demean_factor())}",
        "low": rf"\frac{{n-1}}{{n}} = {frac(demean_factor())}",
        "high_note": f"{float(no_demean_factor() - 1) * 100:.2f}% high (sigma 1%, mu 5 bp)",
        "low_note": f"demean {DAYS} days, divide by n: {float(1 - demean_factor()) * 100:.0f}% low",
    }


def place(mob: object, y: float, x: object) -> object:
    return mob.scale_to_fit_width(min(mob.width, 12.5 if x is ORIGIN else 6.4)).move_to(x + UP * y)


def tx(src: str, colour: object, y: float, size: int = 38, x: object = ORIGIN) -> MathTex:
    return place(MathTex(src, color=colour, font_size=size), y, x)


def tt(src: str, colour: object, y: float, size: int = 30, x: object = ORIGIN) -> Text:
    return place(Text(src, font_size=size, color=colour), y, x)


def tagged(tag: str, *mobs: object) -> tuple[object, ...]:
    for m in mobs:
        m.tag = getattr(m, "tag", "") or tag
    return mobs


def tick_labels(line: NumberLine) -> VGroup:
    marks = (MathTex(str(v), font_size=24, color=G).next_to(line.n2p(v), DOWN, 0.15) for v in range(-2, 9))
    return VGroup(*marks)


def marker(line: NumberLine, x: float, drop: float, name: str, colour: object) -> VGroup:
    top, bottom = line.n2p(x) + DOWN * 0.45, line.n2p(x) + DOWN * drop
    label = tt(name, colour, 0, 24).move_to(bottom + DOWN * 0.3)
    return VGroup(Line(top, bottom, color=colour, stroke_width=5), label)


def draws(line: NumberLine) -> VGroup:
    out = VGroup()
    for x in DATA:
        out.add(Dot(line.n2p(x), radius=0.12, color=I))
        out.add(MathTex(str(x), font_size=26, color=I).move_to(line.n2p(x) + UP * 0.4))
    return out


def heat_grid() -> VGroup:
    cells = VGroup()
    for a, b in product(DICE, DICE):
        sq = Square(CELL, color=G, stroke_width=1).set_fill(P, (a - b) ** 2 / 25 * 0.85)
        cells.add(sq.move_to(GRID + RIGHT * (b - 3.5) * CELL + DOWN * (a - 3.5) * CELL))
    return cells


R = r"\sum (x-\mu)^2"
B = r"\sum (x-\bar x)^2"
G_SQ = r"n(\bar x-\mu)^2"


class SampleMoments(LessonScene):
    def construct(self) -> None:
        self.script = script_lines(Path(__file__).parent)
        self.count, self.work, self.t = 0, [], texts()
        self.add(tt("Sample moments", G, 0, 30).to_corner(UL))
        self.line = NumberLine(x_range=[-2, 8, 1], length=10.4, color=G).move_to(UP * AXIS_Y)
        steps = (self.question, self.intuition, self.derivation, self.average_split, self.dice)
        for step in (*steps, self.average, self.no_mean, self.back, self.recap):
            step()
        self.wait(1)

    def g(self, clear: str, tag: str, *mobs: object, secs: float = 1.0) -> None:
        """Say the next line over `mobs` (tagged `tag`); `clear` lists the tags to fade first ('*': all)."""
        mobs = tagged(tag, *mobs)
        anims = [FadeIn(m) for m in mobs]
        gone = [m for m in self.work if "*" in clear or m.tag in clear]
        if gone:
            anims = [Succession(FadeOut(VGroup(*gone), run_time=0.3), AnimationGroup(*anims))]
            self.work = [m for m in self.work if m not in gone]
        self.work.extend(mobs)
        words, self.count = len(self.script[self.count].split()), self.count + 1
        self.say(*anims, run_time=secs, hold=0.4 * (words > 22) + 0.5 * (words > 25))

    def question(self) -> None:
        both = r"\frac{\text{sum of squares}}{n} \ \ \text{or}\ \ \frac{\text{sum of squares}}{n-1}\ ?"
        self.g("*", "p", tx(both, P, 1.0, 44), secs=2)
        self.g("", "p", tt("reported on prep sites: why is the 1/n variance biased?", I, -0.6))
        said = r"\text{average of the estimate} \neq \sigma^2:\ \text{too low}"
        self.g("p", "p", tx(said, P, 0.6), tt("biased: it misses on average", G, -0.6, 28))
        plan = ("sample mean, an exact split, an average", "a data set, two dice", "two uses")
        self.g("p", "p", *(tt(s, c, y) for s, c, y in zip(plan, (P, M, I), (1.0, 0.0, -1.0), strict=True)))

    def intuition(self) -> None:
        line = self.line
        hidden = tt("n draws: true mean and variance both hidden", I, 0.2)
        self.g("*", "n", line, tick_labels(line), *tagged("p", hidden))
        self.g("p", "n", draws(line), *tagged("t", marker(line, TRUE_MEAN, 0.9, "true mean 2", L)), secs=2)
        self.g("", "m", marker(line, float(mean(DATA)), 1.6, "sample mean 3", M))
        self.g("", "a", tx(self.t["mu"], L, -0.4, 40), tt("squares around the true mean", G, -1.0, 26))
        self.g("", "a", tx(self.t["bar"], M, -1.8, 40), tt("squares around the sample mean", G, -2.4, 26))
        self.g("a", "a", tx(self.t["less"], P, -0.8, 52), tt("sample mean minimises the sum", G, -1.6, 28))
        gap = r"\text{(around true mean)} - \text{(around sample mean)} \ \text{averages}\ \sigma^2"
        self.g("a", "a", tx(gap, P, -1.0, 40))

    def derivation(self) -> None:
        step = r"x - \mu = (x - \bar x) + (\bar x - \mu)"
        self.g("atm", "a", tx(step, P, ROW[0], 44))
        draw = r"(x-\mu)^2 = (x-\bar x)^2 + 2(x-\bar x)(\bar x-\mu) + (\bar x-\mu)^2"
        self.g("", "b", tx(draw, I, ROW[1], 36))
        cross = r"2(\bar x - \mu)\sum (x-\bar x)"
        self.g("", "c", tx(rf"{R} = {B} + {cross} + {G_SQ}", I, ROW[2], 36))
        self.g("", "d", tx(rf"\text{{cross term}} = {cross}", P, ROW[3], 40))
        self.g("d", "d", tx(r"\sum (x - \bar x) = " + self.t["cancel"], M, ROW[3], 40))
        top = rf"\underbrace{{{R}}}_{{\text{{true}}}} = \underbrace{{{B}}}_{{\text{{sample}}}} + {G_SQ}"
        self.g("abcd", "s", tx(top, P, ROW[0], 38))
        self.g("", "a", tx(self.t["check"], M, ROW[1] - 0.2, 44))
        self.g("a", "i", tx(rf"E\Big[{R}\Big] = n\sigma^2", L, ROW[1] - 0.2, 44))
        gap = r"E[\bar x] = \mu \ \Rightarrow\ E\big[(\bar x - \mu)^2\big] = \operatorname{Var}(\bar x)"
        self.g("", "b", tx(gap, P, ROW[2] - 0.2, 40))
        self.g("b", "b", tx(r"\operatorname{Var}(x_1 + \dots + x_n) = n\sigma^2", I, ROW[2] - 0.2, 42))
        mean_var = r"\operatorname{Var}(\bar x) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n}"
        self.g("b", "b", tx(mean_var, M, ROW[2] - 0.3, 46))
        gap_sq = rf"E\big[{G_SQ}\big] = n \cdot \frac{{\sigma^2}}{{n}} = \sigma^2"
        self.g("b", "j", tx(gap_sq, M, ROW[2] - 0.2, 44))
        left = rf"E\Big[{B}\Big] = n\sigma^2 - \sigma^2 = (n-1)\sigma^2"
        self.g("", "r", tx(left, P, ROW[3] - 0.3, 46))
        small = r"\frac{1}{n}(n-1)\sigma^2 = \frac{n-1}{n}\,\sigma^2 \ \text{ too small}"
        self.g("ijsr", "r", tx(left, P, 0.6, 46), tx(small, K, -0.6, 42))
        self.g("", "c", tx(r"\frac{1}{n-1}(n-1)\sigma^2 = \sigma^2", M, -1.8, 46))

    def average_split(self) -> None:
        four, four_n = self.t["four"], self.t["four_n"]
        self.g("abcr", "a", tx(four, M, 0.2, 52, PANEL), tt("n - 1: 34 divided by 3", G, -0.6, 28, PANEL))
        self.g("", "b", tx(four_n, P, -1.6, 46, PANEL), tt("1/n: divided by 4", G, -2.4, 28, PANEL))

    def dice(self) -> None:
        note = tt("first die, down; second die, across", G, 0, 24).move_to(GRID + DOWN * 2.4)
        var, pairs = f"each die: variance {die_variance()}", "36 equally likely pairs"
        side = tagged("p", tt(var, I, 1.4, 30, PANEL), tt(pairs, M, 0.4, 30, PANEL))
        self.g("*", "g", heat_grid(), note, *side, secs=2)
        half = r"\text{sum of squares} = \frac{(\text{first} - \text{second})^2}{2}"
        self.g("p", "p", tx(half, P, 1.4, 34, PANEL), tt("equal dice (diagonal): 0", G, 0.3, 28, PANEL))
        diff = (tx(self.t["diff_var"], I, 1.4, 34, PANEL), tx(self.t["diff_sq"], P, 0.2, 34, PANEL))
        self.g("p", "p", *diff)
        self.g("p", "p", tx(self.t["ss"], P, 1.4, 38, PANEL), tx(self.t["dice_n"], P, 0.3, 44, PANEL))
        self.g("", "p", tx(self.t["truth"], I, -0.9, 36, PANEL), tt("half the truth", K, -1.8, 30, PANEL))
        self.g("p", "p", tx(self.t["dice_n1"], M, 1.2, 44, PANEL), tt("= true variance", M, 0.2, 30, PANEL))

    def average(self) -> None:
        ask = r"\operatorname{sd}(\text{average}) = \,?"
        self.g("*", "p", tt("60 daily returns, each sd 1%, independent", I, 1.6), tx(ask, P, 0.4, 46))
        total = r"\operatorname{sd}(\text{sum}) = \sqrt{60}"
        self.g("", "p", tx(total, I, -0.8), tx(self.t["sd"], M, -1.9, 44))
        self.g("", "p", tt("reported: is 10% vs 11% over 60 days significant?", G, -2.8, 28))
        self.g(
            "p",
            "p",
            tt("compare the gap with 0.129%", I, 0.6),
            tt("estimators and tests, later", G, -0.5, 28),
        )

    def no_mean(self) -> None:
        plain = r"\frac{1}{n}\sum \text{return}^2 \ \ \text{(no mean subtracted)}"
        self.g("*", "p", tx(plain, P, 1.2, 44), tt("biased?", I, 0.0, 34))
        self.g("", "p", tx(r"E[\text{return}^2] = \sigma^2 + \mu^2", M, -1.0, 46))
        self.g("p", "p", tx(r"\mu = 0:\ \text{unbiased}", M, 0.8, 52))
        self.g("", "p", tx(self.t["high"], P, -0.2, 46), tt(self.t["high_note"], G, -1.0, 28))
        self.g("", "p", tx(self.t["low"], K, -2.0, 46), tt(self.t["low_note"], G, -3.0, 28))
        know = tt("mean known to be about 0: don't estimate it, divide by n", I, 0.8, 34)
        self.g("p", "p", know, tt("n - 1 = the price of estimating the mean", M, -0.2, 34))
        root = r"\sqrt{\text{unbiased variance}} \ \text{is not an unbiased } \sigma"
        self.g("", "p", tx(root, K, -1.5, 40), tt("Jensen, chapter 10", G, -2.3, 28))

    def back(self) -> None:
        close = r"\text{data sit closer to } \bar x \text{ than to } \mu"
        self.g("*", "p", tt("why n - 1?", I, 2.0, 40), tx(close, P, 0.8, 44))
        split = rf"{R} = {B} + {G_SQ}"
        self.g(
            "",
            "p",
            tx(split, I, -0.4, 40),
            tx(r"\operatorname{Var}(\bar x) = \frac{\sigma^2}{n}", M, -1.5, 40),
        )
        done = rf"E\Big[{B}\Big] = (n-1)\sigma^2 \ \Rightarrow\ \text{{divide by }} n-1"
        self.g("", "p", tx(done, P, -2.5, 40))

    def recap(self) -> None:
        bias = (
            r"\frac{1}{n}\ \text{version averages}\ \frac{n-1}{n}\,\sigma^2 \Rightarrow \text{divide by } n-1"
        )
        self.g("*", "p", tx(bias, P, 2.0, 38))
        self.g("", "p", tt("fitted sample mean: deviations from it are smaller", I, 0.8, 32))
        self.g("", "p", tx(r"\operatorname{sd}(\bar x) = \frac{\sigma}{\sqrt{n}}", M, -0.3, 46))
        costly = "mean known near zero: don't demean; demean and divide by n is the costly mistake"
        self.g("", "p", tt(costly, K, -1.5, 28))
        self.g("", "p", tt("page: no demo. chapter drill: fractions, simulations, timed set", G, -2.5, 28))
