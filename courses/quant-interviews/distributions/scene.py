"""Step 8, Common distributions: the video for the page in this folder (see `script.md`)."""

from math import comb, erf, exp, factorial, pi, sqrt

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UP,
    Arrow,
    Axes,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    ManimColor,
    MathTex,
    Mobject,
    Rectangle,
    ReplacementTransform,
    Square,
    Text,
    Transform,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, LessonScene

SEED = 2026
SHOWN = 13  # bars for 0..12
P_SIX = 1 / 6
AXIS = {"color": GHOST, "include_numbers": True, "font_size": 24}


def binomial_pmf(n: int, p: float) -> list[float]:
    return [comb(n, k) * p**k * (1 - p) ** (n - k) if k <= n else 0.0 for k in range(SHOWN)]


def geometric_pmf(p: float) -> list[float]:
    return [(1 - p) ** (k - 1) * p if k >= 1 else 0.0 for k in range(SHOWN)]


def poisson_pmf(lam: float) -> list[float]:
    return [exp(-lam) * lam**k / factorial(k) for k in range(SHOWN)]


def normal_pdf(x: float, mu: float, sigma: float) -> float:
    return exp(-((x - mu) ** 2) / (2 * sigma**2)) / (sigma * sqrt(2 * pi))


def within(k: int) -> float:
    return erf(k / sqrt(2))


def waits(count: int, seed: int = SEED) -> np.ndarray:
    return np.random.default_rng(seed).geometric(P_SIX, size=count)


def shares(count: int) -> list[float]:
    seen = np.bincount(waits(count), minlength=SHOWN)[:SHOWN]
    return list(seen / count)


def example_rolls(seed: int = 22) -> list[int]:
    rolls = np.random.default_rng(seed).integers(1, 7, size=500)
    return [int(r) for r in rolls[: int(np.argmax(rolls == 6)) + 1]]


def long_run() -> list[int]:
    seed = next(s for s in range(10_000) if len(example_rolls(s)) == 20)
    return example_rolls(seed)


def at_least_two_sixes(rolls: int = 10) -> float:
    return 1 - (5 / 6) ** rolls - rolls * (1 / 6) * (5 / 6) ** (rolls - 1)


def at_least_one_order(rate: float = 3) -> float:
    return 1 - exp(-rate)


def bars(axes: Axes, pmf: list[float]) -> VGroup:
    width = (axes.c2p(1, 0)[0] - axes.c2p(0, 0)[0]) * 0.8
    unit = axes.c2p(0, 1)[1] - axes.c2p(0, 0)[1]
    return VGroup(
        *(
            Rectangle(
                width=width, height=max(h * unit, 1e-3), stroke_width=0, fill_color=PEACH, fill_opacity=0.8
            ).move_to(axes.c2p(k, 0), aligned_edge=DOWN)
            for k, h in enumerate(pmf)
        )
    )


def trials(flips: list[bool]) -> VGroup:
    return VGroup(*(Dot(radius=0.18, color=PEACH if hit else GHOST) for hit in flips)).arrange(
        RIGHT, buff=0.15
    )


def tex(source: str, colour: ManimColor = INK, size: int = 34) -> MathTex:
    return MathTex(source, color=colour, font_size=size)


def words(source: str, colour: ManimColor = INK, size: int = 30) -> Text:
    return Text(source, color=colour, font_size=size)


