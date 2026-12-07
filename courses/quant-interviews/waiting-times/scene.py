"""Step 15, Waiting times: the video for the page in this folder (see `script.md`)."""

import random
from fractions import Fraction
from math import exp, prod
from pathlib import Path

import manim as mn
from video_style import GHOST as GH
from video_style import INK as IN
from video_style import LAVENDER as LV
from video_style import MINT as MT
from video_style import PEACH as PK
from video_style import LessonScene
from voice_track import script_lines

LINES = script_lines(Path(__file__).parent)
FACES, SEED, RUNS, RUN_SEED = 6, 21, 20000, 2024
FACE_Y, TAPE_Y, STAGE_Y, LABEL_Y, LEFT_X, PITCH = 2.35, 1.1, -0.4, -1.45, -6.0, 1.1


def stage_waits(n: int) -> list[Fraction]:
    return [Fraction(n, n - k) for k in range(n)]


def coupon(n: int) -> Fraction:
    return sum(stage_waits(n), Fraction(0))


def pair_chance(p: Fraction) -> Fraction:
    return 2 * p * (1 - p)


def fair_from_biased(p: Fraction) -> Fraction:
    return 2 / pair_chance(p)


def roll_until_all(gen: random.Random) -> list[int]:
    rolls: list[int] = []
    while len(set(rolls)) < FACES:
        rolls.append(gen.randint(1, FACES))
    return rolls


def stage_ends(rolls: list[int]) -> list[int]:
    return [i for i, face in enumerate(rolls) if face not in rolls[:i]]


def rng(seed: int) -> random.Random:
    return random.Random(seed)  # noqa: S311 - seeded on purpose: the picture must repeat


def simulated_mean() -> float:
    gen = rng(RUN_SEED)
    return sum(len(roll_until_all(gen)) for _ in range(RUNS)) / RUNS


def birthday_match(people: int) -> float:
    return 1 - prod((365 - i) / 365 for i in range(people))


def decimal(x: float | Fraction, places: int = 4) -> str:
    return f"{float(x):.{places}f}"


def m(tex: str, colour: object = IN, size: int = 36) -> tuple:
    return "$" + tex, size, colour


def t(text: str, colour: object = IN, size: int = 28) -> tuple:
    return text, size, colour


def make(item: tuple) -> mn.MathTex | mn.Text:
    text, size, colour = item
    shape = mn.MathTex if text[0] == "$" else mn.Text
    return shape(text.removeprefix("$"), color=colour, font_size=size)


def fr(f: Fraction) -> str:
    return rf"\frac{{{f.numerator}}}{{{f.denominator}}}"


def tile(text: str, side: float, colour: object) -> mn.VGroup:
    return mn.VGroup(mn.Square(side, color=colour), mn.Text(text, font_size=int(side * 40), color=colour))


def strip(y: float, marks: set[int], colour: object) -> mn.VGroup:
    cells = [mn.Square(0.2, color=GH).move_to([-5.4 + i * 0.22, y, 0]) for i in range(50)]
    for i in marks:
        cells[i].set_fill(colour, 0.9).set_stroke(colour)
    return mn.VGroup(*cells)


OPTIONS = {  # per line: position, clear first, panel after, run time, hold
    0: {"run_time": 1.5}, 4: {"after": True, "run_time": 7.0, "hold": 0.6}, 25: {"clear": True, "px": 0},
    27: {"px": 4.0}, 28: {"px": 0, "top": 2.6}, 35: {"top": 1.0}, 43: {"clear": True, "top": 2.8},
    49: {"clear": True, "px": 4.0, "top": 3.0},
}  # fmt: skip


