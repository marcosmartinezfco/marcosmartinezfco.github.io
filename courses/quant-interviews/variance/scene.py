"""Step 20, Variance: the video for the page in this folder (see `script.md`)."""

import re
from fractions import Fraction
from math import comb, sqrt

import numpy as np
from manim import (
    DOWN,
    RIGHT,
    UL,
    UP,
    Animation,
    Arrow,
    Axes,
    DashedLine,
    DoubleArrow,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    Line,
    MathTex,
    Rectangle,
    Text,
    Triangle,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PINK, LessonScene

F = Fraction
SEED, GAMES, ROLLS = 2026, 2000, 100  # seeded games of ROLLS rolls each
SLICES, FILL = 1000, 0.003
GAME = {3: F(1, 2), -2: F(1, 2)}
DIE = {v: F(1, 6) for v in range(1, 7)}
ODD_LOSES_3 = {3: F(1, 2), -3: F(1, 2)}


def mean(dist: dict[int, F]) -> F:
    return sum(v * p for v, p in dist.items())


def second_moment(dist: dict[int, F]) -> F:
    return sum(v * v * p for v, p in dist.items())


def variance(dist: dict[int, F]) -> F:
    return second_moment(dist) - mean(dist) ** 2


def five_coins() -> dict[int, F]:
    return {2 * h - 5: F(comb(5, h), 32) for h in range(6)}


def geometric_second_moment(p: F) -> F:
    return (p + (1 - p) * (1 + 2 / p)) / p


def totals() -> np.ndarray:
    rolls = np.random.default_rng(SEED).integers(1, 7, size=(GAMES, ROLLS))
    return np.where(rolls % 2 == 0, 3, -2).sum(axis=1)


def behind_exact() -> float:
    return sum(comb(ROLLS, k) for k in range(40)) / 2**ROLLS


def tx(value: F) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return rf"\frac{{{value.numerator}}}{{{value.denominator}}}"


def numbers() -> dict[str, str]:
    p, five, v, n, vo = F(1, 6), five_coins(), variance(GAME), ROLLS, variance(ODD_LOSES_3)
    sizes = {abs(s): int(q * 32) * 2 for s, q in five.items() if s > 0}
    d, m2 = variance(DIE), geometric_second_moment(p)
    exact = {"m": mean(GAME), "e": second_moment(GAME), "q": mean(GAME) ** 2, "v": v, "d": F(5, 2)}
    exact |= {"v100": n * v, "per": n * mean(GAME), "de": second_moment(DIE), "dm": mean(DIE) ** 2, "dv": d}
    exact |= {"d2": 2 * d, "d4": 4 * d, "ov": vo}
    exact |= {"d2m": 2 * mean(DIE), "vb": F(5, 4), "five": second_moment(five)}
    exact |= {"c13": 1 + 2 / p, "w": 1 / p, "w36": (1 / p) ** 2, "m2": m2, "vt": m2 - (1 / p) ** 2}
    exact |= {f"c{k}": sizes[k] for k in sizes} | {"num5": sum(s * s * k for s, k in sizes.items())}
    out = {k: tx(F(x)) for k, x in exact.items()}
    pairs = {"sd100": (sqrt(n * v), "g"), "sd5": (sqrt(variance(five)), ".2f"), "ozd": (sqrt(vo), "g")}
    pairs |= {"sds": (n * mean(GAME) / sqrt(n * v), "g"), "o100": (sqrt(n * vo), "g")}
    pairs |= {"bin": (SLICES * FILL * (1 - FILL), ".3f"), "pois": (SLICES * FILL, "g")}
    pairs |= {
        "nofill": (1 - FILL, "g"),
        "behind": (behind_exact(), ".4f"),
        "one": (1 / behind_exact(), ".0f"),
    }
    return (
        out | {k: format(float(x), f) for k, (x, f) in pairs.items()} | {"sl": str(SLICES), "fill": str(FILL)}
    )


def fill(tex: str) -> str:
    table = numbers()
    return re.sub(r"@(\w+)", lambda m: table[m[1]], tex)


def label(text: str, x: float, y: float, colour: object = INK, size: int = 30) -> MathTex:
    return MathTex(fill(text), font_size=size, color=colour).move_to([x, y, 0])


def bars(dist: dict[int, F], cx: float, y: float, unit: float) -> VGroup:
    out = VGroup(Line([cx - 3.6 * unit, y, 0], [cx + 3.6 * unit, y, 0], color=GHOST, stroke_width=2))
    for v, p in dist.items():
        x = float(cx + (v - mean(dist)) * unit)
        bar = Rectangle(width=unit * 0.7, height=float(p) * 3, stroke_width=0).set_fill(MINT, 0.85)
        name = f"{v:+d}".replace("-", "−") if min(dist) < 0 else str(v)
        out.add(
            bar.move_to([x, y, 0], aligned_edge=DOWN),
            Text(name, font_size=24, color=GHOST).move_to([x, y - 0.35, 0]),
        )
    return out


def histogram() -> tuple[Axes, list[tuple[int, Rectangle]]]:
    look = {"color": GHOST, "include_numbers": True, "font_size": 22}
    axes = Axes(x_range=[-60, 160, 20], y_range=[0, 350, 100], x_length=11, y_length=3.2, axis_config=look)
    axes.y_axis.set_opacity(0)
    axes.move_to([0, -1.4, 0])
    edges = np.arange(-60, 161, 10)
    counts, _ = np.histogram(totals(), bins=edges)
    width = axes.c2p(10, 0)[0] - axes.c2p(0, 0)[0]
    bars_ = [Rectangle(width=width * 0.92, height=c * 3.2 / 350, stroke_width=0) for c in counts]
    return axes, [
        (int(lo), b.set_fill(MINT, 0.85).move_to(axes.c2p(lo + 5, 0), aligned_edge=DOWN))
        for lo, b in zip(edges, bars_, strict=False)
    ]


# Row templates, one line per script line: `@name` is a number from `numbers()`; flags: ! wipe the rows,
# # sweep the screen, * peach, ~ ghost, % lavender, > beside the last row, ^ flash it, $name calls a hook;
# " && " puts several rows in one line.
INTUITION_END = r"""
*\operatorname{Var}=\frac12\cdot@v+\frac12\cdot@v=@v
~\text{unit: chips}^2
*\sigma=\sqrt{@v}=@d\text{ chips}
"""
SHORTCUT = r"""
#(X-\mu)^2=X^2-2\mu X+\mu^2
E\big[(X-\mu)^2\big]=E[X^2]-2\mu E[X]+\mu^2
=E[X^2]-2\mu\cdot\mu+\mu^2
=E[X^2]-\mu^2
*\operatorname{Var}(X)=E[X^2]-E[X]^2
!E[X^2]=\frac{9+4}{2}=@e
*\text{LOTUS: square each payout, then average}
\operatorname{Var}=@e-@q=@v,\ \sigma=@d
!\operatorname{Var}(X+b)=\operatorname{Var}(X)
^
\operatorname{Var}(aX)=a^2\operatorname{Var}(X)
!A=X-\mu_X,\quad B=Y-\mu_Y
(A+B)^2=A^2+B^2
%>+\,2AB
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2E[AB]
!E[AB]=\sum_{a,b}ab\,p(a)\,p(b)
=\Big(\sum_a a\,p(a)\Big)\Big(\sum_b b\,p(b)\Big)=E[A]\,E[B]
=0\cdot0=0 && *\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)
~\text{dependent: }2E[AB]\text{ stays (covariance, chapter 7)}
!*100\cdot@v=@v100,\quad\sqrt{@v100}=@sd100
n\text{ copies: }n\sigma^2,\quad\sqrt{n}\,\sigma
*\text{average }n\mu\text{ grows like }n\text{, swing }\sqrt{n}\,\sigma\text{ like }\sqrt{n}
#\text{Step 19: normal days add variances, no reason} && *\text{this zero cross term is the reason}
"""
SIM_END = r"""
\text{total}<0\iff K<40
!K\sim\text{Binomial}\left(100,\frac12\right)
*P(K\le39)\approx@behind\approx\frac{1}{@one}
$hook_behind
!~\text{a chance read off the sd needs the central limit theorem: chapter 10}
"""
COUNTS = r"""
#I\in\{0,1\},\ I^2=I,\ E[I^2]=p
\operatorname{Var}(I)=p-p^2=p(1-p)
*n\text{ independent indicators: }np(1-p)
#+\$1\text{ per head},\ -\$1\text{ per tail}
E[S]=0
!@c1\text{ outcomes at }\pm1,\ @c3\text{ at }\pm3,\ @c5\text{ at }\pm5
@c1\cdot1^2+@c3\cdot3^2+@c5\cdot5^2
E[S^2]=\frac{@num5}{32}=@five
!*\operatorname{Var}(S)=@five,\ \sigma\approx@sd5 && S=2H-5
\operatorname{Var}(H)=@vb,\ 4\cdot@vb=@five
#~\text{step 15: counts and waits, averages only so far}
#@sl\text{ slices, chance }@fill\text{ each}
\text{count}\sim\text{Binomial}(@sl,@fill),\ \text{mean }@pois
@sl\cdot@fill\cdot@nofill=@bin
*\text{Poisson}(@pois):\ \operatorname{Var}=@pois\ (1-p\to1)
#*\operatorname{Var}=\text{mean}
~\text{clumps: a variance far above the mean means no Poisson stream}
#T=\text{rolls until a six},\ E[T]=@w
E[T^2]=\frac16\cdot1^2
>+\frac56E\big[(1+T)^2\big] && (1+T)^2=1+2T+T^2
E\big[(1+T)^2\big]=1+2\cdot@w+E[T^2]=@c13+E[T^2]
E[T^2]=\frac16+\frac56\left(@c13+E[T^2]\right)
!*E[T^2]=@m2,\ \operatorname{Var}=@m2-@w36=@vt
*\operatorname{Var}=\frac{1-p}{p^2}
#E[X^2]=@e,\ \mu=@m
*\operatorname{Var}=@v
*\operatorname{Var}_{100}=@v100,\ \sigma_{100}=@sd100
!\frac{@per}{@sd100}=@sds\text{ sd} && *P(\text{behind})=@behind\approx\frac{1}{@one}
*\text{and I would ask the stake limit}
"""
RECAP = r"""
#*\operatorname{Var}(X)=E[X^2]-E[X]^2
\sigma=\sqrt{\operatorname{Var}}\text{ is back in chips}
\text{independent: variances add; }n\text{ plays swing like }\sqrt{n}\text{; }2X\text{ has }4\times
\text{binomial }np(1-p)\qquad\text{geometric }\frac{1-p}{p^2}
\text{Poisson: variance}=\text{mean}
*\text{after ``worth?'': how wide, and independent?}
~\text{covariance: chapter 7}\qquad\text{a chance off the sd: chapter 10}
*\text{Page: a die against a coin (demo) and the interview problems}
*\text{Drill: moments (exact fractions, exercises, timed set)}
"""


SLOW = {38: 0.3, 56: 0.4}  # extra seconds where the 4K voice ran past its slot


class Variance(LessonScene):
    def say(self, *animations: Animation, run_time: float = 1.0, hold: float = 0.0) -> None:
        self.said = getattr(self, "said", -1) + 1
        super().say(*animations, run_time=run_time, hold=hold + SLOW.get(self.said, 0.0))

    def construct(self) -> None:
        self.title = Text("Variance", font_size=30, color=GHOST).to_corner(UL)
        self.add(self.title)
        self.rows = VGroup()
        self.question()
        self.intuition()
        self.run(SHORTCUT)
        self.trap()
        self.simulation()
        self.other_games()
        self.run(COUNTS)
        self.run(RECAP, size=28)

    def row(self, tex: str, colour: object, size: int, beside: bool) -> list[Write]:
        m = MathTex(fill(tex), font_size=size, color=colour)
        if beside:
            m.next_to(self.rows[-1], RIGHT, 0.1)
        else:
            (m.next_to(self.rows[-1], DOWN, 0.3).set_x(0)) if len(self.rows) else m.move_to([0, 2.8, 0])
        self.rows.add(m)
        return [Write(m)]

    def wipe(self) -> list[FadeOut]:
        old, self.rows = self.rows, VGroup()
        return [FadeOut(*old)] if len(old) else []

    def sweep(self) -> list[FadeOut]:
        self.rows = VGroup()
        rest = [m for m in self.mobjects if m is not self.title]
        return [FadeOut(*rest)] if rest else []

    def note(self, text: str, y: float, colour: object = INK, size: int = 36, x: float = 0) -> Text:
        return Text(text, font_size=size, color=colour).move_to([x, y, 0])

    def run(self, script: str, size: int = 34) -> None:
        for line in script.strip().splitlines():
            self.say(*self.rows_for(line, size))

    def rows_for(self, line: str, size: int = 34) -> list:
        anims, flags = [], {"!": self.wipe, "#": self.sweep}
        for part in line.split(" && "):
            colour, beside, text = INK, False, part
            while text and text[0] in "!#*~%>^$":
                flag, text = text[0], text[1:]
                if flag == "^":
                    return [Indicate(self.rows[-1], color=PEACH)]
                if flag == "$":
                    return getattr(self, text)()
                anims += flags.get(flag, list)()
                colour = {"*": PEACH, "~": GHOST, "%": LAVENDER}.get(flag, colour)
                beside = beside or flag == ">"
            anims += self.row(text, colour, size, beside)
        return anims

    def question(self) -> None:
        ask = self.note("How big is the swing? Is the edge safe?", -1.6, PEACH, 40)
        self.say(
            Write(self.note("Even roll: win 3 chips.\nOdd roll: lose 2 chips.", 1.6, INK, 44)), run_time=2
        )
        self.say(FadeIn(label(r"\text{one roll: }@m\qquad 100\text{ rolls: }@per", 0, -0.2, MINT, 40)))
        self.say(FadeIn(ask))
        self.say(FadeIn(self.note("the gap for a square is the variance", -2.6, GHOST, 30)))
        self.say(Indicate(ask, color=INK))

    def intuition(self) -> None:
        mu = Triangle(stroke_width=0).scale(0.22).set_fill(PEACH, 1).move_to([0, -2.3, 0])
        self.say(
            *self.sweep(),
            FadeIn(bars(GAME, 0, -2.2, 1.4), mu, label(r"\text{average }@m", 0, -3.3, PEACH, 32)),
        )
        arrows = [
            Arrow([s * 0.1, -0.3, 0], [s * 3.4, -0.3, 0], color=c, buff=0)
            for s, c in ((1, PEACH), (-1, LAVENDER))
        ]
        gaps = [label(f"{s}@d", x, 0.15, c, 34) for s, x, c in (("+", 1.7, PEACH), ("-", -1.7, LAVENDER))]
        squares = [label(r"\left(@d\right)^2=@v", x, 0.15, c) for x, c in ((1.8, PEACH), (-1.8, LAVENDER))]
        self.say(FadeIn(*arrows))
        self.say(FadeIn(*gaps))
        self.run(r"\frac{@d+\left(-@d\right)}{2}=0")
        self.say(*self.wipe(), FadeOut(*gaps), FadeIn(*squares))
        self.run(INTUITION_END)
        self.say(*self.sweep(), FadeIn(self.note("a shortcut, from squares alone", 0, PEACH, 44)))

    def trap(self) -> None:
        names = [
            self.note(t, 0.5, INK, 28, x)
            for t, x in (("X + Y: two dice added", -3.3), ("2X: one die doubled", 3.3))
        ]
        avg = [label(r"\text{average }@d2m", x, -0.1, MINT) for x in (-3.3, 3.3)]
        self.say(*self.sweep(), FadeIn(*names, *avg))
        self.run(r"E[X^2]-\mu^2=@de-@dm=@dv")

        small = self.rows_for(r"@dv+@dv=@d2")
        self.rows[-1].set_x(-3.3)
        self.say(*small)
        big = self.rows_for(r"4\cdot@dv=@d4")
        self.rows[-1].set_x(3.3).align_to(self.rows[-2], UP)
        self.say(*big)
        self.say(Indicate(self.rows[-1], color=PEACH), Indicate(self.rows[-2], color=PEACH))

    def simulation(self) -> None:
        axes, made = histogram()
        m, s = float(totals().mean()), float(totals().std())
        self.say(
            *self.sweep(),
            FadeIn(axes),
            LaggedStart(*(FadeIn(b) for _, b in made), lag_ratio=0.08),
            run_time=3,
        )
        stats = label(rf"\text{{average}}\approx{m:.0f}\qquad\text{{sd}}\approx{s:.0f}", 0, 2.7, PEACH, 34)
        self.say(FadeIn(stats, DashedLine(axes.c2p(m, 0), axes.c2p(m, 330), color=PEACH)))
        gap = DoubleArrow(axes.c2p(0, 340), axes.c2p(50, 340), color=LAVENDER, buff=0)
        zero = DashedLine(axes.c2p(0, 0), axes.c2p(0, 330), color=PINK)
        sds = label(r"@sds\text{ sd}", 0, 0, LAVENDER).next_to(gap, UP, 0.1)
        self.say(FadeIn(zero, gap, sds), *(b.animate.set_fill(PINK, 0.85) for lo, b in made if lo < 0))
        self.say(*self.wipe(), FadeOut(stats), *self.rows_for(r"\text{total}=3K-2(100-K)=5K-200"))
        behind = f"{int((totals() < 0).sum())} of {GAMES} games behind = {100 * (totals() < 0).mean():.1f}%"
        self.hook_behind = lambda: [FadeIn(Text(behind, font_size=26, color=PINK).move_to([3.9, 0.1, 0]))]
        self.run(SIM_END)

    def other_games(self) -> None:
        self.say(*self.sweep(), FadeIn(self.note("Detour: the same tools on more games", 0, PEACH, 44)))
        self.say(
            *self.sweep(),
            FadeIn(bars(ODD_LOSES_3, 0, 0.2, 1.4)),
            *self.rows_for(r"*E[X]=0,\ \operatorname{Var}=E[X^2]=@ov"),
        )
        self.run(r"\sqrt{@ov}=@ozd,\quad\sqrt{100\cdot@ov}=@o100")
