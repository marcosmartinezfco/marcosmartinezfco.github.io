"""Step 18, Exponential waits and the bus paradox: the video for the page in this folder (see `script.md`)."""

import random
import re
from bisect import bisect_right
from fractions import Fraction
from functools import cache
from itertools import pairwise
from math import exp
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
RATE, RATE_B, WINDOW, YOU = Fraction(1, 10), Fraction(1, 15), 100, 53.0
SIM_SEED, SIM_HORIZON, SIM_DRAWS = 5, 2_000_000, 200_000
PICTURE_SEED, RACE_SEED = 112, 1
X0, X1, TOP_Y, TABLE_Y, PANEL_Y = -6.4, 6.4, 2.0, -0.5, -1.6


def expected_wait(second: Fraction, mean: Fraction) -> Fraction:
    return second / (2 * mean)  # E[G^2] / (2 E[G])


def race(rate_a: Fraction, rate_b: Fraction) -> tuple[Fraction, Fraction]:
    return rate_a + rate_b, rate_a / (rate_a + rate_b)  # first-bus rate, P(A first)


def expected_max(rate: Fraction) -> Fraction:
    return 1 / (2 * rate) + 1 / rate  # the first of two at twice the rate, then a fresh wait


def bus_times(seed: int, horizon: float, mean: float = 10.0) -> list[float]:
    gen = random.Random(seed)  # noqa: S311 - seeded on purpose: the picture must repeat
    times, now = [], 0.0
    while now < horizon:
        now += gen.expovariate(1 / mean)
        times.append(now)
    return times


def in_window(times: list[float]) -> list[float]:
    return [b for b in times if b < WINDOW]


def picture_run() -> list[float]:
    return in_window(bus_times(PICTURE_SEED, WINDOW))  # 10 buses; YOU lands mid-way in the longest gap


def race_run() -> tuple[list[float], list[float]]:
    a, b = bus_times(RACE_SEED, WINDOW, 10), bus_times(RACE_SEED + 1000, WINDOW, 15)
    return in_window(a), in_window(b)  # 11 and 5 buses; A comes first


@cache
def simulate() -> tuple[float, float]:
    """Average wait and time since the last bus, over many random moments in one long run."""
    buses = bus_times(SIM_SEED, SIM_HORIZON)
    gen = random.Random(SIM_SEED + 1)  # noqa: S311 - seeded on purpose
    wait = since = 0.0
    for _ in range(SIM_DRAWS):
        you = gen.uniform(1000, SIM_HORIZON - 1000)
        i = bisect_right(buses, you)
        wait, since = wait + buses[i] - you, since + you - buses[i - 1]
    return wait / SIM_DRAWS, since / SIM_DRAWS


def x(minutes: float) -> float:
    return X0 + (X1 - X0) * minutes / WINDOW


def tick(minutes: float, y: float, colour: object = IN, half: float = 0.25) -> mn.Line:
    return mn.Line([x(minutes), y - half, 0], [x(minutes), y + half, 0], color=colour, stroke_width=4)


def row(times: list[float], y: float, colour: object = IN) -> mn.VGroup:
    base = mn.Line([X0, y, 0], [X1, y, 0], color=GH, stroke_width=2)
    return mn.VGroup(base, *(tick(b, y, colour) for b in times))


def segment(a: float, b: float, y: float, colour: object, name: str) -> mn.VGroup:
    line = mn.Line([x(a), y, 0], [x(b), y, 0], color=colour, stroke_width=8)
    return mn.VGroup(line, t(name, 20, colour).next_to(line, mn.UP, buff=0.08))


def t(text: str, size: int = 28, colour: object = IN) -> mn.Text:
    return mn.Text(text, font_size=size, color=colour)


def m(tex: str, size: int = 36, colour: object = IN) -> mn.MathTex:
    return mn.MathTex(tex, font_size=size, color=colour)


def flash(mob: mn.Mobject) -> mn.ShowPassingFlash:
    return mn.ShowPassingFlash(mn.SurroundingRectangle(mob, color=PK, buff=0.1), time_width=1.0)


def gap_bar(a: float, b: float, hot: bool) -> mn.Rectangle:
    shape = mn.Rectangle(width=x(b) - x(a) - 0.06, height=0.14, stroke_width=0)
    return shape.set_fill(PK if hot else GH, 0.8 if hot else 0.4).move_to([(x(a) + x(b)) / 2, TOP_Y - 0.7, 0])


def slices(marks: set[int], y: float) -> mn.VGroup:
    cells = [
        mn.Square(0.4, color=PK if i in marks else GH, fill_opacity=0.8 * (i in marks)) for i in range(22)
    ]
    return mn.VGroup(*cells).arrange(mn.RIGHT, buff=0.1).move_to([0, y, 0])


