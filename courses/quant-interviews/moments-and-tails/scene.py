"""Step 21, Moments and tails: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction as Fr
from math import comb, erf, exp, pi, sqrt
from pathlib import Path

import manim as mn
import numpy as np
from video_style import GHOST as GH
from video_style import INK as IN
from video_style import LAVENDER as LV
from video_style import MINT as MT
from video_style import PEACH as PK
from video_style import LessonScene
from voice_track import script_lines

LINES = script_lines(Path(__file__).parent)
A_DIST = {Fr(1): Fr(1, 2), Fr(-1): Fr(1, 2)}
B_DIST = {Fr(1, 3): Fr(9, 10), Fr(-3): Fr(1, 10)}
CX, SC, RX, RW, TOP = -3.0, 0.85, 3.5, 5.6, 3.4  # plot centre and unit, right-hand panel
YA, YB, HB = 1.3, -1.7, 1.8  # baselines of the A and B bars, bar height of probability one
Y0, HD = -0.8, 5.5  # baseline and height scale of the single-plot overlays


def central(dist: dict[Fr, Fr], k: int) -> Fr:
    mean = sum(x * p for x, p in dist.items())
    return sum((x - mean) ** k * p for x, p in dist.items())


def skewness(dist: dict[Fr, Fr]) -> float:
    return float(central(dist, 3)) / float(central(dist, 2)) ** 1.5


def kurtosis(dist: dict[Fr, Fr]) -> Fr:
    return central(dist, 4) / central(dist, 2) ** 2


def phi(z: float) -> float:
    return exp(-z * z / 2) / sqrt(2 * pi)


def big_phi(z: float) -> float:
    return 0.5 * (1 + erf(z / sqrt(2)))


def outside(k: float) -> float:
    return 1 - (big_phi(k) - big_phi(-k))


def sum_skewness(skew: float, n: int) -> float:
    return skew / sqrt(n)


def sum_excess(excess: float, n: int) -> float:
    return excess / n


def binom_pmf(n: int, p: float, k: int) -> float:
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def mixture(weights: tuple[Fr, Fr], variances: tuple[int, int]) -> tuple[Fr, Fr, Fr]:
    # variance, fourth moment and kurtosis of a mix of zero-mean normals (E[Z^4] = 3 sigma^4)
    var = sum(w * v for w, v in zip(weights, variances, strict=True))
    fourth = sum(w * 3 * v * v for w, v in zip(weights, variances, strict=True))
    return var, fourth, fourth / var**2


def pareto_moment(a: Fr, k: int) -> Fr | None:
    return a / (a - k) if k < a else None


def d(x: float, places: int = 3) -> str:
    return f"{x:.{places}f}"


EXCESS_B = float(kurtosis(B_DIST)) - 3
CALM_WILD = mixture((Fr(9, 10), Fr(1, 10)), (1, 9))
LOSS_DAYS = 250 * 0.1


def m(tex: str, colour: object = IN, size: int = 34) -> tuple:
    return "$" + tex, size, colour


def t(text: str, colour: object = IN, size: int = 28) -> tuple:
    return text, size, colour


def mi(tex: str, size: int = 34) -> tuple:
    return m(tex, IN, size)


def mp(tex: str, size: int = 34) -> tuple:
    return m(tex, PK, size)


def mm(tex: str, size: int = 34) -> tuple:
    return m(tex, MT, size)


def ti(text: str, size: int = 28) -> tuple:
    return t(text, IN, size)


def tg(text: str, size: int = 28) -> tuple:
    return t(text, GH, size)


def tp(text: str, size: int = 28) -> tuple:
    return t(text, PK, size)


def tm(text: str, size: int = 28) -> tuple:
    return t(text, MT, size)


def make(item: tuple) -> mn.MathTex | mn.Text:
    text, size, colour = item
    shape = mn.MathTex if text[0] == "$" else mn.Text
    return shape(text.removeprefix("$"), color=colour, font_size=size)


def px(u: float) -> float:
    return CX + u * SC


def words(text: str, x: float, y: float, colour: object = GH, size: int = 22) -> mn.Text:
    return make(t(text, colour, size)).move_to([x, y, 0])


def zaxis(y: float = Y0, label: str = "") -> mn.VGroup:
    nums = (words(str(u), px(u), y - 0.3, GH, 20) for u in range(-3, 4))
    name = [words(label, px(-3.9), y + 0.4, PK, 30)] if label else []
    return mn.VGroup(mn.Line([px(-3.5), y, 0], [px(3.5), y, 0], color=GH), *name, *nums)


def block(x: float, y: float, w: float, h: float, colour: object) -> mn.Rectangle:
    return mn.Rectangle(width=w, height=h, color=colour, fill_opacity=0.6, stroke_width=0).move_to(
        [x, y + h / 2, 0]
    )


def bars(dist: dict[Fr, Fr], y: float, colour: object, names: dict[float, str]) -> mn.VGroup:
    out = mn.VGroup()
    for x, p in dist.items():
        h = float(p) * HB
        out.add(
            block(px(float(x)), y, 0.35, h, colour),
            words(names[float(x)], px(float(x)), y + h + 0.25, colour, 20),
        )
    return out


def curve(f: object, lo: float, hi: float, colour: object, x_of: object) -> mn.ParametricFunction:
    return mn.ParametricFunction(
        lambda u: np.array([x_of(u), Y0 + HD * f(u), 0]), t_range=[lo, hi, 0.05], color=colour, stroke_width=4
    )


def shade(a: float, b: float, colour: object) -> mn.Polygon:
    us = np.linspace(a, b, 30)
    pts = [[px(a), Y0, 0], *[[px(u), Y0 + HD * phi(u), 0] for u in us], [px(b), Y0, 0]]
    return mn.Polygon(*pts, color=colour, fill_opacity=0.5, stroke_width=0)


def wild(u: float) -> float:
    return phi(u / 3) / 3


def mixed(x: float) -> float:
    return 0.9 * phi(x) + 0.1 * wild(x)


def same_variance(x: float) -> float:
    return phi(x / sqrt(1.8)) / sqrt(1.8)


def tail_x(x: float) -> float:
    return -5.6 + (x - 3)


def pareto_x(x: float) -> float:
    return -5.6 + (x - 1) * 0.75


def binom_bars() -> mn.VGroup:
    xs = [px(-3.4 + k * 6.8 / 24) for k in range(25)]
    out = mn.VGroup(mn.Line([px(-3.5), Y0, 0], [px(3.5), Y0, 0], color=GH))
    out.add(*(block(xs[k], Y0, 0.2, 16 * binom_pmf(100, 0.1, k), PK) for k in range(25)))
    out.add(*(words(str(k), xs[k], Y0 - 0.3, GH, 20) for k in (0, 10, 20)))
    out.add(words("L = loss days out of 100", px(2.0), Y0 + 2.2, PK, 22))
    return out


# fmt: off
def overlays() -> dict[str, mn.VMobject]:
    tail_vline = mn.DashedLine([px(-3), Y0, 0], [px(-3), Y0 + 1.0, 0], color=PK)
    bell_label = words("normal: skew 0, kurtosis 3", px(2.3), Y0 + 2.3, GH, 22)
    return {
        "axA": zaxis(YA, "A"), "axB": zaxis(YB, "B"),
        "barsA": bars(A_DIST, YA, MT, {1.0: "1/2", -1.0: "1/2"}),
        "barsB": bars(B_DIST, YB, PK, {1 / 3: "9/10 at 1/3", -3.0: "1/10 at -3"}),
        "mean": mn.VGroup(*(words("▲ mean 0", px(0.4), y - 0.6, PK, 20) for y in (YA, YB))),
        "far": words("one far bar", px(-2.2), YB + 0.8, PK, 22),
        "bell": mn.VGroup(zaxis(), curve(phi, -3.5, 3.5, IN, px)),
        "bellname": bell_label,
        "tail": mn.VGroup(shade(-3.5, -3, PK), tail_vline),
        "tailnum": words("0.00135", px(-2.6), Y0 + 1.3, PK, 24),
        "binom": binom_bars(),
        "mix": mn.VGroup(zaxis(), curve(phi, -3.5, 3.5, MT, px), curve(wild, -3.5, 3.5, PK, px),
                         words("calm", px(0.9), Y0 + 2.4, MT, 22), words("wild", px(2.4), Y0 + 1.1, PK, 22)),
        "tails": mn.VGroup(
            mn.Line([tail_x(3), Y0, 0], [tail_x(8), Y0, 0], color=GH),
            *(words(str(x), tail_x(x), Y0 - 0.3, GH, 20) for x in range(3, 9)),
            curve(lambda x: 60 / HD * same_variance(x), 3, 8, MT, tail_x),
            curve(lambda x: 60 / HD * mixed(x), 3, 8, LV, tail_x),
            words("same variance 1.8: normal", tail_x(5.6), Y0 + 1.4, MT, 22),
            words("mixture: heavier past 3.7", tail_x(5.6), Y0 + 0.9, LV, 22),
            words("far tails, magnified", tail_x(4.0), Y0 + 2.3, GH, 22),
        ),
        "pareto": mn.VGroup(mn.Line([pareto_x(1), Y0, 0], [pareto_x(8), Y0, 0], color=GH),
                            *(words(str(x), pareto_x(x), Y0 - 0.3, GH, 20) for x in range(1, 9)),
                            curve(lambda x: 1.5 * x**-2.5 / HD * 1.5, 1, 8, PK, pareto_x),
                            words("heavy tail", pareto_x(4.5), Y0 + 1.2, PK, 22)),
    }
# fmt: on


BARS = ["axA", "axB", "barsA", "barsB"]
# fmt: off
SHOW = {
    0: [], 1: ["axA", "barsA"], 2: BARS, 6: [*BARS, "mean", "far"], 9: BARS, 17: ["bell"],
    25: ["bell", "bellname"], 27: ["bell", "bellname", "tail"],
    30: ["bell", "bellname", "tail", "tailnum"], 37: ["binom"], 38: ["mix"],
    43: ["tails"], 45: ["pareto"], 51: BARS,
}
# fmt: on
ku = d(float(kurtosis(B_DIST)), 1)
SK_B = skewness(B_DIST)


# fmt: off
def grow(*items: tuple, steps: tuple[int, ...]) -> list[list[tuple]]:
    # one panel per line: the first k items, for each k in steps
    return [list(items[:k]) for k in steps]


def panels() -> list[list[tuple]]:
    skew = mp(r"\text{skewness} = \frac{E[(X-\mu)^3]}{\sigma^3}")
    kurt = mp(r"\text{kurtosis} = \frac{E[(X-\mu)^4]}{\sigma^4}")
    b_note = tg("B: mean 0, sigma 1")
    series = mi(r"1 + \frac{t^2}{2} + \frac{t^4}{8} + \frac{t^6}{48} + \cdots", 32)
    z_mgf = [mp(r"Z:\ M(t) = e^{t^2/2}", 38), tg("stated here; the book derives it", 24)]
    day3 = [ti("-3 is a 3σ day for B", 30), mp(r"\frac{1}{10} \times 250 = 25", 40), tg("days a year")]
    band = [mi(rf"P(|Z| > 3) = {d(outside(3), 4)}", 34), tg("step 19: 99.7% within 3σ", 24)]
    sum4 = [mi(r"m_4(\text{sum}) = n\,m_4 + 3n(n-1)\sigma^4",
        32), mp(r"\text{excess} \to \frac{\text{excess}}{n}", 38)]
    sk100 = mp(rf"\text{{skewness}} = \frac{{-8/3}}{{10}} = {d(sum_skewness(SK_B, 100))}", 32)
    b100 = [tg("B over 100 days"), mi(r"\text{sd} = 10"), sk100]
    mix = [tg("calm day: N(0, 1)", 32), tp("wild day, 1 in 10: N(0, 9)"), tg("every day is normal")]
    tailp = mp(r"P(X > x) = x^{-3/2},\ x \ge 1", 36)
    dens = [tailp, mi(r"f(x) = a\,x^{-a-1},\ a = \frac{3}{2}"),
            mi(r"E[X^k] = \int_1^\infty a\,x^{k-a-1}\,dx", 30)]
    return [
        [tp("same mean, same sd", 34), tg("one wins nine days in ten"), ti("what else do you ask?")],
        *grow(mm(r"A:\ {+1}\ \text{or}\ {-1},\ \text{chance } \frac{1}{2} \text{ each}", 30),
              mp(r"B:\ +\frac{1}{3}\ \text{w.p.}\ \frac{9}{10},\ -3\ \text{w.p.}\ \frac{1}{10}", 30),
              steps=(1, 2)),
        [mi(r"E[X] = 0,\ \operatorname{Var}(X) = 1",
            36), tg("the same for A and B"), tp("which would you rather run?")],
        [ti("1. the numbers after the spread"), tm("2. measure them against the normal"),
         tp("3. ask if they exist")],
        [tm("A: two equal bars", 30), tg("the left mirrors the right")],
        [tp("B: a tall bar at 1/3", 30), tp("a small bar far out at -3", 30), tg("the mean balances at 0")],
        [ti("the sd squares distances"), tg("one far bar can cost as much"), tg("as many near ones")],
        [tp("does it lean to one side?", 30), tp("skewness"), tm("how heavy is the far end?",
            30), tm("kurtosis")],
        [mi(r"\mu = E[X],\ \sigma = \text{sd}"), mp(r"\sigma^2 = E[(X-\mu)^2]", 36), tg("variance, step 20",
            24)],
        [skew, tg("sign kept: a far loss is negative", 24)],
        [skew, kurt, tg("fourth powers: far values dominate", 24)],
        [ti("each is an average of g(X)"), tg("LOTUS, step 13", 24), mp(r"\sum_x g(x)\,P(X = x)", 36)],
        [b_note, mi(r"E[X^3] = \frac{9}{10}\cdot\frac{1}{27} - \frac{1}{10}\cdot 27", 30),
         mp(r"= -\frac{8}{3}", 36)],
        [b_note, mi(r"E[X^4] = \frac{9}{10}\cdot\frac{1}{81} + \frac{1}{10}\cdot 81",
            30), mp(rf"= \frac{{73}}{{9}} \approx {ku}", 36)],
        [tg("A: values at distance 1"), mi(r"E[X^3] = 0,\quad E[X^4] = 1", 36), tm("skewness 0, kurtosis 1",
            30)],
        [tg("skewness, kurtosis"), mm(r"A:\ \ 0,\ \ 1",
            40), mp(r"B:\ -\frac{8}{3},\ \frac{73}{9} \approx 8.1", 36)],
        [ti("the yardstick: the normal", 30)],
        [ti("the yardstick: the normal", 30), mp(r"M(t) = E[e^{tX}]", 40), tg("t: a number we choose", 24)],
        [mi(r"e^{tX} = \sum_k \frac{t^k X^k}{k!}", 36)],
        [mi(r"e^{tX} = \sum_k \frac{t^k X^k}{k!}", 36), mp(r"E[X^k] = k!\cdot\text{coeff. of } t^k", 32)],
        z_mgf, [*z_mgf, series],
        [mp(r"E[Z^4] = 4!\cdot\frac{1}{8} = 3", 36), mi(r"E[Z^6] = 6!\cdot\frac{1}{48} = 15")],
        [tg("series: only even powers"), tm("odd moments 0: skewness 0", 30), tg("rescaling: kurtosis same")],
        [tm("normal: skewness 0, kurtosis 3", 30), mp(rf"B:\ {ku} > 3", 38), mm(r"A:\ 1 < 3", 38)],
        [ti("excess = kurtosis - 3", 30), mp(r"B:\ \frac{46}{9}", 40)],
        *grow(*day3, steps=(1, 3)),
        band, [*band[:1], mp(rf"P(Z < -3) = {d(big_phi(-3), 5)}", 38)],
        [mp(rf"250 \times {d(big_phi(-3), 5)} = {d(250 * big_phi(-3), 4)}", 36), ti("a third of a day",
            30), mp(rf"\frac{{25}}{{0.3375}} \approx {d(25 / (250 * big_phi(-3)), 0)}", 34)],
        [ti("n independent days", 30), tg("third central moments add",
            24), mp(r"\text{skewness} \to \frac{\text{skewness}}{\sqrt{n}}")],
        *grow(*sum4, steps=(1, 2)),
        b100,
        [b100[0], mp(rf"\text{{excess}} = \frac{{46}}{{900}} = {d(sum_excess(EXCESS_B, 100))}",
            32), tm("nearly normal", 30)],
        [mi(r"\text{total} = \frac{100}{3} - \frac{10}{3}L"), tg("L = number of loss days",
            24), tp("each one: down 10/3", 28),
            tm("sums look normal, one bad day still bad", 26)],
        *grow(*mix, steps=(1, 3)),
        [mi(rf"\operatorname{{Var}} = 0.9 + 0.9 = {d(float(CALM_WILD[0]), 1)}")],
        [mi(r"E[X^4] = 3\sigma^4:\ 3,\ 243")],
        [mp(rf"E[X^4] = 0.9\cdot 3 + 0.1\cdot 243 = {int(CALM_WILD[1])}", 32)],
        [mp(rf"\frac{{27}}{{1.8^2}} = {d(float(CALM_WILD[2]), 1)} = \frac{{25}}{{3}}", 36),
         tg("excess 16/3", 26),
            tm("normal, same variance: 3", 26)],
        [ti("do the moments exist?", 32)],
        [mp(r"P(X > x) = x^{-3/2},\ x \ge 1", 36), ti("do the moments exist?", 30)],
        *grow(*dens, steps=(2, 3)),
        [mp(r"E[X^k] = \frac{a}{a-k}\ \text{if } k < a", 36), mm(rf"E[X] = {int(pareto_moment(Fr(3, 2), 1))}",
            38)],
        [mp(r"E[X^2] = \infty", 40), tg("no variance, no sd, no skewness", 26)],
        [tg("a sample variance keeps jumping", 28), tm("exponent 6: finite variance", 28)],
        [tg("same mean, same sd:", 28), ti("look at the third and fourth", 30), ti("central moments", 30)],
        [mm(r"A:\ 0,\ 1", 36), mp(r"B:\ -\frac{8}{3},\ \frac{73}{9}", 36), mi(r"\text{normal: } 0,\ 3")],
        [tp("B wins often, loses big", 30), ti("ask whether the moments exist", 28)],
    ]
# fmt: on


# fmt: off
CARDS = [
    m(r"\frac{E[(X-\mu)^3]}{\sigma^3},\ \ \frac{E[(X-\mu)^4]}{\sigma^4}\ \text{(skew, kurt.)}", PK, 32),
    m(r"A:\ 0,\ 1\ \ \ B:\ -\frac{8}{3},\ \frac{73}{9}\ \ \ \text{normal: } 0,\ 3", MT, 34),
    t("n copies: skewness ÷ √n, excess kurtosis ÷ n; a mix of volatilities is fat-tailed", IN, 26),
    [m(r"E[X^k] = \frac{a}{a-k}\ \text{only if } k < a", PK, 34), t("a ≤ 2: no variance", GH, 26)],
    t("page: binomial shape, problems · drill: timed set", GH, 26),
]
# fmt: on


SLOW = {14: 0.5, 52: 1.1}  # extra seconds where the 4K voice ran past its slot


class MomentsAndTails(LessonScene):
    def say(self, *animations: mn.Animation, run_time: float = 1.0, hold: float = 0.0) -> None:
        self.said = getattr(self, "said", -1) + 1
        super().say(*animations, run_time=run_time, hold=hold + SLOW.get(self.said, 0.0))

    def construct(self) -> None:
        self.shapes = overlays()
        self.add(mn.Text("Moments and tails", font_size=30, color=GH).to_corner(mn.UL))
        self.on: tuple[str, ...] = ()
        self.items: dict[tuple, mn.Mobject] = {}
        for i, items in enumerate(panels()):
            self.step(i, items)
        self.recap()

    def step(self, i: int, items: list[tuple]) -> None:
        now = SHOW.get(i, self.on)
        gone = [mn.FadeOut(self.shapes[n]) for n in self.on if n not in now]
        came = [mn.FadeIn(self.shapes[n]) for n in now if n not in self.on]
        keys = {(slot, item[0]): (slot, item) for slot, item in enumerate(items)}
        gone += [mn.FadeOut(self.items.pop(k)) for k in list(self.items) if k not in keys]
        for key, (slot, item) in keys.items():
            if key not in self.items:
                mob = make(item)
                mob.scale_to_fit_width(min(mob.width, RW))
                self.items[key] = mob.move_to([RX, TOP - 0.5 - slot * 1.05, 0])
                came.append(mn.FadeIn(self.items[key]))
        self.on = tuple(now)
        plan = [*gone, *came]
        if len(gone) > 4:
            plan = [mn.Succession(mn.AnimationGroup(*gone, run_time=0.3), mn.AnimationGroup(*came))]
        self.say(*plan, hold=self.hold(i))

    @staticmethod
    def hold(i: int) -> float:
        n = len(LINES[i].split())
        return 0.9 if n >= 30 else 0.4 if n >= 22 else 0.0

    def recap(self) -> None:
        mobs = [
            mn.VGroup(*map(make, x)).arrange(mn.DOWN, buff=0.15) if isinstance(x, list) else make(x)
            for x in CARDS
        ]
        for mob in mobs:
            mob.scale_to_fit_width(min(mob.width, 12.0))
        cards = mn.VGroup(*mobs).arrange(mn.DOWN, buff=0.35).move_to([0, 0.2, 0])
        shown = [self.shapes[n] for n in self.on] + list(self.items.values())
        self.say(
            mn.Succession(mn.FadeOut(*shown, run_time=0.3), mn.FadeIn(cards[0])),
            hold=self.hold(len(LINES) - 5),
        )
        for j, card in enumerate(cards[1:], start=len(LINES) - 4):
            self.say(mn.FadeIn(card), hold=self.hold(j))
        self.wait(1)
