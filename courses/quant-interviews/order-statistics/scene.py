"""Step 30, Order statistics: the video for the page in this folder (see `script.md`)."""

import random
from fractions import Fraction
from functools import cache
from itertools import pairwise
from math import erf, exp, factorial, pi, sqrt
from pathlib import Path

import manim as mn
import video_style as vs
from voice_track import script_lines

LINES = script_lines(Path(__file__).parent)
RUNS, SIM_SEED, N, LEFT, WIDTH = 20000, 11, 4, -5.5, 11.0
COLOURS = {"I": vs.INK, "G": vs.GHOST, "P": vs.PEACH, "M": vs.MINT, "L": vs.LAVENDER, "N": vs.PINK}
PIECES = "PLMNIG"  # colours of consecutive pieces
EXPS = [0.35, 0.9, 1.1, 0.6]  # four exponential draws on screen: the pieces of the long stick


def draws(seed: int, n: int) -> list[float]:
    gen = random.Random(seed)  # noqa: S311 - seeded on purpose
    return sorted(gen.random() for _ in range(n))


def sim_means(n: int) -> list[float]:
    gen, sums = random.Random(SIM_SEED), [0.0] * n  # noqa: S311
    for _ in range(RUNS):
        for i, x in enumerate(sorted(gen.random() for _ in range(n))):
            sums[i] += x
    return [s / RUNS for s in sums]


def mean_kth(k: int, n: int) -> Fraction:
    return Fraction(k, n + 1)


def density(k: int, n: int, x: float) -> float:
    ways = factorial(n) // (factorial(k - 1) * factorial(n - k))
    return ways * x ** (k - 1) * (1 - x) ** (n - k)


def harmonic(n: int) -> Fraction:
    return sum((Fraction(1, j) for j in range(1, n + 1)), Fraction(0))


def normal_max_mean(n: int, steps: int = 8000) -> float:
    xs = [-8 + 16 * (i + 0.5) / steps for i in range(steps)]
    cdf = [0.5 * (1 + erf(x / sqrt(2))) for x in xs]
    return (
        sum(x * n * exp(-x * x / 2) / sqrt(2 * pi) * c ** (n - 1) for x, c in zip(xs, cdf, strict=True))
        * 16
        / steps
    )


FUNCS = {
    "x2": lambda x: x**2,
    "x4": lambda x: x**4,
    "m4": lambda x: (1 - x) ** 4,
    "med": lambda x: 6 * x * (1 - x),
}
FUNCS |= {f"d{k}": (lambda x, k=k: density(k, N, x)) for k in range(1, 5)}


def fl(text: str) -> float:
    return float(Fraction(text))


def parts(arg: str) -> list[float]:
    return [fl(v) for v in arg.split(",")]


def at(v: float, y: float) -> list[float]:
    return [LEFT + WIDTH * v, y, 0]


def parse(spec: str) -> mn.MathTex | mn.Text:
    text = spec.removeprefix("$")
    size, words = text[1:].split(" ", 1)
    shape = mn.MathTex if spec[0] == "$" else mn.Text
    return shape(words, color=COLOURS[text[0]], font_size=int(size))


def label(text: str, colour: str, size: str) -> mn.Mobject:
    return parse(f"{'$' * text.startswith('$')}{colour}{size} {text.lstrip('$')}".replace("~", " "))


def stick(y: float, left: str = "0", right: str = "1") -> list[mn.Mobject]:
    ticks = [mn.Line(at(v, y - 0.1), at(v, y + 0.1), color=vs.GHOST) for v in (0, 1)]
    names = [label(e, "G", "22").move_to(at(v, y - 0.4)) for v, e in ((0, left), (1, right))]
    return [mn.Line(at(0, y), at(1, y), color=vs.GHOST), *ticks, *names]


