"""Step 35, Jensen and Cauchy-Schwarz: the video for the page in this folder (see `script.md`)."""

import math
import re
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

import manim as mn
import video_style as vs
from voice_track import script_lines

N, G, P, M, L, X = vs.INK, vs.GHOST, vs.PEACH, vs.MINT, vs.LAVENDER, vs.INCORRECT
DICE, PANEL, GRAPH = range(1, 7), 3.6, mn.LEFT * 3.4 + mn.DOWN * 0.4
AXES, COL = {"color": G, "tip_width": 0.15}, {"I": N, "G": G, "P": P, "M": M, "L": L, "X": X}


def die_variance() -> Fraction:
    return Fraction(sum(d * d for d in DICE), 6) - Fraction(sum(DICE), 6) ** 2


def diff_counts() -> dict[int, int]:
    return dict(sorted(Counter(abs(a - b) for a, b in product(DICE, DICE)).items()))


def mean_abs_diff() -> Fraction:
    return Fraction(sum(abs(a - b) for a, b in product(DICE, DICE)), 36)


def mean_s() -> float:
    return float(mean_abs_diff()) / math.sqrt(2)


def sigma() -> float:
    return math.sqrt(die_variance())


def c4(n: int) -> float:
    """E[s] / sigma for normal data of size n."""
    return math.sqrt(2 / (n - 1)) * math.gamma(n / 2) / math.gamma((n - 1) / 2)


def shortfall(n: int) -> float:
    return (1 - c4(n)) * 100


def mean_reciprocal() -> Fraction:
    return sum(Fraction(1, d) for d in DICE) / 6


def reciprocal_mean() -> Fraction:
    return 1 / Fraction(sum(DICE), 6)


def path_counts() -> dict[int, int]:
    return {k: math.comb(10, k) for k in range(11)}


def log_mean() -> float:
    return 0.5 * math.log(0.75)


def five_ups() -> float:
    return 0.75**5


def share_above() -> Fraction:
    above = sum(c for k, c in path_counts().items() if Fraction(3, 2) ** k * Fraction(1, 2) ** (10 - k) > 1)
    return Fraction(above, 2**10)


def call_pay(low: int, high: int, strike: int = 100) -> Fraction:
    return Fraction(max(low - strike, 0) + max(high - strike, 0), 2)


def call_at(low: int, high: int, strike: int = 100) -> Fraction:
    return Fraction(max(Fraction(low + high, 2) - strike, 0))


def mean_abs_dev_die() -> Fraction:
    return sum(abs(Fraction(d) - Fraction(7, 2)) for d in DICE) / 6


def lognormal_mean() -> float:
    return math.exp(0.2**2 / 2)


def cov_bound(var_x: int = 4, var_y: int = 9) -> float:
    return math.sqrt(var_x * var_y)


def frac(f: Fraction) -> str:
    return rf"\frac{{{f.numerator}}}{{{f.denominator}}}" if f.denominator > 1 else str(f.numerator)


def number(token: re.Match) -> str:
    """The value of a row's '@function.arg.arg:format' token: a fraction in maths, or a formatted number."""
    name, args, fmt = token.groups()
    value = globals()[name](*(int(a) for a in args.split(".") if a))
    return format(float(value), fmt) if fmt else frac(Fraction(value))


def spec(src: str) -> mn.Mobject:
    """A mobject from 'kind colour y size x source' (kind m: maths, t: text; x 0: centred)."""
    kind, colour, y, size, x, text = src.split(" ", 5)
    mob = (mn.MathTex if kind == "m" else mn.Text)(text, color=COL[colour], font_size=int(size))
    mob.scale_to_fit_width(min(mob.width, 12.5 if float(x) == 0 else 6.4))
    mob.move_to(mn.RIGHT * float(x) + mn.UP * float(y)).tag = "p"
    return mob


def tag(text: str, colour: object, near: object, side: object = mn.DOWN, size: int = 26) -> mn.MathTex:
    mob = mn.MathTex(text, color=colour, font_size=size).next_to(near, side, 0.15)
    mob.tag = "a"
    return mob


