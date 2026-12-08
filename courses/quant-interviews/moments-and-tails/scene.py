"""Step 21, Moments and tails: the video for the page in this folder (see `script.md`)."""

import re
from collections.abc import Callable
from fractions import Fraction as Fr
from math import comb, erf, exp, pi, sqrt
from pathlib import Path

import manim as mn
import numpy as np
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, LessonScene
from voice_track import script_lines

G = mn.VGroup
GH, IN, LV, MT, PK = GHOST, INK, LAVENDER, MINT, PEACH
LINES = script_lines(Path(__file__).parent)
A_DIST = {Fr(1): Fr(1, 2), Fr(-1): Fr(1, 2)}
B_DIST = {Fr(1, 3): Fr(9, 10), Fr(-3): Fr(1, 10)}
CX, SC, RX, RW, TOP = -3.0, 0.85, 3.5, 5.6, 3.4  # plot centre and unit, right-hand panel
YA, YB, HB = 1.3, -1.7, 1.8  # baselines of the A and B bars, bar height of probability one
Y0, HD = -0.8, 5.5  # baseline and height scale of the single-plot overlays
SLOW = {14: 0.5, 52: 1.1}  # extra seconds where the 4K voice ran past its slot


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


def pareto_moment(a: Fr, k: int) -> Fr | None:
    return a / (a - k) if k < a else None


def d(x: float, places: int = 3) -> str:
    return f"{x:.{places}f}"


EXCESS_B = float(kurtosis(B_DIST)) - 3
CALM_WILD = (Fr(9, 5), Fr(27), Fr(25, 3))  # variance, E[X^4], kurtosis of 9:1 mix of N(0,1), N(0,9)


COLOURS = {"i": IN, "p": PK, "m": MT, "g": GH}


def item(spec: str, text: str) -> tuple:
    math = spec[0] == "m"
    return "$" + text if math else text, int(spec[2:] or (34 if math else 28)), COLOURS[spec[1]]


def make(item: tuple) -> mn.MathTex | mn.Text:
    text, size, colour = item
    shape = mn.MathTex if text[0] == "$" else mn.Text
    return shape(text.removeprefix("$"), color=colour, font_size=size)


def px(u: float) -> float:
    return CX + u * SC


def w(text: str, x: float, y: float, colour: object = GH, size: int = 22) -> mn.Text:
    return make((text, size, colour)).move_to([x, y, 0])


def zaxis(y: float = Y0, label: str = "") -> G:
    nums = (w(str(u), px(u), y - 0.3, GH, 20) for u in range(-3, 4))
    name = [w(label, px(-3.9), y + 0.4, PK, 30)] if label else []
    return G(mn.Line([px(-3.5), y, 0], [px(3.5), y, 0], color=GH), *name, *nums)


def block(x: float, y: float, w: float, h: float, colour: object) -> mn.Rectangle:
    return mn.Rectangle(width=w, height=h, color=colour, fill_opacity=0.6, stroke_width=0).move_to(
        [x, y + h / 2, 0]
    )