PANELS = [
    "I30 four independent uniform numbers on (0, 1) ;; P32 E[largest], E[second largest], E[smallest]?",
    "G26 reported on prep sites, no rules given ;; I28 our rules: independent, uniform",
    "I28 sorted: first to fourth smallest ;; $P32 k\\text{-th smallest} = \\text{order statistic}",
    "P30 the largest: a quick route through the CDF ;; I28 the middle ones: a picture",
    "I28 four draws, sorted ;; G24 the stick from 0 to 1",
    "P30 four dots, five pieces",
    "I28 draw again: new pieces ;; P30 still five",
    "I28 20,000 runs, seeded ;; G24 average each sorted dot",
    "$P36 \\approx 0.2,\\ 0.4,\\ 0.6,\\ 0.8 ;; G24 as if the pieces were equal",
    "$P36 \\text{guess: five pieces of } \\tfrac{1}{5} ;; G26 the k-th smallest sits k pieces up",
    "$I34 \\text{largest} \\le x \\iff \\text{all four} \\le x",
    "$P40 P(\\max \\le x) = x^4 ;; G24 independent: chances multiply",
    "$I34 n = 2:\\ x^2 = \\text{CDF of } \\sqrt{U} ;; G24 step 16's aside, paid",
    "$I32 E = \\text{area above the CDF} ;; G24 step 13's tail sum, with area",
    "$P36 \\int_0^1 x^4\\,dx = \\frac{1}{5} ;; $P40 E[\\max] = 1 - \\frac{1}{5} = \\frac{4}{5}",
    "$I32 P(\\min > x) = (1 - x)^4 ;; G24 mirror: min = 1 - max ;; $P40 E[\\min] = \\frac{1}{5}",
    "G26 largest and smallest match ;; P30 every k: a different argument",
    "$I32 U: \\text{a fifth draw} ;; $I28 P(U < X_{(k)}) = X_{(k)}\\ \\text{(a length)}",
    "$P34 P(U < X_{(k)}) = E[X_{(k)}]",
    "I28 all five draws: ranks 1 to 5 ;; $P32 U < X_{(k)} \\iff \\text{rank of } U \\le k",
    "G24 symmetry (step 17) ;; $P40 \\text{each rank has chance } \\frac{1}{5}",
    "$P40 E[X_{(k)}] = \\frac{k}{5} ;; $I36 \\frac{4}{5},\\ \\frac{3}{5},\\ \\frac{1}{5}",
    "$P34 E[\\text{piece}] = \\frac{k}{5} - \\frac{k-1}{5} = \\frac{1}{5} ;; G24 the guess, proved",
    "I28 the whole law: one count ;; $P32 X_{(3)} \\in \\text{window at } x\\ ?",
    "I28 one in the window, two below, one above ;; $P34 \\frac{4!}{1!\\,2!\\,1!} = 12 \\text{ ways}",
    "$P34 12\\,x^2 (1 - x)\\,dx ;; $G26 x^2 (1 - x) \\cdot dx,\\ dx = \\text{window width}",
    "$P34 f_{(k)}(x) = \\frac{n!}{(k-1)!\\,(n-k)!}",
    "$P34 \\times\\, x^{k-1} (1 - x)^{n-k}",
    "$P36 \\text{Beta}(a, b),\\ a = k,\\ b = n - k + 1",
    "G26 step 29 stated: ;; $I30 \\text{Beta}(a, b) = a\\text{-th of } a + b - 1",
    "$P36 \\frac{a}{a + b} = \\frac{k}{n + 1} ;; G24 step 29's promised reason",
    "I28 7 bidders, values uniform on (0, 1) ;; G24 highest wins, pays the second-highest",
    "I28 price? winner keeps? ;; $P32 8 \\text{ pieces of mean } \\frac{1}{8}",
    "$P32 \\text{highest: } \\frac{7}{8} ;; $L32 \\text{price: } \\frac{6}{8} = \\frac{3}{4}",
    "$P36 \\frac{7}{8} - \\frac{3}{4} = \\frac{1}{8}",
    "$P34 \\text{range} = \\frac{10}{11} - \\frac{1}{11} = \\frac{9}{11}",
    "I28 five offers, uniform on (90, 110) ;; G24 take the best",
    "$P34 90 + 20 \\times \\frac{5}{6} \\approx @offers@",
    "I28 median of three ;; $P34 6x(1 - x),\\ \\text{mean } \\frac{1}{2}",
    "$P30 P(\\text{median} < \\tfrac{1}{4}) ;; "
    "$I32 6\\left(\\frac{1}{32} - \\frac{1}{192}\\right) = \\frac{5}{32}",
    "I28 n Poisson arrivals in a window ;; P28 = n sorted uniform points",
    "G24 stated; from step 18's exponential gaps ;; $P34 \\text{minutes } 15,\\ 30,\\ 45",
    "I28 3 cuts: the longest piece? ;; G24 averages of pieces are not enough",
    "$I32 \\text{piece}_i = \\frac{E_i}{E_1 + \\dots + E_4} ;; G24 four exponentials, mean 1",
    "$I32 \\text{ratio independent of the total} ;; G24 step 29's Beta-Gamma idea, stated",
    "$I30 \\text{longest} \\times \\text{total} = \\max E_i ;; M28 piece independent of total",
    "I28 race the four, as in step 18 ;; $P34 \\frac{1}{4},\\ \\text{then } \\frac{1}{3}",
    "$P34 \\frac{1}{4} + \\frac{1}{3} + \\frac{1}{2} + 1 = \\frac{25}{12}",
    "$P34 \\frac{25}{12} \\div 4 = \\frac{25}{48} \\approx @longest@",
    "I28 largest of ten draws ;; $P32 \\text{uniform: } \\frac{10}{11} \\approx @u10@",
    "$P32 \\text{exponential: } 1 + \\frac{1}{2} + \\dots + \\frac{1}{10} \\approx @e10@ "
    ";; G24 grows like the log of n",
    "$P32 \\text{standard normal} \\approx @n10@ ;; G24 found numerically",
    "$P34 \\text{largest } \\frac{4}{5},\\ \\text{second } \\frac{3}{5},\\ \\text{smallest } \\frac{1}{5}",
    "I28 four points, five pieces of mean one fifth ;; P28 the k-th smallest sits k pieces up",
    "I28 largest: 4 pieces up ;; I28 second largest: 3 ;; I28 smallest: 1",
    "I28 safety check: a fifth point ;; $P32 P(\\text{below } k\\text{-th}) = \\frac{k}{5}",
]
CARDS = [
    r"$P34 P(\max \le x) = x^n,\ E[\max] = \frac{n}{n + 1};\ \ P(\min > x) = (1 - x)^n",
    r"$L34 X_{(k)} \sim \text{Beta}(k, n - k + 1),\quad E = \frac{k}{n + 1}",
    r"$P34 n \text{ points, } n + 1 \text{ pieces of mean } \frac{1}{n + 1}",
    r"$M34 n \text{ Poisson arrivals} = \text{sorted uniforms};\ \text{longest piece } \frac{25}{48}",
    "G30 page: variants, problems · drill: transformations",
]

