"""Step 25, The multinomial: the video for the page in this folder (see `script.md`)."""

import re
from fractions import Fraction
from functools import cache
from math import comb, prod, sqrt

import numpy as np
from manim import (
    RIGHT,
    UL,
    Animation,
    AnimationGroup,
    Axes,
    Dot,
    FadeIn,
    FadeOut,
    LaggedStart,
    Line,
    MathTex,
    Rectangle,
    Succession,
    Text,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PINK, PLATE, LessonScene

F = Fraction
SEED, RUNS, ROLLS, P = 2026, 200_000, 60, F(1, 6)
STRIP_SEED, CELLS = 15, 23  # the illustrated run; the size of the count grid
TRADE = [F(1, 2), F(3, 10), F(1, 5)]
TALLY = [("sixes", 6, PEACH, -2.2), ("ones", 1, LAVENDER, 2.2)]


def count_var(n: int, p: F) -> F:
    return n * p * (1 - p)


def count_cov(n: int, p: F, q: F) -> F:
    return -n * p * q


def correlation(p: F, q: F) -> float:
    return -sqrt(p * q / ((1 - p) * (1 - q)))


def choices(counts: list[int]) -> list[int]:
    left, out = sum(counts), []
    for c in counts:
        out.append(comb(left, c))
        left -= c
    return out


def multinomial(counts: list[int], probs: list[F]) -> F:
    return prod(choices(counts)) * prod(p**c for p, c in zip(probs, counts, strict=True))


@cache
def runs() -> np.ndarray:
    return np.random.default_rng(SEED).multinomial(ROLLS, [1 / 6] * 6, size=RUNS)


def sample_stats() -> tuple[float, float]:
    sixes, ones = runs()[:, 5], runs()[:, 0]
    return float(np.cov(sixes, ones)[0, 1]), float(np.corrcoef(sixes, ones)[0, 1])


def slice_means() -> dict[int, float]:
    sixes, ones = runs()[:, 5], runs()[:, 0]
    return {m: float(ones[sixes == m].mean()) for m in range(4, 18)}


def cloud() -> np.ndarray:
    grid, (sixes, ones) = np.zeros((CELLS, CELLS), dtype=int), (runs()[:, 5], runs()[:, 0])
    keep = (sixes < CELLS) & (ones < CELLS)
    np.add.at(grid, (sixes[keep], ones[keep]), 1)
    return grid


def tx(value: F) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return rf"{'-' if value < 0 else ''}\frac{{{abs(value.numerator)}}}{{{value.denominator}}}"


@cache
def numbers() -> dict[str, str]:
    twice, trade = [2] * 6, [5, 3, 2]
    var, cov, v12, c12 = count_var(ROLLS, P), count_cov(ROLLS, P, P), count_var(12, P), count_cov(12, P, P)
    diff = 2 * v12 - 2 * c12
    exact = {"mean": ROLLS * P, "var": var, "cov": cov, "rho": cov / var, "v12": v12, "c12": c12}
    exact |= {"d4": diff, "sd": F(round(sqrt(diff))), "d3": F(1, 3), "m8": F(40, 5), "pair": -P * P}
    exact |= {f"c{i}": c for i, c in enumerate(choices(twice))} | {"arr2": prod(choices(trade))}
    out = {k: tx(F(x)) for k, x in exact.items()}
    out |= {"sharef": tx(TRADE[0] + TRADE[1]), "third": tx(P + P)}
    out |= {"covs": f"{cov.numerator}/{cov.denominator}", "vars": f"{var.numerator}/{var.denominator}"}
    out["arr"] = f"{prod(choices(twice)):,}".replace(",", "{,}")
    floats = {"pmf": (multinomial(twice, [P] * 6), ".6f"), "ptrade": (multinomial(trade, TRADE), ".5f")}
    floats |= {"ctrade": (-correlation(TRADE[0], TRADE[1]), ".4f"), "share": (TRADE[0] + TRADE[1], "g")}
    floats |= {"v64": (count_var(40, F(1, 5)), "g")}
    out |= {k: format(float(x), f) for k, (x, f) in floats.items()}
    return out | dict(zip(("scov", "scorr"), map("{:.2f}".format, sample_stats()), strict=True))


def mt(tex: str, colour: object = INK, size: int = 34, at: tuple[float, float] = (0, 0)) -> MathTex:
    table = numbers()
    shown = re.sub(r"@(\w+)", lambda m: table[m[1]], tex)
    return MathTex(shown, font_size=size, color=colour).move_to([*at, 0])


def note(text: str, at: tuple[float, float], colour: object = INK, size: int = 34) -> Text:
    return Text(text, font_size=size, color=colour).move_to([*at, 0])


# One line of the script per template line. Flags: ! wipe the rows, # sweep the screen, * peach,
# ~ ghost, % lavender; " && " puts several rows in one line.
ORDERS = r"""
!12\text{ rolls, every face twice}
\text{one order: }\left(\frac16\right)^{12}
\binom{12}{2}\cdot\binom{10}{2}=@c0\cdot@c1
@c0\cdot@c1\cdot@c2\cdot@c3\cdot@c4\cdot@c5=@arr
\frac{12!}{(2!)^6}=@arr
*P=\frac{@arr}{6^{12}}\approx@pmf
"""
MULTI = r"""
#N_1,\dots,N_k\text{ counts};\ p_1,\dots,p_k\text{ chances}
P(N_1=n_1,\dots,N_k=n_k) && =\frac{n!}{n_1!\cdots n_k!}\,p_1^{n_1}\cdots p_k^{n_k} && ~n_1+\dots+n_k=n
*\text{the binomial's coefficient, for more categories}
#N_6\sim\text{Bin}\left(60,\frac16\right)
E=@mean,\ \operatorname{Var}=60\cdot\frac16\cdot\frac56=@var
"""
COV = r"""
#%I_{i1}=1\text{ if roll }i\text{ is a one}
*I_{i6}=1\text{ if roll }i\text{ is a six}
N_1=\sum_i I_{i1},\quad N_6=\sum_j I_{j6}
#\operatorname{Cov}(N_1,N_6)=\sum_{i,j}\operatorname{Cov}(I_{i1},I_{j6}) && ~60\times60\text{ pairs}
~i\ne j:\ \text{independent, so Cov}=0 && \text{only }i=j\text{ survives: }60\text{ pairs}
I_{i1}I_{i6}=0,\quad E[I_{i1}I_{i6}]=0
*\operatorname{Cov}(I_{i1},I_{i6})=0-\frac16\cdot\frac16=@pair
!\operatorname{Cov}(N_1,N_6)=60\cdot\left(@pair\right)=@cov
~\text{in general: }-n\,p_1\,p_2
#\rho=\frac{@covs}{@vars}=@rho
!~\rho=\frac{-n\,p_1p_2}{\sqrt{n\,p_1(1-p_1)\cdot n\,p_2(1-p_2)}}
\rho=-\sqrt{\frac{p_1p_2}{(1-p_1)(1-p_2)}}
~p_2=1-p_1\ \Rightarrow\ \rho=-1
#N_6=m:\ \text{say which }m\text{ rolls are sixes}
\text{the other }60-m\text{ rolls: independent, uniform on 5 faces}
N_1\mid N_6=m\ \sim\ \text{Bin}\left(60-m,\frac15\right)
*E[N_1\mid N_6=m]=\frac{60-m}{5}
"""
TRADING = r"""
#\text{up }\frac12,\ \text{down }\frac{3}{10},\ \text{flat }\frac15
\frac{10!}{5!\,3!\,2!}=@arr2
*@arr2\cdot\left(\frac12\right)^5\left(\frac{3}{10}\right)^3\left(\frac15\right)^2=@ptrade
\rho=-\sqrt{\frac{0.5\cdot0.3}{0.5\cdot0.7}}
*=-@ctrade
~\text{up and down: }@sharef\text{ of the days; sixes and ones: }@third
"""
DIFFERENCE = r"""
#12\text{ rolls: }\operatorname{sd}(N_6-N_1)=?
\text{Var}(N_6)=\text{Var}(N_1)=12\cdot\frac16\cdot\frac56=@v12 && \text{Cov}=-\frac{12}{36}=@c12
\operatorname{Var}(N_6-N_1)=\operatorname{Var}(N_6)+\operatorname{Var}(N_1)-2\operatorname{Cov}
*=@v12+@v12+\frac23=@d4,\ \operatorname{sd}=@sd
#D=+1,-1,0\text{ with chances }\frac16,\frac16,\frac23 && \operatorname{Var}(D)=@d3,\quad 12\cdot@d3=@d4
"""
BACK = r"""
#N_6,N_1:\ \text{mean }@mean,\ \operatorname{Var}=@var
I_{i1}I_{i6}=0
\operatorname{Cov}(I_{i1},I_{i6})=@pair
*60\cdot\left(@pair\right)=@cov,\quad\rho=@rho
~\text{given 20 sixes: the ones average }@m8\text{, not }@mean
"""
RECAP = r"""
#*P=\frac{n!}{n_1!\cdots n_k!}\prod_j p_j^{n_j},\quad N_j\sim\text{Bin}
\operatorname{Cov}(N_i,N_j)=-n\,p_i\,p_j
*60\text{ rolls: }@cov,\quad\rho=@rho
\text{lump}\to\text{binomial};\ \text{given a count}\to\text{smaller multinomial}
~\text{Page: three interview problems (no demo)}
~\text{Drill: joint distributions (code, exercises, timed set)}
*\text{Next: the bivariate normal}
"""


SLOW = {31: 0.33}  # extra seconds where the 4K voice ran past its slot


class MultinomialCounts(LessonScene):
    def say(self, *animations: Animation, run_time: float = 1.0, hold: float = 0.0) -> None:
        self.said = getattr(self, "said", -1) + 1
        super().say(*animations, run_time=run_time, hold=hold + SLOW.get(self.said, 0.0))

    def construct(self) -> None:
        self.title = Text("The multinomial", font_size=30, color=GHOST).to_corner(UL)
        self.add(self.title)
        self.rows, self.panel = VGroup(), []
        self.question()
        self.intuition()
        self.orders()
        self.run(MULTI)
        self.run(COV)
        self.cloud_demo()
        self.run(TRADING)
        self.run(DIFFERENCE)
        self.run(BACK)
        self.run(RECAP, size=32)

    def wipe(self) -> list[FadeOut]:
        old, self.rows = self.rows, VGroup()
        return [FadeOut(*old)] if len(old) else []

    def sweep(self) -> list[FadeOut]:
        self.rows, self.panel = VGroup(), []
        rest = [m for m in self.mobjects if m is not self.title]
        return [FadeOut(*rest)] if rest else []

    def swap(self, clear: list[FadeOut], *new: Animation) -> list[Animation]:
        quick, full = AnimationGroup(*clear, run_time=0.3), AnimationGroup(*new, run_time=1.0)
        return [Succession(quick, full)] if clear else list(new)

    def row(self, text: str, colour: object, size: int, top: float) -> list[Write]:
        row = mt(text, colour, size, (0, top - 1.0 * len(self.rows)))
        self.rows.add(row)
        return [Write(row)]

    def run(self, script: str, size: int = 38) -> None:
        for line in script.strip().splitlines():
            clear, new = [], []
            for part in line.split(" && "):
                colour, text = INK, part
                while text and text[0] in "!#*~%":
                    flag, text = text[0], text[1:]
                    clear += {"!": self.wipe, "#": self.sweep}.get(flag, list)()
                    colour = {"*": PEACH, "~": GHOST, "%": LAVENDER}.get(flag, colour)
                new += self.row(text, colour, size, 2.5)
            self.say(*self.swap(clear, *new))

    def question(self) -> None:
        counts = [note(f"number of {w}", (1.5 * x, 0.6), c, 40) for w, _, c, x in TALLY]
        self.say(FadeIn(note("60 rolls of a fair die", (0, 2.2), INK, 46), *counts))
        ask = mt(r"\operatorname{Cov}=?\qquad\rho=?", INK, 46, (0, -0.8))
        self.say(Write(ask), FadeIn(note("each face 1/6, rolls independent", (0, -1.8), GHOST, 30)))
        high = mt(r"N_6\text{ high}\ \Rightarrow\ N_1\text{ high or low?}", PEACH, 38, (0, -2.6))
        labels = (mt("N_6", PEACH, 40, (-3.3, -0.1)), mt("N_1", LAVENDER, 40, (3.3, -0.1)))
        self.say(FadeIn(*labels), Write(high))
        self.run(r"#\operatorname{Cov}(N_1,N_6)=E[N_1N_6]-E[N_1]\,E[N_6]")
        plan = "1  joint law of the counts\n2  covariance, by indicators\n3  one count given another"
        self.say(*self.swap(self.sweep(), FadeIn(note(plan, (0, 0), INK, 40))))

    def intuition(self) -> None:
        rolls = np.random.default_rng(STRIP_SEED).integers(1, 7, size=ROLLS)
        sq = VGroup(*(Rectangle(width=0.17, height=0.5, stroke_width=0) for _ in rolls))
        sq.arrange(RIGHT, buff=0.03).move_to([0, 1.0, 0]).set_fill(PLATE, 1)
        shade = {6: PEACH, 1: LAVENDER}
        paint = [s.animate.set_fill(shade[r], 1) for s, r in zip(sq, rolls, strict=True) if r in shade]
        tally = [note(f"{w}: {int((rolls == f).sum())}", (x, 0), c, 38) for w, f, c, x in TALLY]
        self.say(*self.swap(self.sweep(), FadeIn(sq, note("one colour per roll", (0, 1.9), GHOST, 32))))
        self.say(LaggedStart(*paint, lag_ratio=0.03), FadeIn(*tally), run_time=2)
        self.say(FadeIn(mt(r"\text{each count: }60\cdot\frac16=@mean\ (\text{binomial})", MINT, 36, (0, -1))))
        self.say(FadeIn(note("a six is never a one", (0, -1.9), INK, 36)))
        self.say(FadeIn(note("sixes high: fewer rolls left for ones, so Cov < 0", (0, -2.7), PEACH, 34)))
        end = note("the joint law of all the counts: the multinomial", (0, 0), PEACH, 40)
        self.say(*self.swap(self.sweep(), FadeIn(end)))

    def orders(self) -> None:
        slots = VGroup(*(Rectangle(width=0.5, height=0.55, color=GHOST, stroke_width=2) for _ in range(12)))
        slots.arrange(RIGHT, buff=0.08).move_to([0, 3.15, 0])
        faces = [Text(str(1 + i // 2), font_size=26, color=INK).move_to(s) for i, s in enumerate(slots)]
        clear = self.sweep()
        shown = [[FadeIn(slots)], [FadeIn(*faces)], [], [], [], []]
        for text, extra in zip(ORDERS.strip().splitlines(), shown, strict=True):
            row = self.row(text.lstrip("!*"), PEACH if text[0] == "*" else INK, 38, 2.0)
            self.say(*self.swap(clear, *extra, *row))
            clear = []

    def side(self, tex: str, y: float, colour: object = INK, size: int = 36) -> Write:
        write = Write(mt(tex, colour, size, (3.9, y)))
        self.panel.append(write.mobject)
        return write

    def cloud_demo(self) -> None:
        axis = {"color": GHOST, "include_numbers": True, "font_size": 20}
        axes = Axes(x_range=[0, 22, 2], y_range=[0, 22, 2], x_length=6.6, y_length=5.0, axis_config=axis)
        axes.move_to([-3.2, 0.1, 0])
        grid, c2p = cloud(), axes.c2p
        w, h = c2p(1, 0)[0] - c2p(0, 0)[0], c2p(0, 1)[1] - c2p(0, 0)[1]
        shade = (0.9 * sqrt(c / grid.max()) for c in grid.flat)
        cells = [
            Rectangle(width=w, height=h, stroke_width=0).set_fill(MINT, s).move_to(c2p(*ij))
            for ij, s in zip(np.ndindex(grid.shape), shade, strict=True)
            if s
        ]
        title = note("200 000 runs of 60 rolls: sixes across, ones up", (2.4, 3.3), INK, 30)
        self.say(*self.swap(self.sweep(), FadeIn(axes, title)))
        self.say(LaggedStart(*(FadeIn(c) for c in cells), lag_ratio=0.01), run_time=3)
        centre = self.side(r"\text{centre: }(10,10)", 1.5, PEACH)
        self.say(FadeIn(Dot(c2p(10, 10), radius=0.09, color=PEACH)), centre)
        cov, rho = sample_stats()
        text = rf"\text{{sample Cov}}\approx{cov:.2f},\ \rho\approx{rho:.2f}"
        self.say(self.side(text, 0.5, INK, 34))
        dots = [Dot(c2p(m, v), radius=0.06, color=INK) for m, v in slice_means().items()]
        self.say(*(FadeOut(m) for m in self.panel), FadeIn(*dots), run_time=2)
        line = Line(c2p(2, 11.6), c2p(21, 7.8), color=PEACH, stroke_width=4)
        self.say(FadeIn(line), self.side(r"\frac{60-m}{5}", 2.0, PEACH, 40))
        column = Rectangle(width=w, height=h * 23, color=PINK, stroke_width=3).move_to(c2p(20, 11))
        self.say(FadeIn(column), self.side(r"m=20:\ \text{Bin}\left(40,\frac15\right)", 0.6, PINK))
        spot = Dot(c2p(20, 8), radius=0.1, color=PINK)
        self.say(FadeIn(spot), self.side(r"\text{mean }@m8,\ \operatorname{Var}=@v64", -0.4, PINK))
        self.say(self.side(r"@mean\to@m8", -1.5))
        self.say(*self.swap(self.sweep(), FadeIn(note("Detour: change one rule", (0, 0.4), PEACH, 46))))