def bars(dist: dict[Fr, Fr], y: float, colour: object, names: dict[float, str]) -> G:
    out = G()
    for x, p in dist.items():
        h = float(p) * HB
        out.add(
            block(px(float(x)), y, 0.35, h, colour),
            w(names[float(x)], px(float(x)), y + h + 0.25, colour, 20),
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


def shift(lo: float, k: float = 1.0) -> Callable[[float], float]:
    return lambda x: -5.6 + (x - lo) * k


tail_x, pareto_x = shift(3), shift(1, 0.75)


def overlays() -> dict[str, mn.VMobject]:
    xs = [px(-3.4 + k * 6.8 / 24) for k in range(25)]
    return {
        "axA": zaxis(YA, "A"),
        "axB": zaxis(YB, "B"),
        "barsA": bars(A_DIST, YA, MT, {1.0: "1/2", -1.0: "1/2"}),
        "barsB": bars(B_DIST, YB, PK, {1 / 3: "9/10 at 1/3", -3.0: "1/10 at -3"}),
        "mean": G(*(w("▲ mean 0", px(0.4), y - 0.6, PK, 20) for y in (YA, YB))),
        "far": w("one far bar", px(-2.2), YB + 0.8, PK, 22),
        "bell": G(zaxis(), curve(phi, -3.5, 3.5, IN, px)),
        "bellname": w("normal: skew 0, kurtosis 3", px(2.3), Y0 + 2.3, GH, 22),
        "tail": G(shade(-3.5, -3, PK), mn.DashedLine([px(-3), Y0, 0], [px(-3), Y0 + 1, 0], color=PK)),
        "tailnum": w("0.00135", px(-2.6), Y0 + 1.3, PK, 24),
        "binom": G(
            mn.Line([px(-3.5), Y0, 0], [px(3.5), Y0, 0], color=GH),
            *(block(xs[k], Y0, 0.2, 16 * comb(100, k) * 0.1**k * 0.9 ** (100 - k), PK) for k in range(25)),
            *(w(str(k), xs[k], Y0 - 0.3, GH, 20) for k in (0, 10, 20)),
            w("L = loss days out of 100", px(2.0), Y0 + 2.2, PK, 22),
        ),
        "mix": G(
            zaxis(),
            curve(phi, -3.5, 3.5, MT, px),
            curve(lambda u: phi(u / 3) / 3, -3.5, 3.5, PK, px),
            w("calm", px(0.9), Y0 + 2.4, MT, 22),
            w("wild", px(2.4), Y0 + 1.1, PK, 22),
        ),
        "tails": G(
            mn.Line([tail_x(3), Y0, 0], [tail_x(8), Y0, 0], color=GH),
            *(w(str(x), tail_x(x), Y0 - 0.3, GH, 20) for x in range(3, 9)),
            curve(lambda x: 60 / HD * (phi(x / sqrt(1.8)) / sqrt(1.8)), 3, 8, MT, tail_x),
            curve(lambda x: 60 / HD * (0.9 * phi(x) + 0.1 * (phi(x / 3) / 3)), 3, 8, LV, tail_x),
            w("same variance 1.8: normal", tail_x(5.6), Y0 + 1.4, MT, 22),
            w("mixture: heavier past 3.7", tail_x(5.6), Y0 + 0.9, LV, 22),
            w("far tails, magnified", tail_x(4.0), Y0 + 2.3, GH, 22),
        ),
        "pareto": G(
            mn.Line([pareto_x(1), Y0, 0], [pareto_x(8), Y0, 0], color=GH),
            *(w(str(x), pareto_x(x), Y0 - 0.3, GH, 20) for x in range(1, 9)),
            curve(lambda x: 1.5 * x**-2.5 / HD * 1.5, 1, 8, PK, pareto_x),
            w("heavy tail", pareto_x(4.5), Y0 + 1.2, PK, 22),
        ),
    }


SHOW_TEXT = (
    "0:;1:axA barsA;2:AB;6:AB mean far;9:AB;17:bell;25:bell bellname;27:bell bellname tail;"
    "30:bell bellname tail tailnum;37:binom;38:mix;43:tails;45:pareto;51:AB"
).replace("AB", "axA axB barsA barsB")
SHOW = {int(k): v.split() for k, v in (e.split(":") for e in SHOW_TEXT.split(";"))}
# One panel per `//`, items split by `;;`: kind (m maths or t text, then i ink, p peach, m mint, g ghost),
# size, `:`, text; `^k` repeats the first k items of the panel before; `@x` is a computed number.
PANELS = r"""
tp34:same mean, same sd ;; tg:one wins nine days in ten ;; ti:what else do you ask?
 // mm30:A:\ {+1}\ \text{or}\ {-1},\ \text{chance } \frac{1}{2} \text{ each} // ^1
 ;; mp30:B:\ +\frac{1}{3}\ \text{w.p.}\ \frac{9}{10},\ -3\ \text{w.p.}\ \frac{1}{10}
 // mi36:E[X] = 0,\ \operatorname{Var}(X) = 1 ;; tg:the same for A and B ;; tp:which would you rather run?
 // ti:1. the numbers after the spread ;; tm:2. measure them against the normal ;; tp:3. ask if they exist
 // tm30:A: two equal bars ;; tg:the left mirrors the right // tp30:B: a tall bar at 1/3
 ;; tp30:a small bar far out at -3 ;; tg:the mean balances at 0 // ti:the sd squares distances
 ;; tg:one far bar can cost as much ;; tg:as many near ones // tp30:does it lean to one side? ;; tp:skewness
 ;; tm30:how heavy is the far end? ;; tm:kurtosis // mi:\mu = E[X],\ \sigma = \text{sd}
 ;; mp36:\sigma^2 = E[(X-\mu)^2] ;; tg24:variance, step 20
 // mp:\text{skewness} = \frac{E[(X-\mu)^3]}{\sigma^3} ;; tg24:sign kept: a far loss is negative // ^1
 ;; mp:\text{kurtosis} = \frac{E[(X-\mu)^4]}{\sigma^4} ;; tg24:fourth powers: far values dominate
 // ti:each is an average of g(X) ;; tg24:LOTUS, step 13 ;; mp36:\sum_x g(x)\,P(X = x)
 // tg:B: mean 0, sigma 1 ;; mi30:E[X^3] = \frac{9}{10}\cdot\frac{1}{27} - \frac{1}{10}\cdot 27
 ;; mp36:= -\frac{8}{3} // ^1 ;; mi30:E[X^4] = \frac{9}{10}\cdot\frac{1}{81} + \frac{1}{10}\cdot 81
 ;; mp36:= \frac{73}{9} \approx @ku // tg:A: values at distance 1 ;; mi36:E[X^3] = 0,\quad E[X^4] = 1
 ;; tm30:skewness 0, kurtosis 1 // tg:skewness, kurtosis ;; mm40:A:\ \ 0,\ \ 1
 ;; mp36:B:\ -\frac{8}{3},\ \frac{73}{9} \approx 8.1 // ti30:the yardstick: the normal // ^1
 ;; mp40:M(t) = E[e^{tX}] ;; tg24:t: a number we choose // mi36:e^{tX} = \sum_k \frac{t^k X^k}{k!} // ^1
 ;; mp32:E[X^k] = k!\cdot\text{coeff. of } t^k // mp38:Z:\ M(t) = e^{t^2/2}
 ;; tg24:stated here; the book derives it // ^2
 ;; mi32:1 + \frac{t^2}{2} + \frac{t^4}{8} + \frac{t^6}{48} + \cdots // mp36:E[Z^4] = 4!\cdot\frac{1}{8} = 3
 ;; mi:E[Z^6] = 6!\cdot\frac{1}{48} = 15 // tg:series: only even powers ;; tm30:odd moments 0: skewness 0
 ;; tg:rescaling: kurtosis same // tm30:normal: skewness 0, kurtosis 3 ;; mp38:B:\ @ku > 3 ;; mm38:A:\ 1 < 3
 // ti30:excess = kurtosis - 3 ;; mp40:B:\ \frac{46}{9} // ti30:-3 is a 3σ day for B // ^1
 ;; mp40:\frac{1}{10} \times 250 = 25 ;; tg:days a year // mi34:P(|Z| > 3) = @out
 ;; tg24:step 19: 99.7% within 3σ // ^1 ;; mp38:P(Z < -3) = @bp // mp36:250 \times @bp = @e250
 ;; ti30:a third of a day ;; mp34:\frac{25}{0.3375} \approx @r // ti30:n independent days
 ;; tg24:third central moments add ;; mp:\text{skewness} \to \frac{\text{skewness}}{\sqrt{n}}
 // mi32:m_4(\text{sum}) = n\,m_4 + 3n(n-1)\sigma^4 // ^1 ;; mp38:\text{excess} \to \frac{\text{excess}}{n}
 // tg:B over 100 days ;; mi:\text{sd} = 10 ;; mp32:\text{skewness} = \frac{-8/3}{10} = @sk // ^1
 ;; mp32:\text{excess} = \frac{46}{900} = @ex ;; tm30:nearly normal
 // mi:\text{total} = \frac{100}{3} - \frac{10}{3}L ;; tg24:L = number of loss days ;; tp:each one: down 10/3
 ;; tm26:sums look normal, one bad day still bad // tg32:calm day: N(0, 1) // ^1
 ;; tp:wild day, 1 in 10: N(0, 9) ;; tg:every day is normal // mi:\operatorname{Var} = 0.9 + 0.9 = @v9
 // mi:E[X^4] = 3\sigma^4:\ 3,\ 243 // mp32:E[X^4] = 0.9\cdot 3 + 0.1\cdot 243 = @f4
 // mp36:\frac{27}{1.8^2} = @km = \frac{25}{3} ;; tg26:excess 16/3 ;; tm26:normal, same variance: 3
 // ti32:do the moments exist? // mp36:P(X > x) = x^{-3/2},\ x \ge 1 ;; ti30:do the moments exist? // ^1
 ;; mi:f(x) = a\,x^{-a-1},\ a = \frac{3}{2} // ^2 ;; mi30:E[X^k] = \int_1^\infty a\,x^{k-a-1}\,dx
 // mp36:E[X^k] = \frac{a}{a-k}\ \text{if } k < a ;; mm38:E[X] = @pm // mp40:E[X^2] = \infty
 ;; tg26:no variance, no sd, no skewness // tg:a sample variance keeps jumping
 ;; tm:exponent 6: finite variance // tg:same mean, same sd: ;; ti30:look at the third and fourth
 ;; ti30:central moments // mm36:A:\ 0,\ 1 ;; mp36:B:\ -\frac{8}{3},\ \frac{73}{9} ;; mi:\text{normal: } 0,\ 3
 // tp30:B wins often, loses big ;; ti:ask whether the moments exist
"""


def panels(src: str = PANELS) -> list[list[tuple]]:
    n3, kurt = big_phi(-3), d(float(kurtosis(B_DIST)), 1)
    nums = {"ku": kurt, "sk": d(sum_skewness(skewness(B_DIST), 100)), "out": d(outside(3), 4), "bp": d(n3, 5)}
    nums |= {"e250": d(250 * n3, 4), "r": d(25 / (250 * n3), 0), "ex": d(sum_excess(EXCESS_B, 100))}
    nums |= {"v9": d(CALM_WILD[0], 1), "f4": int(CALM_WILD[1]), "km": d(CALM_WILD[2], 1)}
    nums |= {"pm": int(pareto_moment(Fr(3, 2), 1))}
    out = []
    for chunk in src.replace("\n", "").strip().split(" // "):
        out.append(row := [])
        for part in chunk.split(" ;; "):
            spec, _, text = part.partition(":")
            text = re.sub(r"@(\w+)", lambda x: str(nums[x[1]]), text)
            row += out[-2][: int(spec[1:])] if spec[0] == "^" else [item(spec, text)]
    return out


CARDS = panels(r"""
mp32:\frac{E[(X-\mu)^3]}{\sigma^3},\ \ \frac{E[(X-\mu)^4]}{\sigma^4}\ \text{(skew, kurt.)}
 // mm:A:\ 0,\ 1\ \ \ B:\ -\frac{8}{3},\ \frac{73}{9}\ \ \ \text{normal: } 0,\ 3
 // ti26:n copies: skewness ÷ √n, excess kurtosis ÷ n; a mix of volatilities is fat-tailed
 // mp:E[X^k] = \frac{a}{a-k}\ \text{only if } k < a ;; tg26:a ≤ 2: no variance
 // tg26:page: binomial shape, problems · drill: timed set
""")


class MomentsAndTails(LessonScene):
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
        return (0.9 if n >= 30 else 0.4 if n >= 22 else 0.0) + SLOW.get(i, 0.0)

    def recap(self) -> None:
        mobs = [G(*map(make, x)).arrange(mn.DOWN, buff=0.15) for x in CARDS]
        for mob in mobs:
            mob.scale_to_fit_width(min(mob.width, 12.0))
        cards = G(*mobs).arrange(mn.DOWN, buff=0.35).move_to([0, 0.2, 0])
        shown = [self.shapes[n] for n in self.on] + list(self.items.values())
        first = mn.Succession(mn.FadeOut(*shown, run_time=0.3), mn.FadeIn(cards[0]))
        for j, anim in enumerate([first, *map(mn.FadeIn, cards[1:])], start=len(LINES) - 5):
            self.say(anim, hold=self.hold(j))
        self.wait(1)