# One picture step per script line: items split by " | ", each "[@name:|~name:]kind args" (space-separated;
# "~" is a space inside text, "@key@" a computed value). "!" first clears the screen. Kinds: S stick, D dots,
# K rank labels, P pieces, G segment, R rectangle, Q piece labels, T text, W simulation rows, Y stacked bar,
# A axes, C curve, AR area, TA axes text, X fade a name; "@name:" stores a group, "~name:" morphs it.
EQ5 = "0.2,0.4,0.6,0.8"
HALF = "K 0.1,0.3,0.5,0.7,0.9"  # the five equal pieces, each labelled one fifth
FIFTH = "I 22 1/5,1/5,1/5,1/5,1/5"
FIVE = f"S -0.8 | D {EQ5} -0.8 PLMN 0.13"
FIFTHS = f"{FIVE} | P {EQ5} -0.5 9 | {HALF} -0.1 {FIFTH}"
PICS = {
    0: "S -0.6 | @d1:D @r1@ -0.6 GGGG 0.13",
    2: "~d1:D @r1@ -0.6 PLMN 0.13 | @k1:K @r1@ -0.95 G 22",
    5: "@p1:P @r1@ -0.3 9",
    6: "~d1:D @r2@ -0.6 PLMN 0.13 | ~k1:K @r2@ -0.95 G 22 | ~p1:P @r2@ -0.3 9",
    7: "X d1 | X k1 | X p1 | W -1.6",
    8: f"D @mm@ -0.6 PLMN 0.17 | K {EQ5} -1.0 G 22 @m1@,@m2@,@m3@,@m4@",
    9: f"P {EQ5} -0.3 9 | {HALF} 0.1 {FIFTH}",
    10: "! | S -1.0 | D 0.12,0.31,0.44,0.62 -1.0 PLMN 0.13 | R 0 0.7 -1.25 0.5 P 0 | T x 0.7 -1.75 P 28",
    12: r"! | A 1 | C x2 L | C x4 P | TA $x^2 0.55 0.62 L 28 | TA $x^4 0.9 0.5 P 28",
    13: "AR x4 0 1 P 0.35 up",
    14: r"AR x4 0 1 G 0.3 | TA $\frac{1}{5} 0.82 0.15 I 28 | TA $\frac{4}{5} 0.2 0.8 P 30",
    15: r"C m4 M | TA $(1-x)^4 0.3 0.45 M 26",
    17: "! | S -1.0 | D 0.18,0.35,0.62,0.81 -1.0 PLMN 0.13 | D 0.5 -1.0 I 0.17 | T U 0.5 -0.5 I 28"
    " | G 0 0.62 -1.5 P 9 | T length~=~k-th~smallest~(here~k~=~3) 0.31 -1.9 P 24",
    19: "K 0.18,0.35,0.5,0.62,0.81 0.1 G 22 | T U~ranks~3rd 0.5 -2.5 I 24",
    20: "Y 1,1,1,1,1 -3.3 0.16 0.1 rank~#",
    22: "! | " + FIFTHS,
    23: "! | S -0.8 | R 0.57 0.67 -1.4 1.2 P 0",
    24: "D 0.2,0.45,0.62,0.85 -0.8 MMPL 0.13 | K 0.32,0.62,0.85 -1.8 I 22 two~below,one~in,one~above",
    28: "! | A 4.2 | C d1 P | C d2 L | C d3 M | C d4 N | TA $k=1 0.2 3.4 P 26 | TA $k=2 0.4 2.2 L 26"
    " | TA $k=3 0.6 2.2 M 26 | TA $k=4 0.78 3.4 N 26",
    30: "TA 1/5 0.2 -0.3 P 24 | TA 2/5 0.4 -0.3 L 24 | TA 3/5 0.6 -0.3 M 24 | TA 4/5 0.8 -0.3 N 24",
    31: "! | S -0.8 | @sd:D @sd7@ -0.8 G 0.11",
    32: "~sd:D @eq8@ -0.8 G 0.11 | P @eq8@ -0.5 7",
    33: r"D 0.875,0.75 -0.8 PL 0.15 | K 0.875,0.75 -1.4 I 30 $\frac{7}{8},$\frac{6}{8}",
    34: "G 0.75 0.875 -1.9 P 9 | T kept:~one~piece 0.81 -2.3 P 24",
    35: r"! | S -0.8 | D 1/11,10/11 -0.8 PL 0.13 | G 1/11 10/11 -1.5 P 9 | T $\frac{9}{11} 0.5 -1.9 P 30",
    36: "! | S -0.8 90 110 | D 0.22,0.41,0.58,0.77,0.93 -0.8 GGGGP 0.13",
    37: "D 5/6 -0.8 L 0.2 | T @offers@ 5/6 -1.5 L 28",
    38: "! | A 1.6 | C med P",
    39: r"AR med 0 0.25 P 0.5 | TA $\frac{5}{32} 0.1 0.85 I 26 | TA $6x(1-x) 0.88 1.3 P 26",
    40: "! | S -0.8 0 60~min | @pd:D @p3@ -0.8 PLM 0.13",
    41: "~pd:D 1/4,1/2,3/4 -0.8 PLM 0.13 | T 15 1/4 -1.4 P 26 | T 30 1/2 -1.4 L 26 | T 45 3/4 -1.4 M 26",
    42: "! | S -0.5 | P @c3@ -0.2 9 | T longest @cl@ 0.2 P 26",
    43: "Y 0.35,0.9,1.1,0.6 -2.4 0.25 0.13 E# | T total~T 0.5 -3.1 G 22",
    46: "! | Y 1/4,1/3 -1.6 0.3 0.19 -",
    47: r"Y 1/2,1 -1.6 0.3 0.365 - | T $\frac{25}{12} 0.5 -2.4 P 32",
    49: "! | R 0.2 0.3 -3.5 @u10@ P 0.6 | T uniform~@u10@ 0.25 -3.8 P 22",
    50: "R 0.45 0.55 -3.5 @e10@ L 0.6 | T exponential~@e10@ 0.5 -3.8 L 22",
    51: "R 0.7 0.8 -3.5 @n10@ M 0.6 | T normal~@n10@ 0.75 -3.8 M 22",
    52: "! | " + FIVE,
    53: f"P {EQ5} -0.5 9 | {HALF} -0.1 {FIFTH}",
    54: "T 4~up 0.8 -1.4 N 26 | T 3~up 0.6 -1.4 M 26 | T 1~up 0.2 -1.4 P 26",
}