def panels() -> list[list[tuple]]:
    value, toys = coupon(6), coupon(10)
    terms = " + ".join(f"{float(w):g}" for w in stage_waits(6))
    pair, flips = pair_chance(Fraction(7, 10)), fair_from_biased(Fraction(7, 10))
    mean, sim, d = Fraction(253, 365), simulated_mean(), decimal
    return [
        [t("roll a fair die until\nevery face has shown", PK, 34)],
        [t("at least 6 rolls;\nrepeats waste some")],
        [t("cut into stages,\none per new face", PK), t("add the stages up", GH)],
        [t("each face lights up the\nfirst time it shows")],
        [t(f"this run: {len(roll_until_all(rng(SEED)))} rolls", PK, 34)],
        [t("stage 1: chance 6/6", PK), t("exactly one roll")],
        [t("stage 2: chance 5/6", PK), t("five of six faces are new")],
        [m(r"k \text{ lit: } \frac{6-k}{6}", PK, 44), t("shrinks as the lights fill", GH)],
        [t("one stage = repeat a try\nuntil it succeeds"), t("average length?", PK)],
        [t("chance p each try,\nindependent"), m(r"E = \text{average tries}", PK, 34)],
        [m(r"\text{success: } p", PK), t("stop after 1 try")],
        [m(r"\text{fail: } 1 - p", MT), t("1 try spent, start again")],
        [m(r"E = 1 + (1 - p)\,E", PK, 46)],
        [m(r"pE = 1"), m(r"E = \frac{1}{p}", PK, 56)],
        [m(r"p = \tfrac{1}{6}"), m(rf"E = {1 / Fraction(1, 6)}", PK, 52)],
        [t("a second route:\ntail sum (step 13)", GH)],
        [m(r"P(\text{at least } k \text{ tries}) = (1-p)^{k-1}", IN, 30)],
        [m(r"E = \sum_{k \ge 1} (1-p)^{k-1} = \frac{1}{p}", PK, 38), t("geometric series", GH, 26)],
        [m(r"\text{stage wait} = \frac{1}{\text{chance}}", PK)],
        [m(r"\text{total} = \text{stage}_1 + \dots + \text{stage}_6", IN, 30), t("sum of the averages", MT)],
        [m(terms, IN, 32), m(rf"= {d(value, 1)} = {fr(value)}", PK, 46)],
        [m(r"n\left(1 + \tfrac12 + \tfrac13 + \dots + \tfrac1n\right)", PK, 34)],
        [m(r"H_n = 1 + \tfrac12 + \dots + \tfrac1n", IN, 34), m(r"\approx n \ln n", PK, 44)],
        [m(r"r\text{-th success: } \frac{r}{p}", PK, 42), t("r geometric waits in a row", GH, 26)],
        [m(rf"3 \times 6 = {3 / Fraction(1, 6)}", PK, 46), t("three sixes", GH)],
        [t("play it: a seeded simulation"), m(rf"\approx {sim:.1f}", PK, 52)],
        [m(rf"10\,H_{{10}} = {fr(toys)}"), m(rf"\approx {d(toys, 2)}", PK, 44)],
        [t("the last toy alone:\n10 boxes", PK)],
        [t("fair coin from a biased one", IN, 34), t("heads with chance 0.7", GH)],
        [t("HT → heads,  TH → tails", IN, 36), t("else flip again", GH)],
        [m(r"0.7 \times 0.3 \ = \ 0.3 \times 0.7", PK, 44), t("a decided pair is fair", MT)],
        [m(rf"2 \times 0.7 \times 0.3 = {d(pair, 2)}", PK, 44), t("costs 2 flips", GH)],
        [t("rounds: a geometric wait"), m(r"\frac{1}{0.42} \text{ rounds, 2 flips each}", PK)],
        [
            m(r"\frac{2}{2p(1-p)} = \frac{1}{p(1-p)}", IN, 40),
            m(rf"\frac{{100}}{{21}} \approx {d(flips, 2)}", PK, 44),
        ],
        [t("how long until  →  how many in a fixed time")],
        [t("3 fills per minute", IN, 32), m(r"\text{each slice: } 0.003", PK, 38)],
        [m(r"\text{Bin}(1000,\ 0.003)"), t("a thousand yes or no pieces", GH)],
        [m(r"1000 \times 0.003 = 3", PK, 44), t("the average count", GH)],
        [m(rf"0.997^{{1000}} \approx {d((1 - 0.003) ** 1000, 5)}", PK, 46)],
        [m(rf"e^{{-3}} \approx {d(exp(-3))}", PK, 46), t("the Poisson", MT)],
        [
            m(r"P(k \text{ arrivals}) = e^{-\lambda}\,\frac{\lambda^k}{k!}", PK, 40),
            m(r"\text{mean } \lambda = np"),
        ],
        [m(r"\text{second desk: } +0.002", IN, 34), t("both in one slice: negligible", GH)],
        [m(r"0.005 \text{ a slice} \to \text{Poisson } 5", PK)],
        [t("many rare, weakly dependent events"), t("≈ Poisson, mean = sum of their chances", PK)],
        [m(rf"\text{{hats: mean }} 1 \Rightarrow e^{{-1}} \approx {d(exp(-1))}", PK)],
        [m(rf"\text{{5 hats: }} \frac{{44}}{{120}} \approx {d(44 / 120)}", MT)],
        [
            t("23 people: 253 pairs", GH),
            m(r"\frac{253}{365}"),
            m(rf"e^{{-253/365}} \approx {d(exp(-mean))}", PK, 42),
        ],
        [
            m(rf"P(\text{{match}}) \approx {d(1 - exp(-mean))}", PK),
            m(rf"\text{{exact }} {d(birthday_match(23))}", MT),
        ],
        [t("mean by indicators", IN, 32), m(r"P(\text{none}) \approx e^{-\text{mean}}", PK, 46)],
        [m(r"\frac{6-k}{6} \ \Rightarrow \ \frac{6}{6-k}", PK, 44)],
        [m(terms, IN, 32), m(r"= 14.7", PK, 52), t(f"simulation agrees: ≈ {sim:.1f}", MT)],
    ]