class Distributions(LessonScene):
    def construct(self) -> None:
        self.add(words("Common distributions", GHOST, 30).to_corner(UL))
        self.panel: list[Mobject] = []
        self.extras = VGroup()
        self.question()
        self.intuition()
        self.geometric_steps()
        self.binomial_steps()
        self.poisson_steps()
        self.normal_steps()
        self.demonstration()
        self.back_to_question()
        self.recap()

    def put(self, mob: Mobject, clear: bool = False) -> list:
        mob.scale_to_fit_width(min(mob.width, 6.2))
        gone = [FadeOut(*self.panel)] if clear and self.panel else []
        self.panel = [] if clear else self.panel
        mob.next_to(self.panel[-1], DOWN, 0.4).set_x(3.7) if self.panel else mob.move_to(
            RIGHT * 3.7 + UP * 2.0
        )
        self.panel.append(mob)
        return [*gone, Write(mob) if isinstance(mob, MathTex) else FadeIn(mob)]

    def retag(self, text: str) -> ReplacementTransform:
        new = words(text, PEACH, 26).next_to(self.axes, UP, 0.3)
        self.tag, old = new, self.tag
        return ReplacementTransform(old, new)

    def reshape(self, pmf: list[float]) -> Transform:
        return Transform(self.bars, bars(self.axes, pmf))

    def mark(self, x: float, colour: object = MINT) -> list:
        line = DashedLine(self.axes.c2p(x, 0), self.axes.c2p(x, 0.4), color=colour)
        old, self.extras = [FadeOut(*self.extras)] if len(self.extras) else [], VGroup(line)
        return [*old, Create(line)]

    def question(self) -> None:
        text = words("You roll a die until a six appears.\nHow many rolls do you expect?", INK, 36)
        text.shift(UP * 2.6)
        self.say(Write(text), run_time=2)
        runs = ([6], long_run())
        rows = VGroup(*(words(f"{' '.join(map(str, r))}  ({len(r)} roll{'s' * (len(r) > 1)})") for r in runs))
        rows.arrange(DOWN, buff=0.7).scale_to_fit_width(11.5).shift(UP * 0.3)
        self.say(FadeIn(rows))
        self.axes = Axes([0, 12.5, 1], [0, 0.4, 0.1], 9, 4.2, axis_config=AXIS).shift(DOWN * 0.9)
        self.bars = bars(self.axes, [0.0] * SHOWN)
        self.tag = words("the shape of the wait?", GHOST, 26).next_to(self.axes, UP, 0.3)
        self.say(FadeOut(rows), Create(self.axes), FadeIn(self.bars, self.tag), run_time=2)
        shapes = ("Geometric", "Binomial", "Poisson", "Normal")
        self.names = VGroup(*(words(n, PEACH if n == shapes[0] else GHOST) for n in shapes))
        self.names.arrange(RIGHT, buff=0.7).shift(UP * 3.0 + RIGHT * 1.5)
        self.say(FadeOut(text), FadeIn(self.names))

    def intuition(self) -> None:
        self.say(
            FadeOut(self.names), self.reshape(geometric_pmf(P_SIX)), self.retag("Geometric: rolls to a six")
        )
        self.say(Indicate(self.bars[1], color=INK), Indicate(VGroup(*self.bars[8:]), color=INK))
        self.say(self.reshape(binomial_pmf(10, 0.5)), self.retag("Binomial: heads in 10 flips"))
        self.say(self.reshape(poisson_pmf(4)), self.retag("Poisson: trades in a minute"))
        self.curve = self.axes.plot(lambda x: normal_pdf(x, 6, sqrt(3)), x_range=[0, 12], color=MINT)
        self.say(
            self.reshape(binomial_pmf(12, 0.5)), Create(self.curve), self.retag("Normal: many pieces added")
        )
        chart = VGroup(self.axes, self.bars, self.tag, self.curve)
        self.say(chart.animate.scale(0.7).to_edge(LEFT, buff=0.5).shift(DOWN * 0.3))

    def geometric_steps(self) -> None:
        finish = self.put(words("finish: p", MINT), clear=True)
        self.say(FadeOut(self.curve), self.reshape(geometric_pmf(P_SIX)), self.retag("Geometric"), *finish)
        restart = tex(r"E = 1 + (1-p)\,E", INK, 36)
        self.say(*self.put(words("start over: 1 − p", LAVENDER)), *self.put(restart))
        self.say(*self.put(tex(r"pE = 1 \;\Rightarrow\; E = \frac{1}{p}", PEACH, 36)))

    def binomial_steps(self) -> None:
        flips = [bool(f) for f in np.random.default_rng(SEED).integers(0, 2, size=10)]
        self.say(
            self.reshape(binomial_pmf(10, 0.5)), self.retag("Binomial"), *self.put(trials(flips), clear=True)
        )
        self.say(*self.put(tex(r"E[X_i]=p,\quad \operatorname{Var}(X_i)=p(1-p)")))
        total = tex(r"E[X]=np,\quad \operatorname{Var}(X)=np(1-p)", PEACH)
        self.say(*self.put(total), *self.mark(5))

    def poisson_steps(self) -> None:
        minute = VGroup(*(Square(0.4, color=GHOST) for _ in range(12))).arrange(RIGHT, buff=0.04)
        self.say(
            *self.mark(4), self.reshape(poisson_pmf(4)), self.retag("Poisson"), *self.put(minute, clear=True)
        )
        self.say(*self.put(tex(r"n \text{ slices, chance } \lambda/n \text{ each}", INK, 32)))
        stays = r"n\cdot\tfrac{\lambda}{n}=\lambda \;\Rightarrow\; E=\operatorname{Var}=\lambda"
        self.say(*self.put(tex(stays, PEACH)))

    def normal_steps(self) -> None:
        mu, sigma = 6, sqrt(3)
        self.curve = self.axes.plot(lambda x: normal_pdf(x, mu, sigma), x_range=[0, 12], color=MINT)
        self.say(
            FadeOut(*self.extras),
            self.reshape(binomial_pmf(12, 0.5)),
            self.retag("Normal"),
            Create(self.curve),
            *self.put(words("many small pieces, added"), clear=True),
        )
        bands = [
            self.axes.get_area(self.curve, x_range=(mu - k * sigma, mu + k * sigma), color=MINT, opacity=0.3)
            for k in (1, 2, 3)
        ]
        label = [words(f"within {k} σ: {within(k):{'.1%' if k == 3 else '.0%'}}", MINT) for k in (1, 2, 3)]
        self.say(FadeIn(bands[0]), *self.put(label[0]))
        self.say(FadeIn(bands[1], bands[2]), *self.put(label[1]), *self.put(label[2]))
        self.extras = VGroup(*bands)

    def demonstration(self) -> None:
        rolls = example_rolls()
        faces = words(" ".join(str(r) for r in rolls) + f"   ({len(rolls)} rolls)", INK, 34)
        self.say(
            FadeOut(*self.extras, self.curve),
            self.reshape([0.0] * SHOWN),
            self.retag("Waits for a six"),
            *self.put(faces, clear=True),
        )
        for count in (200, 5000):
            note = words(f"{count} waits (over 12 not shown)", INK, 30)
            self.say(self.reshape(shares(count)), *self.put(note, clear=True))
        mean = tex(rf"\text{{mean of 5000 waits}} = {waits(5000).mean():.2f}", PEACH)
        self.say(*self.mark(6), *self.put(mean, clear=True), *self.put(tex(r"1/p = 6", MINT, 36)))
        spread = tex(r"\operatorname{Var}=\frac{1-p}{p^2}=30,\quad \sigma\approx 5.5", INK, 34)
        self.say(*self.put(spread, clear=True))
        self.checks()

    def checks(self) -> None:
        other = words("the other two shapes: one number each", INK, 28)
        self.say(
            *self.mark(5),
            self.reshape(binomial_pmf(10, 0.5)),
            self.retag("Binomial"),
            *self.put(other, clear=True),
        )
        heads = words("10 flips, exactly 5 heads")
        self.say(
            *self.put(heads, clear=True), *self.put(tex(r"\binom{10}{5}/2^{10} = \frac{252}{1024}", INK, 34))
        )
        self.say(*self.put(tex(rf"\approx {comb(10, 5) / 2**10:.3f}", PEACH, 38)))
        top = self.axes.c2p(0, poisson_pmf(4)[0])
        arrow = Arrow(top + UP * 1.0 + RIGHT * 0.9, top, buff=0.05, color=PEACH)
        flag = VGroup(arrow, words("k = 0", PEACH, 24).next_to(arrow.get_start(), UP, 0.1))
        silent = words("trades at 4 a minute: a silent minute")
        self.say(
            FadeOut(*self.extras),
            self.reshape(poisson_pmf(4)),
            self.retag("Poisson"),
            *self.put(silent, clear=True),
            *self.put(tex(rf"e^{{-4}} \approx {exp(-4):.4f}", PEACH, 38)),
            FadeIn(flag),
        )
        self.extras = flag

    def back_to_question(self) -> None:
        rows = VGroup(
            tex(r"T \sim \text{Geometric}\left(p=\tfrac16\right)", INK),
            tex(r"E = 1 + \tfrac56 E \;\Rightarrow\; E = 6", PEACH),
            tex(r"\text{two sixes: } 6 + 6 = 12", INK),
            tex(rf"P(\text{{at least two sixes in 10}}) \approx {at_least_two_sixes():.4f}", INK),
            tex(rf"P(\text{{an order in a minute}}) = 1 - e^{{-3}} \approx {at_least_one_order():.4f}", INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        rows.scale_to_fit_width(min(rows.width, 12)).move_to(DOWN * 0.3)
        ask = words("How many rolls until a six?", GHOST, 30).move_to(UP * 2.9)
        self.say(FadeOut(self.axes, self.bars, self.tag, *self.extras, *self.panel), FadeIn(rows[0], ask))
        for row in rows[1:]:
            self.say(FadeIn(row))
        self.rows = VGroup(rows, ask)

    def recap(self) -> None:
        points = [
            "Geometric: tries to a success. Mean 1/p.",
            "Binomial: n tries. Mean np, variance np(1 − p).",
            "Poisson: rate λ. Mean and variance λ.",
            "Normal: 68%, 95%, 99.7% within 1, 2, 3 σ.",
            "Name the distribution first.",
        ]
        rows = VGroup(*(words(p, INK, 32) for p in points)).arrange(DOWN, aligned_edge=LEFT).shift(UP * 0.5)
        more = words("Page: the distributions demo · Notebook: the exercises", PEACH, 28)
        more.next_to(rows, DOWN, 0.8)
        self.say(FadeOut(self.rows), FadeIn(rows[0]), hold=0.5)
        for row in rows[1:]:
            self.say(FadeIn(row))
        self.say(FadeIn(more))