@cache
def fills() -> dict[str, str]:
    join = lambda vals: ",".join(f"{v:.4f}" for v in vals)  # noqa: E731
    cuts, means = [sum(EXPS[: j + 1]) / sum(EXPS) for j in range(3)], sim_means(N)
    values = {
        "r1": join(draws(44, 4)), "r2": join(draws(94, 4)), "sd7": join(draws(48, 7)),
        "p3": join(draws(3, 3)), "eq8": join(k / 8 for k in range(1, 8)), "c3": join(cuts),
        "cl": join([sum(cuts[1:]) / 2]),
        "mm": join(means), **{f"m{i + 1}": f"{m:.2f}" for i, m in enumerate(means)},
    }  # fmt: skip
    numbers = {
        "offers": 90 + 20 * mean_kth(5, 5), "longest": harmonic(4) / 4, "u10": mean_kth(10, 10),
        "e10": harmonic(10), "n10": normal_max_mean(10),
    }  # fmt: skip
    return values | {k: f"{float(v):.2f}" for k, v in numbers.items()}


def fill(text: str) -> str:
    for key, value in fills().items():
        text = text.replace(f"@{key}@", value)
    return text


def box(span: tuple[float, float], y: float, h: float, colour: str, opacity: float) -> mn.Rectangle:
    rect = mn.Rectangle(
        width=WIDTH * (span[1] - span[0]), height=h, color=COLOURS[colour], fill_opacity=opacity
    )
    return rect.move_to(at(sum(span) / 2, y + h / 2))


