"""Step 17, Symmetry of iid draws: the video for the page in this folder (see `script.md`)."""

import random
from fractions import Fraction
from itertools import permutations
from math import fsum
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
RUN_SEED, REC_SEED, SIM_SEED, RUNS, SHOWN = 69, 64, 7, 20000, 8
BASE, SCALE, X0, PITCH = -1.0, 2.6, -6.2, 0.8
FIVE = [0.9, 0.2, 0.55, 0.4, 0.7]  # the first largest, the second smallest
SIX = [0.55, 0.95, 0.7, 0.4, 0.2, 0.8]  # the largest at 2, the smallest at 5
COLOURS = {"I": IN, "G": GH, "P": PK, "M": MT, "L": LV}


def rng(seed: int) -> random.Random:
    return random.Random(seed)  # noqa: S311 - seeded on purpose: the picture must repeat


def beat_first_run(seed: int) -> list[float]:
    gen = rng(seed)
    draws = [gen.uniform(0.15, 1.0), gen.uniform(0.15, 1.0)]
    while draws[-1] < draws[0]:
        draws.append(gen.uniform(0.15, 1.0))
    return draws


def records_run(seed: int) -> list[float]:
    gen = rng(seed)
    return [gen.uniform(0.15, 1.0) for _ in range(10)]


def record_positions(draws: list[float]) -> list[int]:
    return [i for i, x in enumerate(draws) if all(x > y for y in draws[:i])]


def simulate_waits(seed: int) -> list[int]:
    gen, waits = rng(seed), []
    for _ in range(RUNS):
        first, count = gen.random(), 2
        while gen.random() < first:
            count += 1
        waits.append(count)
    return waits


def harmonic_float(n: int) -> float:
    return fsum(1 / k for k in range(1, n + 1))


def block_sum(first: int, last: int) -> Fraction:
    return sum((Fraction(1, k) for k in range(first, last + 1)), Fraction(0))


def decimal(x: float | Fraction, places: int = 3) -> str:
    return f"{float(x):.{places}f}"


def fr(f: Fraction) -> str:
    return str(f.numerator) if f.denominator == 1 else rf"\frac{{{f.numerator}}}{{{f.denominator}}}"


def parse(spec: str) -> mn.MathTex | mn.Text:
    text = spec.removeprefix("$")
    size, words = text[1:].split(" ", 1)
    shape = mn.MathTex if spec[0] == "$" else mn.Text
    return shape(words, color=COLOURS[text[0]], font_size=int(size))


def bar(h: float, x: float, colour: object, wide: float = 0.5, base: float = BASE) -> mn.Rectangle:
    rect = mn.Rectangle(width=wide, height=h, color=colour, fill_opacity=0.85)
    return rect.move_to([x, base + h / 2, 0])


def row(heights: list[float], colours: dict[int, object]) -> list[mn.Mobject]:
    xs = [X0 + i * PITCH for i in range(len(heights))]
    bars = [bar(h * SCALE, x, colours.get(i, IN)) for i, (h, x) in enumerate(zip(heights, xs, strict=True))]
    return [*bars, *(parse(f"G20 {i + 1}").move_to([x, BASE - 0.25, 0]) for i, x in enumerate(xs))]