COLOURS = {"P": PK, "G": GH, "I": IN, "M": MT, "L": LV}
ITEM = re.compile(r"([tm])(\d+)([PGIML]) (.*)")
# One entry per script line: items "kind size colour text" (t text, m maths) split by " ;; ";
# "@y=.4,px=3,w=6" sets where the block sits until the next "@"; <name> is a computed value.
PANELS = (
    "@y=.4 t36P a bus every 10 minutes, on average ;; t28I you walk up at a random moment",
    "t40P how long do you wait? ;; t40P how long ago did the last bus leave?",
    "t30G reported in an Optiver round: no rules given ;; t28I so we state ours",
    "t32I tiny slices of h minutes ;; t28G a bus in a slice, independent of the others",
    r"m44P P(\text{bus in a slice}) = \lambda h ;; m36I \lambda = \frac{1}{10} \text{ per minute}",
    "t32G tempting: 5, half of the 10-minute gap ;; t36P what do random buses do?",
    "@y=-.6 t28G random buses: some gaps short, some long",
    "t28P wait: forward to the next bus ;; t28L since: back to the last bus",
    "t30P a random moment falls in long gaps more often",
    r"@y=-2.4 t30I timetable: wait 0 to 10, equally likely ;; m44P \text{average wait} = 5",
    "@y=-1 t36P random buses: more than 5? ;; t30I how much more? the law of the wait",
    r"@y=-2 m40I T = \text{wait for the next bus} ;; t28G all slices empty: no bus",
    r"m48P P(T > t) = (1 - \lambda h)^{t/h}",
    r"@y=0 m48P h \to 0:\ \ e^{-\lambda t} ;; m32M \text{step 15: rate } 3,\ 1 \text{ minute: } e^{-3}",
    r"@y=-1.2,px=3.2,w=6 m48P P(T > t) = e^{-\lambda t} ;; t32M exponential",
    r"m40I E[T] = \int_0^\infty e^{-\lambda t}\,dt ;; t24G the tail sum of step 13, continuous",
    r"m44P = \frac{1}{\lambda} = <mean> ;; m32M \frac{1}{\lambda h} \text{ slices} \times h",
    r"t28G already waited s minutes ;; m32I P(T>s+t \mid T>s) ;; m32I = \frac{P(T>s+t,\ T>s)}{P(T>s)}",
    r"m44I = \frac{e^{-\lambda(s+t)}}{e^{-\lambda s}}",
    r"m44P = e^{-\lambda t} = P(T > t) ;; t32M no memory",
    "@y=-1.6,px=0,w=12 t40P Poisson process ;; t28I counts: Poisson ;; t28I gaps: independent exponentials",
    "t28G slices after you: independent of the past ;; t36P wait: a fresh exponential, mean 10",
    "t28G run the film backwards ;; t36P time since the last bus: mean 10",
    r"m56P 10 + 10 = 20 ;; t30G twice the average gap of 10",
    r"t30G chance of landing in a gap ;; m44P \propto \text{ its length } g",
    r"m48P \text{landed gap} = \frac{E[G^2]}{E[G]} ;; t28G G: a random gap",
    r"m48P E[\text{wait}] = \frac{E[G^2]}{2\,E[G]} ;; t28G stated, then checked on two cases",
    r"t30G timetable: G = 10 ;; m48P \frac{100}{20} = <table>",
    r"m32I E[G^2] = \frac{2}{\lambda^2} ;; m32I \frac{2/\lambda^2}{2/\lambda} = \frac{1}{\lambda} ;; "
    r"m44P = <mean>: \text{ gap } <gap>",
    "@y=0 t28G seeded simulation: many buses, many arrival moments",
    "@y=-.3 t26G minutes, on average",
    "@y=0 t36I new rules, same slices ;; t30P 1. two bus lines race",
    r"@y=-2 m32I P(\text{neither by } t) = e^{-t/10}\,e^{-t/15}",
    r"@y=-2.4 m36I = e^{-t/6}:\ \frac{1}{10} + \frac{1}{15} = \frac{1}{6} ;; m36P \text{mean } <first>",
    r"@y=-2 m40P P(\text{A first}) = \frac{1/10}{1/6} = \frac{<win_n>}{<win_d>}",
    r"@y=-2.2 t32I 2. two waits, mean 1: both arrived? ;; m36P \text{first: rate } 2 \to \frac{1}{2}",
    r"t30G then a fresh wait: one more ;; m56P \frac{1}{2} + 1 = \frac{<max_n>}{<max_d>}",
    r"@y=-1.6 m56P \text{wait} = <mean> ;; t30G no memory: a fresh gap",
    r"m56P 10 + 10 = 20 ;; t30G the last bus: 10 minutes ago, on average",
    r"m48P 5 \text{ timetable} \quad 10 \text{ random buses} ;; t30G long gaps catch more people",
    r"@y=0 m36P P(T > t) = e^{-\lambda t}, \ E[T] = \frac{1}{\lambda}, \text{ no memory}",
    "t32P independent exponentials race: rates add, each wins with its share",
    "t32P after the first arrival the other starts afresh: larger of two waits of mean 1 = 1/2 + 1 = 3/2",
    r"m36P E[\text{wait}] = \frac{E[G^2]}{2\,E[G]} ;; t28M 10 for exponential gaps, 5 for a timetable",
    "t28G page: variants, problems · drill: continuous random variables",
)  # fmt: skip