def dots(a: list[str]) -> list[mn.Mobject]:
    y, cols = fl(a[1]), a[2]
    return [
        mn.Dot(at(v, y), radius=fl(a[3]), color=COLOURS[cols[i % len(cols)]])
        for i, v in enumerate(parts(a[0]))
    ]


def pieces(a: list[str]) -> list[mn.Mobject]:
    cuts, y = [0, *parts(a[0]), 1], fl(a[1])
    return [
        mn.Line(at(p, y), at(q, y), color=COLOURS[PIECES[i % 6]], stroke_width=fl(a[2]))
        for i, (p, q) in enumerate(pairwise(cuts))
    ]


def stacked(a: list[str]) -> list[mn.Mobject]:
    out, start = [], fl(a[3])
    for i, length in enumerate(a[0].split(",")):
        width = fl(length) * fl(a[2])
        out.append(box((start, start + width), fl(a[1]) - 0.3, 0.6, PIECES[i], 0.4))
        out.append(
            label(a[4].replace("#", str(i + 1)) if a[4] != "-" else length, "I", "22").move_to(out[-1])
        )
        start += width
    return out


def names(a: list[str]) -> list[mn.Mobject]:
    texts = a[4].split(",") if a[4:] else [str(i + 1) for i in range(len(a[0].split(",")))]
    return [label(s, a[2], a[3]).move_to(at(v, fl(a[1]))) for s, v in zip(texts, parts(a[0]), strict=True)]