class WaitingTimes(LessonScene):
    def construct(self) -> None:
        self.add(mn.Text("Waiting times", font_size=30, color=GH).to_corner(mn.UL))
        self.rolls = roll_until_all(rng(SEED))
        self.panel, self.px, self.top, self.on = mn.VGroup(), 4.0, 3.0, mn.VGroup()
        self.build_board()
        self.extras = {
            0: lambda: self.show(*self.tiles),
            3: lambda: self.show(self.heads[0]),
            4: lambda: [self.run_animation(), *self.show(self.heads[1])],
            5: lambda: self.stage_in(0),
            6: lambda: self.stage_in(1),
            7: lambda: self.show(*self.chances[2:]),
            18: lambda: self.swap(self.chances, self.waits),
            20: lambda: self.swap(self.waits, self.sums),
            26: lambda: self.show(self.bars),
            27: lambda: [self.bars[-1].animate.set_color(PK)],
            28: lambda: self.hide(self.bars),
            35: lambda: self.show(self.strips[0]),
            41: lambda: self.show(self.strips[1]),
            49: lambda: self.show(*self.tiles, *self.cells, *self.boxes, self.heads, *self.chances),
            50: lambda: self.swap(self.chances, self.waits),
        }
        for i, items in enumerate(panels()):
            self.step(i, items, OPTIONS.get(i, {}))
        self.recap()

    def build_board(self) -> None:
        at = [LEFT_X + j * PITCH for j in range(FACES)]
        faces = [tile(str(j + 1), 0.8, GH) for j in range(FACES)]
        self.tiles = [f.move_to([x, FACE_Y, 0]) for f, x in zip(faces, at, strict=True)]
        ends = stage_ends(self.rolls)
        cells = [tile(str(f), 0.4, PK if i in ends else GH) for i, f in enumerate(self.rolls)]
        self.cells = [c.move_to([LEFT_X - 0.1 + i * 0.45, TAPE_Y, 0]) for i, c in enumerate(cells)]
        self.boxes = [tile(str(j + 1), 0.8, IN).move_to([x, STAGE_Y, 0]) for j, x in enumerate(at)]
        heads = [("faces lit", FACE_Y + 0.5), ("rolls", TAPE_Y + 0.4), ("stages", STAGE_Y + 0.6)]
        self.heads = mn.VGroup(
            *[make(t(s, GH, 20)).move_to([LEFT_X - 0.4, y, 0], aligned_edge=mn.LEFT) for s, y in heads]
        )
        self.chances = [self.label(FACES - j, FACES, GH).move_to([x, LABEL_Y, 0]) for j, x in enumerate(at)]
        self.waits = [self.label(FACES, FACES - j, PK).move_to([x, LABEL_Y, 0]) for j, x in enumerate(at)]
        sums = [make(t(f"{float(w):g}", PK)) for w in stage_waits(FACES)]
        self.sums = [s.move_to([x, LABEL_Y, 0]) for s, x in zip(sums, at, strict=True)]
        bars = [
            mn.Rectangle(width=0.4, height=float(w) * 0.25, color=MT, fill_opacity=0.5)
            for w in stage_waits(10)
        ]
        self.bars = mn.VGroup(*bars)
        self.bars.arrange(mn.RIGHT, buff=0.12, aligned_edge=mn.DOWN).move_to([-3.2, -0.6, 0])
        label = make(t("one minute = 1000 slices (50 shown)", GH, 22)).move_to([0, 3.3, 0])
        self.strips = [mn.VGroup(strip(2.6, {7, 19, 40}, PK), label), strip(2.1, {3, 25}, LV)]

    def label(self, top: int, bottom: int, colour: object) -> mn.MathTex:
        return make(m(rf"\frac{{{top}}}{{{bottom}}}", colour, 40))

    def show(self, *mobs: object) -> list:
        self.on.add(*mobs)
        return [mn.FadeIn(x) for x in mobs]

    def hide(self, *mobs: object) -> list:
        self.on.remove(*mobs)
        return [mn.FadeOut(x) for x in mobs]

    def swap(self, old: list, new: list) -> list:
        return [*self.hide(*old), *self.show(*new)]

    def step(self, i: int, items: list[tuple], options: dict) -> None:
        self.px, self.top = options.get("px", self.px), options.get("top", self.top)
        new = mn.VGroup(*(make(x) for x in items)).arrange(mn.DOWN, buff=0.3)
        new.scale_to_fit_width(min(new.width, 4.8 if self.px else 11))
        new.move_to([self.px, self.top - new.height / 2, 0])
        old, self.panel = self.panel, new
        clear = options.get("clear", False)
        gone = mn.FadeOut(old, *self.on, run_time=0.3) if clear else mn.FadeOut(old)
        self.on = mn.VGroup() if clear else self.on
        extra = self.extras.get(i, list)()
        if options.get("after"):  # the panel appears once the animation is done
            plan = [mn.Succession(mn.FadeOut(old, run_time=0.3), mn.AnimationGroup(*extra), mn.FadeIn(new))]
        else:
            shown = mn.AnimationGroup(mn.FadeIn(new), *extra)
            plan = [mn.Succession(gone, shown)] if clear else [gone, shown]
        self.say(*plan, run_time=options.get("run_time", 1.0), hold=options.get("hold", self.hold(i)))

    def hold(self, i: int) -> float:
        words = len(LINES[i].split())
        return 0.9 if words >= 28 else 0.4 if words >= 22 else 0.0

    def stage_in(self, k: int) -> list:
        ends = stage_ends(self.rolls)
        span = mn.VGroup(*self.cells[(ends[k - 1] + 1 if k else 0) : ends[k] + 1])
        box = mn.SurroundingRectangle(span, color=PK, buff=0.08)
        first = self.show(*self.boxes, self.heads[2]) if k == 0 else []
        return [*first, *self.show(self.chances[k]), mn.ShowPassingFlash(box, time_width=1.0)]

    def run_animation(self) -> mn.Succession:
        lit: set[int] = set()
        steps = []
        self.on.add(*self.cells)
        for cell, face in zip(self.cells, self.rolls, strict=True):
            parts = [mn.FadeIn(cell)]
            if face not in lit:
                lit.add(face)
                parts.append(self.tiles[face - 1].animate.set_color(PK).build())
            steps.append(mn.AnimationGroup(*parts))
        return mn.Succession(*steps)

    def recap(self) -> None:
        points = [
            m(r"E = \frac{1}{p}", PK, 44),
            m(r"r\text{-th success: } \frac{r}{p}; \ \text{coupon collector: } nH_n", MT, 28),
            m(r"\text{fair from biased: } \frac{1}{p(1-p)} \text{ flips}", IN, 28),
            t("rare, weakly dependent: Poisson, mean by indicators", LV),
            t("page: variants, problems · drill: expectation", GH),
        ]
        cards = mn.VGroup(*(make(x) for x in points)).arrange(mn.DOWN, buff=0.3).move_to([0, 0.2, 0])
        self.say(mn.FadeOut(self.panel, *self.on), mn.FadeIn(cards[0]), hold=0.4)
        for card in cards[1:]:
            self.say(mn.FadeIn(card), hold=0.4 if card is cards[-1] else 0)
        self.wait(1)