def values() -> dict[str, str]:
    rate, win = race(RATE, RATE_B)
    top, same = expected_max(Fraction(1)), expected_wait(2 / RATE**2, 1 / RATE)  # same: E[G^2] = 2 / rate^2
    return {
        "mean": str(1 / RATE), "gap": str(2 * same), "table": str(expected_wait(Fraction(100), Fraction(10))),
        "first": str(1 / rate), "win_n": str(win.numerator), "win_d": str(win.denominator),
        "max_n": str(top.numerator), "max_d": str(top.denominator),
    }  # fmt: skip


def parse(spec: str, fills: dict[str, str]) -> tuple[dict[str, float], list[mn.Mobject]]:
    where: dict[str, float] = {}
    if spec.startswith("@"):
        head, spec = spec.split(" ", 1)
        where = {k: float(v) for k, v in (kv.split("=") for kv in head[1:].split(","))}
    items = []
    for part in spec.split(" ;; "):
        kind, size, colour, text = ITEM.fullmatch(part).groups()
        for name, value in fills.items():
            text = text.replace(f"<{name}>", value)
        items.append((m if kind == "m" else t)(text, int(size), COLOURS[colour]))
    return where, items


# per script line: what fades in, what leaves with the old block, what is picked out with a flash
# fmt: off
RUN = "axis ticks bars you wait_seg since_seg"
SHOW = {3: "strip", 6: "axis ticks", 7: "you wait_seg since_seg", 8: "bars", 9: "table", 11: "empty brace",
        14: "axes curve", 15: "area", 17: "cut", 23: "sum_brace", 30: "sim", 32: "rows", 33: "merged mix",
        34: "first", 35: "max_rows max_first", 36: "max_fresh", 37: RUN, 38: "sum_brace"}
HIDE = {6: "strip", 10: "table", 13: "empty brace", 20: "axes curve area cut", 29: "sum_brace",
        31: f"sim {RUN}", 35: "rows merged first mix", 37: "max_rows max_first max_fresh",
        40: f"{RUN} sum_brace"}
FLASH = {8: "landed", 20: "bars", 21: "wait_seg", 22: "since_seg", 24: "bars", 37: "wait_seg",
         38: "since_seg"}
# fmt: on