BUILD = {
    "S": lambda a: stick(fl(a[0]), *(x.replace("~", " ") for x in a[1:])),
    "D": dots,
    "K": names,
    "P": pieces,
    "G": lambda a: [
        mn.Line(at(fl(a[0]), fl(a[2])), at(fl(a[1]), fl(a[2])), color=COLOURS[a[3]], stroke_width=fl(a[4]))
    ],
    "R": lambda a: [box((fl(a[0]), fl(a[1])), fl(a[2]), fl(a[3]), a[4], fl(a[5]))],
    "T": lambda a: [label(a[0], a[3], a[4]).move_to(at(fl(a[1]), fl(a[2])))],
    "W": lambda a: [
        mn.Dot(at(v, fl(a[0]) - 0.26 * j), radius=0.07, color=COLOURS[PIECES[i]])
        for j in range(8)
        for i, v in enumerate(draws(200 + j, 4))
    ],
    "Y": stacked,
}


SLOW = {52: 0.19}  # extra seconds where the 4K voice ran past its slot


class OrderStatistics(vs.LessonScene):
    def construct(self) -> None:
        self.add(mn.Text("Order statistics", font_size=30, color=vs.GHOST).to_corner(mn.UL))
        self.panel, self.pic, self.m, self.ax = mn.VGroup(), mn.VGroup(), {}, None
        for i, spec in enumerate(PANELS):
            new = mn.VGroup(*(parse(fill(x)) for x in spec.split(" ;; "))).arrange(mn.DOWN, buff=0.25)
            new.scale_to_fit_width(min(new.width, 11)).move_to([0, 3.7 - new.height / 2, 0])
            pic = fill(PICS.get(i, ""))
            gone = mn.FadeOut(self.panel, *(self.pic if pic.startswith("!") else []), run_time=0.3)
            self.panel, self.pic = new, mn.VGroup() if pic.startswith("!") else self.pic
            shown = mn.AnimationGroup(mn.FadeIn(new), *self.build(pic.removeprefix("!").removeprefix(" | ")))
            words = len(LINES[i].split())
            hold = (0.9 * (words >= 28) or 0.4 * (words >= 22)) + SLOW.get(i, 0.0)
            self.say(mn.Succession(gone, shown), hold=hold)
        self.recap()

    def build(self, pic: str) -> list[mn.Animation]:
        out = []
        for item in filter(None, pic.split(" | ")):
            head, *a = item.split(" ")
            mark, _, kind = head.partition(":") if head[0] in "@~" else ("", "", head)
            if kind == "X":
                out.append(mn.FadeOut(self.m[a[0]]))
                continue
            group = mn.VGroup(*(BUILD[kind](a) if kind in BUILD else self.plot(kind, a)))
            if mark[:1] == "~":
                out.append(mn.Transform(self.m[mark[1:]], group))
                continue
            if mark:
                self.m[mark[1:]] = group
            self.pic.add(group)
            out.append(mn.FadeIn(group))
        return out

    def plot(self, kind: str, a: list[str]) -> list[mn.Mobject]:
        if kind == "A":
            axis = {"color": vs.GHOST, "include_tip": False}
            self.ax = mn.Axes([0, 1, 0.5], [0, fl(a[0]), 1], 5.0, 3.0, axis_config=axis).move_to([0, -1.9, 0])
            return [self.ax]
        if kind == "C":
            self.m[a[0]] = self.ax.plot(FUNCS[a[0]], color=COLOURS[a[1]])
            return [self.m[a[0]]]
        if kind == "AR":
            top = self.ax.plot(lambda _: 1) if "up" in a else None
            area = self.ax.get_area(
                self.m[a[0]], (fl(a[1]), fl(a[2])), bounded_graph=top, color=COLOURS[a[3]]
            )
            return [area.set_opacity(fl(a[4]))]
        return [label(a[0], a[3], a[4]).move_to(self.ax.c2p(fl(a[1]), fl(a[2])))]

    def recap(self) -> None:
        cards = mn.VGroup(*(parse(x) for x in CARDS)).arrange(mn.DOWN, buff=0.4).move_to([0, 0.2, 0])
        self.say(mn.FadeOut(self.panel, *self.pic), mn.FadeIn(cards[0]), hold=0.9)
        for card in cards[1:]:
            self.say(mn.FadeIn(card), hold=0.4)
        self.wait(1)