def axes(x_range: list, y_range: list, height: float = 4.0) -> mn.Axes:
    return mn.Axes(x_range, y_range, 5.6, height, axis_config=AXES).move_to(GRAPH)


def graph(f: object, size: tuple[float, float], pair: tuple[float, float], names: tuple[str, ...]) -> list:
    """Parts of a Jensen picture: axes and curve, feet, payouts and chord, chord middle, g of the mean."""
    (x_max, y_max), (a, b) = size, pair
    ax, mid = axes([0, x_max, x_max // 6 or 1], [0, y_max, y_max]), (a + b) / 2
    named = [(n, c, x) for n, c, x in zip(names, (L, L, M), (a, b, mid), strict=True) if n]
    feet = [tag(n, c, ax.c2p(x, 0)) for n, c, x in named]
    feet += [mn.DashedLine(ax.c2p(x, 0), ax.c2p(x, f(x)), color=G, dash_length=0.1) for _, _, x in named]
    dots = [mn.Dot(ax.c2p(x, f(x)), radius=0.1, color=L) for x in (a, b)]
    centre = mn.Dot(ax.c2p(mid, (f(a) + f(b)) / 2), radius=0.11, color=P)
    chord = mn.VGroup(*dots, mn.Line(ax.c2p(a, f(a)), ax.c2p(b, f(b)), color=P), centre)
    base = mn.Dot(ax.c2p(mid, f(mid)), radius=0.11, color=M)
    return [mn.VGroup(ax, ax.plot(f, x_range=[0, x_max], color=N)), mn.VGroup(*feet), chord, centre, base, ax]


def bars(values: list[float], names: list[str], colours: list, scale: float, width: float = 0.5) -> mn.VGroup:
    out = mn.VGroup()
    for i, (v, n, c) in enumerate(zip(values, names, colours, strict=True)):
        bar = mn.Rectangle(
            width=width, height=max(v * scale, 0.02), color=c, fill_opacity=0.85, stroke_width=0
        )
        bar.move_to(mn.RIGHT * (i - (len(values) - 1) / 2) * (width + 0.15) + mn.DOWN * 1.9, mn.DOWN)
        out.add(
            bar, tag(n, G, bar, size=28), mn.Text(f"{v:g}", font_size=24, color=N).next_to(bar, mn.UP, 0.08)
        )
    return out


def tangent(ax: mn.Axes, end: float) -> mn.Mobject:
    return ax.plot(lambda x: 9 + 6 * (x - 3), x_range=[1.5, end], color=L)


ROWS = {
    "question": r"""
* p ;; m M 1.4 44 0 E[s^2] = \sigma^2\quad (\text{divide by } n - 1)
;; m P -0.2 52 0 s = \sqrt{s^2}\quad E[s] = \sigma\ ?
- p ;; t I -1.5 36 0 which way is s off? ;; t G -2.3 28 0 step 22 promised: Jensen, chapter 10
p p ;; t P 1.4 34 0 1.  a picture of why a curve bends an average ;; t I 0.5 34 0 2.  a proof
;; t M -0.4 34 0 3.  two dice to check it
- p ;; t L -1.7 32 0 then Cauchy–Schwarz: can Cov = 7 when Var X = 4, Var Y = 9?
""",
    "intuition": r"""
* a ;; t I 1.8 28 3.6 X = 1 or 5, equally likely: average 3
- a ;; m P 0.9 46 3.6 \frac{1 + 25}{2} = 13
- a ;; m M -0.1 46 3.6 g(3) = 9
- a ;; t L -0.9 30 3.6 convex: above each tangent line ;; t P -1.6 30 3.6 so the chord is above the curve
p p ;; m P 1.2 46 3.6 E[g(X)] \ge g(E[X]) ;; m I 0.1 40 3.6 13 - 9 = 4 = \operatorname{Var}(X)
* a ;; t L 1.8 32 3.6 concave: a cap ;; m P 0.9 46 3.6 E[g(X)] \le g(E[X])
;; t P 0.1 30 3.6 orange dot: average of g ;; t M -0.6 30 3.6 green dot: g of the average
;; t M -1.4 30 3.6 g = square root is a cap
- p ;; t G -2.2 28 3.6 two points are not a proof: next, the proof
""",
    "proof": r"""
* a ;; t L 1.8 30 3.6 tangent at μ, slope g′(μ)
- a ;; m P 0.8 44 3.6 g(X) \ge g(\mu) + g'(\mu)\,(X - \mu)
- p ;; m I -0.3 40 3.6 E[g(X)] \ge g(\mu) + g'(\mu)\,E[X - \mu]
- p ;; m M -1.3 46 3.6 E[X - \mu] = 0
p p ;; m P 1.4 46 3.6 E[g(X)] \ge g(\mu) = g(E[X]) ;; t I 0.4 34 3.6 Jensen's inequality
- p ;; t G -0.5 26 3.6 equality: g straight on X's values, or X constant
;; t L -1.3 30 3.6 concave: every sign flips
* a ;; m P 0.8 42 3.6 E[s] = E\big[\sqrt{s^2}\big] \le \sqrt{E[s^2]} = \sigma
;; t I -0.3 28 3.6 s² averages σ²; the root is concave
- p ;; t P -1.3 36 3.6 s runs low on average ;; t G -2.1 28 3.6 strictly, unless s is constant
""",
    "dice": r"""
* p ;; t I 1.8 34 0 two fair dice: n = 2
;; m M 0.5 48 0 \sigma^2 = @die_variance,\ \ \sigma \approx @sigma:.3f
- p ;; m P -0.7 46 0 s^2 = \frac{(x-y)^2}{2} ;; m P -1.8 46 0 s = \frac{|x-y|}{\sqrt 2}
p b ;; t G 1.7 28 0 pairs with |x − y| = 0, 1, …, 5
;; m I -3.0 36 0 0 \cdot 6 + 1 \cdot 10 + \dots + 5 \cdot 2 = 70
bp p ;; m I 1.3 44 -3.4 E|x-y| = \frac{70}{36} = @mean_abs_diff
;; m P -0.2 44 -3.4 E[s] = \frac{35}{18\sqrt 2} \approx @mean_s:.3f
- b ;; t I 1.9 24 3.6 low, though s² averages 35/12
* p ;; m I 1.0 50 0 n = 5:\ \ \frac{E[s]}{\sigma} = @c4.5:.2f
;; m I -0.4 50 0 n = 30:\ \ \frac{E[s]}{\sigma} = @c4.30:.3f
- p ;; t P -1.7 38 0 @shortfall.5:.0f% short ;; t M -2.6 32 0 under 1% short: nobody corrects it
""",
    "checks": r"""
* p ;; t P 2.5 34 0 direction check: which way does it err?
- p ;; m I 1.6 44 0 E[1/X] \ge 1/E[X]\quad (X > 0) ;; t G 0.8 28 0 step 27: exchange-rate paradox
- p ;; m P -0.2 40 0 E[e^R] = e^{0.02} = @lognormal_mean:.4f ;; t G -0.9 26 0 R normal: mean 0, σ = 0.2
- p ;; m M -1.8 40 0 e^{E[R]} = e^0 = 1
* p ;; m I 0.8 52 0 E[\log W] \le \log E[W]\quad (W > 0) ;; t G -0.2 30 0 the logarithm is concave
* a ;; m P 1.0 46 3.6 E\left[\frac{1}{X}\right] = @mean_reciprocal \approx @mean_reciprocal:.3f
- a ;; m M -0.4 46 3.6 \frac{1}{E[X]} = @reciprocal_mean \approx @reciprocal_mean:.3f
p p ;; m I 0.6 44 3.6 E[X] = 2 \Rightarrow E[1/X] \ge 1/2
;; m X -0.7 44 3.6 E[1/X] = 1/3:\ \text{impossible}
""",
    "drag": r"""
* p ;; t I 2.2 28 0 wealth × 1.5 or × 0.5 each year, independent each year
;; m M 0.9 44 0 E[\text{multiple}] = \frac{1.5 + 0.5}{2} = 1,\quad E[W_{10}] = 1
- p ;; m P -0.5 40 0 E[\ln \text{multiple}] = \frac{1}{2}\ln 1.5 + \frac{1}{2}\ln 0.5
- p ;; m P -1.6 40 0 = \frac{1}{2}\ln 0.75 = @log_mean:.3f
p b ;; m P 2.0 46 -3.4 0.75^5 = @five_ups:.3f ;; t G 1.3 28 -3.4 5 ups, 5 downs
;; t G -3.6 22 0 number of ups in ten years
- b ;; t G 2.8 26 0 each bar: the paths with that many ups (1,024 in all)
- b ;; m M 2.1 46 3.4 @share_above \approx @share_above:.3f
;; t M 1.3 28 3.4 of the paths end above the start
- b ;; m M 0.6 40 3.4 120 + 45 + 10 + 1 = 176\ \text{of}\ 1024
""",
    "option": r"""
* a ;; t I 1.8 28 3.6 call struck at 100: pays max(S − 100, 0)
- a ;; m P 0.6 46 3.6 E[\text{pay}] = \frac{0 + 20}{2} = @call_pay.80.120
;; m M -0.5 46 3.6 \text{pay at 100} = @call_at.80.120
* a ;; m P 0.6 46 3.6 \frac{0 + 10}{2} = @call_pay.90.110\ \ \text{against}\ \ @call_at.90.110
""",
    "cauchy": r"""
* p ;; t P 2.0 36 0 Var X = 4, Var Y = 9: can Cov(X, Y) = 7?
- p ;; m I 0.6 44 0 0 \le E\big[(X - tY)^2\big]\quad \text{for every } t
- p ;; m I -0.6 44 0 = E[X^2] - 2t\,E[XY] + t^2 E[Y^2]
* a ;; t P 1.9 28 3.6 never negative: touches the axis at most once ;; m L 1.1 40 3.6 a t^2 + b t + c
- p ;; m G 0.3 36 3.6 a = E[Y^2],\ b = -2E[XY],\ c = E[X^2] ;; m I -0.5 44 3.6 b^2 - 4ac \le 0
- p ;; m I -1.3 40 3.6 4E[XY]^2 - 4E[X^2]E[Y^2] \le 0
- p ;; m P -2.1 46 3.6 E[XY]^2 \le E[X^2]\,E[Y^2] ;; t I -2.9 34 3.6 Cauchy–Schwarz
* p ;; m P 0.8 46 0 \operatorname{Cov}(X, Y)^2 \le \operatorname{Var}(X)\operatorname{Var}(Y)
;; m G -0.4 34 0 X - \mu_X\ \text{and}\ Y - \mu_Y
- p ;; m M -1.5 46 0 |\operatorname{Cov}| \le \sigma_X \sigma_Y \iff -1 \le \rho \le 1
- p ;; t G -2.5 26 0 step 24 got this from a variance of a sum; this is the general form
""",
    "uses": r"""
* a ;; m I 2.0 46 0 \sigma_X \sigma_Y = 2 \cdot 3 = @cov_bound:g
;; m X 0.8 46 0 \operatorname{Cov} = 7 \Rightarrow \rho = \frac{7}{6} > 1
;; t M -2.2 28 0 allowed: −1 to 1
* p ;; m P 1.8 48 0 X \to |X - \mu|,\quad Y \to 1
- p ;; m P 0.6 46 0 \big(E|X - \mu|\big)^2 \le \operatorname{Var}(X) \cdot 1
;; m G -0.4 34 0 E|X - \mu| = \text{mean absolute deviation}
- p ;; t I -1.3 32 0 mean absolute deviation ≤ standard deviation
- p ;; m I -2.4 44 0 \text{a die: } @mean_abs_dev_die:g < @sigma:.3f
* p ;; t I 1.0 36 0 reported: mean abs. deviation 2.1%, daily sd 1.9%
;; m X -0.3 52 0 2.1 > 1.9\ \ \text{impossible}
""",
    "back": r"""
* p ;; t I 2.0 34 0 is the sample standard deviation unbiased for σ?
;; m P 0.6 44 0 \text{No: } s^2 \text{ is unbiased and } \sqrt{\ }\text{ is concave}
- p ;; m M -0.8 50 0 E[s] \le \sqrt{E[s^2]} = \sigma ;; t I -1.8 34 0 s underestimates σ on average
- p ;; m P -2.8 42 0 @mean_s:.3f\ \text{against}\ @sigma:.3f
;; t G -3.5 26 0 normal: 6% short at n = 5, under 1% at n = 30
""",
    "recap": r"""
* p ;; m P 2.0 40 0 E[g(X)] \ge g(E[X]) \text{ for convex } g;\ \text{ proof: a tangent line}
- p ;; t I 0.8 32 0 read the direction first: reciprocal, volatility drag, a call
- p ;; m L -0.4 46 0 E[XY]^2 \le E[X^2]\,E[Y^2]
- p ;; m M -1.3 42 0 |\operatorname{Cov}| \le \sigma_X\sigma_Y,\ \ -1 \le \rho \le 1
;; t M -2.0 30 0 mean absolute deviation ≤ standard deviation
- p ;; t G -3.0 28 0 page: no demo. chapter drill: all 36 pairs, all 1,024 paths, timed set
""",
}


class JensenCauchySchwarz(vs.LessonScene):
    def construct(self) -> None:
        self.script, self.count, self.work = script_lines(Path(__file__).parent), 0, []
        self.add(mn.Text("Jensen and Cauchy–Schwarz", font_size=30, color=G).to_corner(mn.UL))
        for name in ROWS:
            getattr(self, name, self.plain)(name)
        self.wait(1)

    def plain(self, name: str, extras: dict[int, list] | None = None) -> None:
        """Say each row of ROWS[name]: fade tags out, `extras[row]` and specs in."""
        rows = ROWS[name].strip().replace("\n;; ", " ;; ").split("\n")
        for i, row in enumerate(rows):
            head, *specs = row.split(" ;; ")
            drop, tag_name = head.split()
            specs = [re.sub(r"@(\w+)((?:\.\d+)*)(?::([\w.]+))?", number, s) for s in specs]
            self.show(drop.strip("-"), tag_name, *(extras or {}).get(i, []), *map(spec, specs))

    def show(self, drop: str, name: str, *mobs: mn.Mobject) -> None:
        for mob in mobs:
            mob.tag = getattr(mob, "tag", name)
        anims = [mn.FadeIn(mob) for mob in mobs]
        gone = [w for w in self.work if "*" in drop or w.tag in drop]
        if gone:
            anims = [mn.Succession(mn.FadeOut(mn.VGroup(*gone), run_time=0.3), mn.AnimationGroup(*anims))]
            self.work = [w for w in self.work if w not in gone]
        self.work.extend(mobs)
        words, self.count = len(self.script[self.count].split()), self.count + 1
        self.say(*anims, hold=0.4 * (words > 22) + 0.5 * (words > 25) + 0.81 * (self.count == 45))

    def intuition(self, name: str) -> None:
        parts, cap = (
            graph(lambda x: x * x, (5.5, 32), (1, 5), ("1", "5", "3")),
            graph(math.sqrt, (6, 3), (1, 5), "153"),
        )
        axes_, feet, pts, mid, base, ax = parts
        capped = [*cap[:3], cap[4]]
        extras = {
            0: [axes_, feet],
            1: [pts, tag("13", P, mid, mn.UP, 30)],
            2: [base, tag("9", M, base, mn.RIGHT, 30)],
        }
        self.plain(name, {**extras, 3: [tangent(ax, 4.7)], 5: capped})

    def proof(self, name: str) -> None:
        axes_, feet, _, _, base, ax = graph(lambda x: x * x, (5.5, 32), (1.4, 4.6), ("", "X", r"\mu"))
        spots = ((4.6**2, N), (9 + 6 * 1.6, L))
        dots = mn.VGroup(*(mn.Dot(ax.c2p(4.6, y), radius=0.1, color=c) for y, c in spots))
        cap = graph(math.sqrt, (6, 3), (1, 5), ("", "", r"\sigma^2"))
        self.plain(name, {0: [axes_, feet, base, tangent(ax, 5.2)], 1: [dots], 6: [cap[0], cap[1], cap[4]]})

    def dice(self, name: str) -> None:
        counts, names = diff_counts(), ["E[s]", r"\sigma"]
        shown = bars(list(counts.values()), [str(d) for d in counts], [L] * 6, 0.25, 0.7)
        both = bars([round(mean_s(), 3), round(sigma(), 3)], names, [P, M], 1.5, 1.0)
        self.plain(name, {2: [shown], 4: [both.move_to(mn.RIGHT * PANEL + mn.DOWN * 1.3)]})

    def checks(self, name: str) -> None:
        hi, ax = mean_reciprocal(), axes([0, 7, 1], [0, 1.2, 1.2], 3.6)
        dots = [mn.Dot(ax.c2p(d, 1 / d), radius=0.09, color=L) for d in DICE]
        dots += [tag(str(d), G, ax.c2p(d, 0)) for d in DICE]
        level = mn.DashedLine(ax.c2p(0, float(hi)), ax.c2p(7, float(hi)), color=P)
        recip, spot = (
            ax.plot(lambda x: 1 / x, x_range=[0.8, 7], color=N),
            mn.Dot(ax.c2p(3.5, 1 / 3.5), color=M),
        )
        self.plain(name, {5: [ax, recip, *dots, level], 6: [spot]})

    def drag(self, name: str) -> None:
        paths = path_counts()
        colours = [M if k >= 7 else G for k in paths]
        chart = bars(list(paths.values()), [str(k) for k in paths], colours, 0.012, 0.4).move_to(
            mn.DOWN * 1.1
        )
        self.plain(name, {3: [chart, mn.SurroundingRectangle(chart[15], color=P, buff=0.05)]})

    def option(self, name: str) -> None:
        def pay(x: float) -> float:  # the call struck at 100, with S drawn as S - 60
            return max(x - 40, 0)

        wide, tight = (
            graph(pay, (70, 30), (20, 60), ("80", "120", "100")),
            graph(pay, (70, 30), (30, 50), ("90", "110", "100")),
        )
        label = tag(f"{call_pay(80, 120)}", P, wide[3], mn.UP, 30)
        label2 = tag(f"{call_pay(90, 110)}", P, tight[3], mn.UP, 30)
        self.plain(name, {0: [*wide[:3], wide[4]], 1: [label], 2: [*tight[:3], tight[4], label2]})

    def cauchy(self, name: str) -> None:
        ax = axes([0, 4, 1], [0, 3, 3], 3.4)
        curve = ax.plot(lambda s: 0.5 * (s - 2) ** 2 + 0.4, x_range=[0, 4], color=P)
        self.plain(name, {3: [ax, curve, tag("t", G, ax.c2p(4, 0))]})

    def uses(self, name: str) -> None:
        line = mn.NumberLine([-2, 2, 1], length=8, color=G, include_numbers=True, font_size=26)
        line.move_to(mn.DOWN)
        ok, mark = (
            mn.Line(line.n2p(-1), line.n2p(1), color=M, stroke_width=8),
            mn.Dot(line.n2p(7 / 6), color=X),
        )
        self.plain(name, {0: [line, ok, mark, tag(r"\frac{7}{6}", X, mark, mn.UP, 34)]})