class Buses(LessonScene):
    def construct(self) -> None:
        self.add(mn.Text("Exponential waits", font_size=30, color=GH).to_corner(mn.UL))
        self.panel, self.where = mn.VGroup(), {"y": PANEL_Y, "px": 0.0, "w": 12.0}
        self.build_run()
        self.build_pictures()
        fills = values()
        for i, spec in enumerate(PANELS):
            self.step(i, *parse(spec, fills))
        self.wait(1)

    def step(self, i: int, where: dict[str, float], items: list) -> None:
        self.where |= where
        new = mn.VGroup(*items).arrange(mn.DOWN, buff=0.25)
        new.scale_to_fit_width(min(new.width, self.where["w"])).move_to(
            [self.where["px"], self.where["y"], 0]
        )
        old, self.panel = self.panel, new
        gone = [getattr(self, n) for n in HIDE.get(i, "").split()]
        plan = [mn.Succession(mn.FadeOut(old, *gone, run_time=0.3), mn.FadeIn(new))]
        plan += [mn.FadeIn(*(getattr(self, n) for n in SHOW[i].split()))] if i in SHOW else []
        plan += [flash(getattr(self, FLASH[i]))] if i in FLASH else []
        words = len(LINES[i].split())
        self.say(*plan, hold=0.9 if words >= 28 else 0.4 if words >= 22 else 0.0)

    def build_run(self) -> None:
        buses = picture_run()
        ends = [
            t("0", 20, GH).move_to([X0, TOP_Y - 0.5, 0]),
            t("100 minutes", 20, GH).move_to([X1 - 0.6, TOP_Y - 0.5, 0]),
        ]
        self.axis, self.ticks = mn.VGroup(row([], TOP_Y), *ends), mn.VGroup(*(tick(b, TOP_Y) for b in buses))
        gaps = list(pairwise(buses))
        k = next(i for i, (a, b) in enumerate(gaps) if a < YOU < b)
        self.bars = mn.VGroup(*(gap_bar(a, b, i == k) for i, (a, b) in enumerate(gaps)))
        self.landed = self.bars[k]
        marker = mn.Triangle(color=PK, fill_opacity=1).scale(0.12).move_to([x(YOU), TOP_Y - 1.0, 0])
        self.you = mn.VGroup(marker, t("you", 22, PK).next_to(marker, mn.DOWN, buff=0.1))
        self.wait_seg = segment(YOU, gaps[k][1], TOP_Y + 0.5, PK, "wait")
        self.since_seg = segment(gaps[k][0], YOU, TOP_Y + 0.5, LV, "since")
        label = t("timetable: a bus every 10 minutes", 22, GH).move_to([0, TABLE_Y - 0.55, 0])
        self.table = mn.VGroup(row([10.0 * j for j in range(1, 10)], TABLE_Y, GH), label)
        self.table.add(segment(YOU, 60, TABLE_Y + 0.5, PK, ""), segment(50, YOU, TABLE_Y + 0.5, LV, ""))
        brace = mn.Brace(mn.VGroup(self.wait_seg, self.since_seg), mn.UP, color=PK, buff=0.2)
        self.sum_brace = mn.VGroup(brace, m(r"10 + 10 = 20", 32, PK).next_to(brace, mn.UP, buff=0.05))

    def build_pictures(self) -> None:
        self.strip, self.empty = slices({3, 12, 17}, -1.2), slices(set(), 0.1)
        label = m(r"t \text{ minutes} = t/h \text{ slices}", 28, GH)
        self.brace = mn.VGroup(mn.Brace(self.empty, mn.DOWN, color=GH), label.move_to([0, -0.7, 0]))
        self.axes = mn.Axes([0, 40, 10], [0, 1, 0.5], 5.5, 2.4, tips=False, axis_config={"color": GH})
        self.axes.move_to([-3.2, -1.7, 0])
        self.curve = self.axes.plot(lambda s: exp(-s / 10), x_range=[0, 40], color=PK)
        self.area = self.axes.get_area(self.curve, x_range=(0, 40), color=PK, opacity=0.3)
        cut = mn.DashedLine(self.axes.c2p(10, 0), self.axes.c2p(10, 1), color=LV)
        self.cut = mn.VGroup(cut, t("s", 24, LV).next_to(cut, mn.UP, buff=0.05))
        wait, since = simulate()
        vals = [
            (wait, "wait", PK),
            (since, "since", LV),
            (wait + since, "gap landed in", MT),
            (5.0, "timetable", GH),
        ]
        px = [-4.5 + 3.0 * k for k in range(4)]
        bars = [
            mn.Rectangle(width=1.2, height=v * 0.1, color=c, fill_opacity=0.6).move_to([p, -3 + v * 0.05, 0])
            for p, (v, _, c) in zip(px, vals, strict=True)
        ]
        words = [
            t(f"{n}: {'' if n == 'timetable' else '≈ '}{v:.0f}", 24, c).move_to([p, -3.3, 0])
            for p, (v, n, c) in zip(px, vals, strict=True)
        ]
        self.sim = mn.VGroup(*bars, *words)
        a, b = race_run()
        names = [(a, 1.6, LV, "line A, mean 10"), (b, 0.6, MT, "line B, mean 15")]
        self.rows = mn.VGroup(
            *(mn.VGroup(row(ts, y, c), t(n, 20, c).move_to([X0 + 1, y + 0.4, 0])) for ts, y, c, n in names)
        )
        self.merged = mn.VGroup(row([], -0.4), *(tick(s, -0.4, LV if s in a else MT) for s in sorted(a + b)))
        self.first = tick(min(a + b), -0.4, PK, 0.45)
        self.mix = t("either line, rate 1/6", 20, IN).move_to([X0 + 1.5, -0.85, 0])
        self.max_rows = mn.VGroup(
            row([25], 1.2, IN),
            row([75], -0.2, IN),
            t("wait 1", 20, GH).move_to([X0 + 0.6, 0.85, 0]),
            t("wait 2", 20, GH).move_to([X0 + 0.6, -0.55, 0]),
        )
        self.max_first = segment(0, 25, 1.7, PK, "rate 2: mean 1/2")
        self.max_fresh = segment(25, 75, 0.5, LV, "fresh: mean 1")