# One string per script line: items split by " ;; ", each "[$]<colour I/G/P/M/L><size> <text>"; "$" = maths.
PANELS = [
    "P32 draw independent continuous numbers ;; I28 stop at the first bigger than the first draw",
    "I28 the first draw counts as one ;; P34 how many draws, on average?",
    "P32 P(still going after n draws) ;; G28 then add those chances",
    "P28 the first draw ;; G24 a dashed line marks its height",
    "I26 keep drawing while below the line ;; L26 stop at the first bar above it",
    "P34 this run: 6 draws",
    "I28 still going after 4 draws ;; P28 first bar = tallest of the 4",
    "$P30 P(\\text{first of } n \\text{ is the largest})\\ ? ;; G28 could draws tie?",
    "$P34 P(\\text{one exact value}) = 0 ;; M28 so: never a tie",
    "I30 3 draws: 6 arrangements ;; $P40 3 \\times 2 \\times 1 = 6",
    ("G24 independent, one distribution: ;; I28 no arrangement favoured ;; $P42 \\frac{1}{6} \\text{ each}"),
    "$I40 n! \\text{ arrangements} ;; $P40 \\frac{1}{n!} \\text{ each} ;; M28 symmetry",
    "I28 first draw tallest: ;; $P44 2 \\text{ of } 6",
    "$P46 \\frac{2}{6} = \\frac{1}{3} ;; G24 second draw tallest: 2 of 6\nthird draw tallest: 2 of 6",
    "I26 n equal chances, one is the largest ;; $P48 \\frac{1}{n} \\text{ each}",
    "$P36 T = \\text{draws made} ;; $I28 T > n \\iff \\text{first is largest of } n",
    "$P40 P(T > n) = \\frac{1}{n} \\quad (n \\ge 1)",
    "G24 still going after n draws ;; $P44 1,\\ \\frac{1}{2},\\ \\frac{1}{3}",
    "G24 tail sum (step 13) ;; $P34 E[T] = \\sum_{k \\ge 1} P(T \\ge k)",
    (
        "$I32 P(T \\ge k+1) = P(T > k) ;; $I32 P(T \\ge 1) = 1 ;; $I32 P(T \\ge 2) = 1 ;; "
        "$I32 P(T \\ge 3) = \\frac{1}{2} ;; $I32 P(T \\ge 4) = \\frac{1}{3}"
    ),
    "$P32 E[T] = 1 + 1 + \\frac12 + \\frac13 + \\cdots ;; G26 1 + the harmonic sum",
    ("$I32 \\frac13 + \\frac14 \\ge \\frac14 + \\frac14 = \\frac12"),
    "$I32 \\frac15 + \\dots + \\frac18 \\ge 4 \\times \\frac18 = \\frac12",
    "G24 each block: at least a half ;; $P48 E[T] = \\infty",
    "$M38 P(T > n) = \\frac{1}{n} \\to 0 ;; I28 T is finite for sure ;; $P40 E[T] = \\infty",
    "$P32 \\sum_{k=1}^{10^6} \\frac{1}{k} \\approx @h6@ ;; G26 grows like ln n",
    "I30 20,000 runs, seeded ;; G24 count runs still going after n draws",
    "P30 peach: 1 / n ;; L30 lavender: simulation",
    "P32 half stop at draw 2 ;; I28 one run: thousands of draws ;; G24 the sample average never settles",
    "I30 5 draws: ;; P30 first largest,\nsecond smallest?",
    "I26 the first is the largest ;; $P56 \\frac{1}{5}",
    "I26 the other four: same situation ;; I24 the second is their smallest ;; $P56 \\frac{1}{4}",
    "$P42 \\frac{1}{5} \\times \\frac{1}{4} = \\frac{1}{20} ;; M28 listing 120 orderings: 6",
    "P28 record: bigger than\nevery draw before ;; G24 the first draw always is",
    "I26 draw k is a record\n= largest of the first k ;; $P56 \\frac{1}{k}",
    "G24 yes or no indicator (step 14) ;; $P34 E[\\text{records}] = 1 + \\frac12 + \\frac13 + \\cdots",
    "$I34 1 + \\frac12 + \\dots + \\frac{1}{10} ;; $P38 = \\frac{7381}{2520} \\approx @h10@",
    (
        "$P34 n \\text{ draws: } H_n \\text{ records} ;; "
        "$M28 \\text{all orderings of 7 draws:} ;; $M28 \\text{exactly } H_7"
    ),
    "P30 largest before smallest? ;; G22 peach: largest, lavender: smallest",
    "I28 swap the two positions ;; G24 largest first  <->  smallest first",
    "$P64 \\frac{1}{2} ;; M28 6 draws: 360 of 720",
    "$I28 T > n \\iff \\text{first is largest of } n ;; $P40 P(T > n) = \\frac{1}{n}",
    "$P40 E[T] = \\infty ;; G26 1 + the harmonic sum ;; I28 T finite for sure",
    "G26 step 16: uniform stopping value\nneeds an integral ;; P30 here: only symmetry",
]


def panels() -> list[list[str]]:
    values = {
        "h6": decimal(harmonic_float(10**6), 2),
        "h10": decimal(block_sum(1, 10)),
    }
    found = []
    for spec in PANELS:
        filled = spec
        for key, value in values.items():
            filled = filled.replace(f"@{key}@", value)
        found.append(filled.split(" ;; "))
    return found


OPTIONS = {  # per line: panel x, panel top, clear the screen first
    0: {"px": 0, "top": 1.4}, 3: {"px": 4.0, "top": 3.0}, 9: {"clear": True}, 15: {"clear": True},
    17: {"clear": True}, 29: {"clear": True}, 33: {"clear": True}, 38: {"clear": True}, 41: {"clear": True},
}  # fmt: skip


def hold(i: int) -> float:
    words = len(LINES[i].split())
    return 0.9 if words >= 28 else 0.4 if words >= 22 else 0.3 if i == 43 else 0.0  # 44: voice clip


def box(mobs: list[mn.Mobject], colour: object = IN, buff: float = 0.1) -> mn.SurroundingRectangle:
    return mn.SurroundingRectangle(mn.VGroup(*mobs), color=colour, buff=buff)


class IidSymmetry(LessonScene):
    def construct(self) -> None:
        self.waits = simulate_waits(SIM_SEED)
        self.add(mn.Text("Symmetry: beat the first", font_size=30, color=GH).to_corner(mn.UL))
        self.panel, self.px, self.top, self.on = mn.VGroup(), 4.0, 3.0, mn.VGroup()
        self.build_run()
        self.build_cells()
        self.build_chart()
        self.build_rows()
        run = self.run
        self.extras = {
            3: lambda: self.show(run[0], run[len(self.draws)], self.line),
            4: lambda: [self.arrive()],
            5: lambda: self.show(self.stop),
            6: lambda: self.show(self.run_box),
            9: lambda: self.show(*self.cells),
            12: lambda: self.show(*self.firsts),
            15: lambda: self.show(*run, self.run_box, self.stop),
            17: lambda: self.show(self.caption, *self.chart[:3], *self.nums[:3], *self.fracs),
            19: lambda: self.show(*self.chart[3:], *self.nums[3:]),
            27: lambda: self.show(*self.sims),
            29: lambda: self.show(*self.five),
            30: lambda: self.show(self.box1),
            31: lambda: self.show(self.box4),
            32: lambda: self.show(*self.grid),
            33: lambda: self.show(*self.recs),
            34: lambda: self.show(self.rec_box),
            38: lambda: self.show(*self.six),
            39: self.swap,
            41: lambda: self.show(*run, self.run_box),
        }
        for i, items in enumerate(panels()):
            self.step(i, items, OPTIONS.get(i, {}))
        self.recap()

    def build_run(self) -> None:
        self.draws = draws = beat_first_run(RUN_SEED)
        last, y = len(draws) - 1, BASE + draws[0] * SCALE
        self.run = row(draws, {0: PK, last: LV})
        self.stop = parse("L22 stop").move_to([X0 + last * PITCH, BASE + draws[last] * SCALE + 0.3, 0])
        self.line = mn.DashedLine([X0 - 0.4, y, 0], [X0 + last * PITCH + 0.4, y, 0], color=PK)
        self.run_box = box(self.run[:4])

    def build_cells(self) -> None:
        self.cells, self.firsts = [], []
        for k, perm in enumerate(permutations(range(3))):
            cx, base = -5.6 + (k % 3) * 1.9, 1.4 if k < 3 else -0.9
            bars = [
                bar((r + 1) * 0.4, cx + (j - 1) * 0.42, PK if j == 0 else GH, 0.3, base)
                for j, r in enumerate(perm)
            ]
            self.cells.extend(bars)
            if perm[0] == 2:  # the first draw is the tallest
                self.firsts.append(box(bars, PK, 0.15))

    def build_chart(self) -> None:
        ns = range(1, SHOWN + 1)
        xs = {n: -6.0 + (n - 1) * PITCH for n in ns}
        self.chart = [bar(SCALE / n, xs[n], PK) for n in ns]
        self.sims = [bar(sum(w > n for w in self.waits) / RUNS * SCALE, xs[n], LV, 0.2) for n in ns]
        self.nums = [parse(f"G20 {n}").move_to([xs[n], BASE - 0.25, 0]) for n in ns]
        self.caption = parse("G22 chance still going after n draws").move_to([-3.0, 2.6, 0])
        fracs = [parse("$I28 " + fr(Fraction(1, n))) for n in (1, 2, 3)]
        self.fracs = [
            f.move_to([xs[n], BASE + SCALE / n + 0.45, 0]) for n, f in zip((1, 2, 3), fracs, strict=True)
        ]

    def build_rows(self) -> None:
        self.five = row(FIVE, {0: PK, 1: LV})
        self.box1, self.box4 = box(self.five[:1], PK), box(self.five[1:5], GH)
        hits = {i for i, p in enumerate(permutations(range(5))) if p[0] == 4 and p[1] == 0}
        self.grid = [mn.Square(0.17, color=PK if i in hits else GH) for i in range(120)]
        for i, s in enumerate(self.grid):
            s.set_fill(PK, 0.9 if i in hits else 0.0).move_to(
                [2.9 + (i % 12) * 0.2, 0.7 - (i // 12) * 0.2, 0]
            )
        draws = records_run(REC_SEED)
        marks = dict.fromkeys(record_positions(draws), PK)
        self.recs = row(draws, {i: marks.get(i, GH) for i in range(10)})
        self.rec_box = box(self.recs[:4])
        self.six = row(SIX, {1: PK, 4: LV})

    def show(self, *mobs: object) -> list:
        self.on.add(*mobs)
        return [mn.FadeIn(x) for x in mobs]

    def arrive(self) -> mn.Succession:
        rest = [*self.run[1 : len(self.draws)], *self.run[len(self.draws) + 1 :]]
        self.on.add(*rest)
        return mn.Succession(*(mn.FadeIn(x, run_time=0.4) for x in rest))

    def swap(self) -> list:
        big, small = self.six[1], self.six[4]
        return [big.animate.set_x(small.get_x()), small.animate.set_x(big.get_x())]

    def step(self, i: int, items: list[str], options: dict) -> None:
        self.px, self.top = options.get("px", self.px), options.get("top", self.top)
        new = mn.VGroup(*(parse(x) for x in items)).arrange(mn.DOWN, buff=0.3)
        new.scale_to_fit_width(min(new.width, 4.8 if self.px else 11))
        new.move_to([self.px, self.top - new.height / 2, 0])
        old, self.panel = self.panel, new
        clear = options.get("clear", False)
        gone = mn.FadeOut(old, *self.on, run_time=0.3) if clear else mn.FadeOut(old)
        self.on = mn.VGroup() if clear else self.on
        fast = {"rate_func": lambda x: mn.smooth(min(1.0, 5 * x))} if i == 4 else {}  # swap in ~1 s of 5
        gone = mn.FadeOut(old, **fast) if fast else gone
        shown = mn.AnimationGroup(mn.FadeIn(new, **fast), *self.extras.get(i, list)())
        plan = [mn.Succession(gone, shown)] if clear else [gone, shown]
        self.say(*plan, run_time=5.0 if i == 4 else 1.0, hold=hold(i))

    def recap(self) -> None:
        points = [
            r"$P38 \text{no ties: each draw the largest of } n \text{ with } \frac{1}{n}",
            r"$M38 P(T > n) = \frac{1}{n}: \ T \text{ finite, } E[T] = \infty",
            r"$L38 \text{record } k: \frac{1}{k}; \quad n \text{ draws: } H_n \text{ records}",
            "G32 page: variants, problems · drill: continuous random variables",
        ]
        cards = mn.VGroup(*(parse(x) for x in points)).arrange(mn.DOWN, buff=0.4).move_to([0, 0.2, 0])
        self.say(mn.FadeOut(self.panel, *self.on), mn.FadeIn(cards[0]), hold=0.4)
        for card in cards[1:]:
            self.say(mn.FadeIn(card), hold=0.4 if card is cards[-1] else 0)
        self.wait(1)
