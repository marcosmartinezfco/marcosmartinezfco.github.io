"""Step 29, Gamma and Beta: the video for the page in this folder (see `script.md`)."""

import random
from fractions import Fraction
from math import comb, exp, factorial, gamma, sqrt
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
AX = {"color": GH, "include_numbers": True, "font_size": 24}
FLIPS, RATE, SEED, PAIRS = "HHTHHTHHTH", Fraction(1, 10), 8, 2000


def beta_pdf(a: int, b: int, x: float) -> float:
    return gamma(a + b) / (gamma(a) * gamma(b)) * x ** (a - 1) * (1 - x) ** (b - 1)


def beta_mean(a: int, b: int) -> Fraction:
    return Fraction(a, a + b)


def below_count(n: int, k: int) -> int:
    """Outcomes of n fair flips with at most k heads."""
    return sum(comb(n, j) for j in range(k + 1))


def poisson_below(n: int, mean: float) -> float:
    return exp(-mean) * sum(mean**k / factorial(k) for k in range(n))


def two_in_a_row() -> Fraction:
    return beta_mean(4, 3) * beta_mean(5, 3)  # the next head, then the head after it


def uniform_points() -> list[float]:
    """Eleven seeded uniform points with exactly seven below a half, so the eighth is above."""
    for seed in range(1000):
        gen = random.Random(seed)  # noqa: S311 - seeded on purpose
        pts = sorted(gen.random() for _ in range(11))
        if sum(p < 0.5 for p in pts) == 7:
            return pts
    raise ValueError("no seed")


def bus_times() -> list[float]:
    """Seeded buses at rate 1/10: two in the first 30 minutes, the third just after, five before 60."""
    for seed in range(1000):
        gen, now, out = random.Random(seed), 0.0, []  # noqa: S311 - seeded on purpose
        for _ in range(5):
            now += gen.expovariate(float(RATE))
            out.append(now)
        if 26 < out[1] < 30 < out[2] < 40 and out[4] < 60:
            return out
    raise ValueError("no seed")


def simulate() -> tuple[list[tuple[float, float]], float, float]:
    """Seeded (total, share) of X ~ Gamma(2), Y ~ Gamma(3) at rate 1/10, the mean share, the correlation."""
    gen = random.Random(SEED)  # noqa: S311 - seeded on purpose
    pairs = [(gen.gammavariate(2, 10), gen.gammavariate(3, 10)) for _ in range(PAIRS)]
    pts = [(x + y, x / (x + y)) for x, y in pairs]
    mt, ms = (sum(p[i] for p in pts) / PAIRS for i in (0, 1))
    sd = [sqrt(sum((p[i] - c) ** 2 for p in pts) / PAIRS) for i, c in ((0, mt), (1, ms))]
    return pts, ms, sum((a - mt) * (b - ms) for a, b in pts) / PAIRS / (sd[0] * sd[1])


PTS, MEAN_SHARE, CORR = simulate()
BUSES = bus_times()
N30 = sum(b < 30 for b in BUSES)
TAIL = Fraction(below_count(11, 7), 2048)
AT_MOST_7, EIGHT_UP = below_count(11, 7), 2048 - below_count(11, 7)
SEC = 50 * beta_mean(2, 3)


def fr(x: Fraction) -> str:
    return f"\\frac{{{x.numerator}}}{{{x.denominator}}}"


# fmt: off
FOURTH, TL, IAR = fr(beta_mean(4, 3)), fr(TAIL), fr(two_in_a_row())
ROWS = {
    2: ("\\text{10 flips: 7 heads, 3 tails}",),
    3: ("P(\\text{next} = H) = ?", "P(p > \\frac12) = ?"),
    4: ("\\text{Laplace's rule}", "\\text{given } p:\\ P(H) = p"),
    5: ("\\text{tempting: } \\frac{7}{10} = 0.7",),
    6: ("\\text{a belief about } p", "\\text{a rule to update it}", "!\\text{Beta}"),
    8: ("\\text{heads: likelihood } p",),
    9: ("\\text{prior} \\times p", "\\text{rescale: area 1}"),
    10: ("H: \\times p", "T: \\times (1 - p)"),
    11: ("!p^{7}(1-p)^{3}",),
    13: ("x^{a-1}(1-x)^{b-1}", "!\\text{Beta}(a, b)"),
    14: ("\\text{Beta}(1,1) = \\text{flat}", "a-1 = 7,\\ b-1 = 3", "!\\text{Beta}(8, 4)"),
    15: ("\\text{Beta}(a,b)\\ +\\ h\\,H,\\ t\\,T", "!\\text{Beta}(a+h,\\ b+t)", "~\\text{pseudo-flips}"),
    16: ("P(H \\mid p) = p", "!\\text{next } H = \\text{mean}"),
    17: ("\\text{average over } p\\ (\\text{step 8})", "!\\text{mean} = \\frac{a}{a+b}"),
    18: ("\\text{stated; two checks}", "\\text{Beta}(1,1):\\ \\frac12 = \\frac{1}{1+1}"),
    19: ("\\text{Beta}(2,1) \\text{ is } 2x", "\\int_0^1 2x^2dx = \\frac23"),
    20: (f"\\text{{mean}} = \\frac{{8}}{{12}} = {fr(beta_mean(8, 4))}",),
    21: (f"\\text{{flat prior: }}{8 / 12:.3f}", "\\text{no prior: } 0.7"),
    22: ("!P(p > \\frac12) = ?",),
    23: ("\\text{Beta}(a,b) =", "a\\text{-th smallest of}", "a+b-1\\text{ uniforms}"),
    24: ("\\text{Beta}(8,4)", "\\text{8th of 11 points}"),
    25: ("\\text{8th} > \\frac12", "\\Leftrightarrow \\text{at most 7 below}"),
    26: ("\\text{Bin}(11, \\frac12) \\le 7", "\\text{11 fair flips}"),
    27: ("2^{11} = 2048", f"\\ge 8:\\ 165+55+11+1 = {EIGHT_UP}", f"2048 - {EIGHT_UP} = {AT_MOST_7}"),
    28: (f"!\\frac{{{AT_MOST_7}}}{{2048}} = {TL}", f"\\approx {float(TAIL):.4f}", "~\\text{divide by 8}"),
    30: ("\\text{Poisson process, rate } \\lambda", "T_n = \\text{time of bus } n"),
    31: ("T_n = G_1 + \\dots + G_n", "!T_n \\sim \\text{Gamma}(n, \\lambda)"),
    32: ("E[T_n] = \\frac{n}{\\lambda}", "~\\text{geometric: } r/p \\text{ (step 15)}"),
    33: ("T_3 > t \\iff \\text{count in } (0,t] < 3", f"t = 30:\\ \\text{{count}} = {N30} < 3"),
    34: ("\\text{count in } (0,t] \\sim \\text{Poisson}(\\lambda t)",),
    35: ("!P(T_n > t) = P(\\text{Poisson}(\\lambda t) < n)",),
    36: ("X \\sim \\text{Gamma}(a),\\ Y \\sim \\text{Gamma}(b)", "\\text{same rate, independent}"),
    37: ("!\\frac{X}{X+Y} \\sim \\text{Beta}(a, b)", "\\text{independent of } X+Y"),
    38: ("\\text{stated, not proved here}", "\\text{checked by simulation}"),
    39: ("\\text{Beta}(2,2) + 3H,\\ 1T",),
    40: ("\\text{Beta}(5,3):\\ \\frac58", "~\\text{flat: Beta}(4,2):\\ \\frac23"),
    41: ("\\text{stronger prior: pulls harder}",),
    42: ("\\text{flat prior, 3H in 5 flips}", "!P(\\text{next two } H) = ?"),
    43: ("\\text{Beta}(4,3)", f"P(H) = {FOURTH}"),
    44: ("\\text{after a head: Beta}(5,3)",),
    45: (f"{FOURTH} \\times \\frac58 = {IAR}", f"\\approx {float(two_in_a_row()):.4f}"),
    46: (f"\\ne \\left({FOURTH}\\right)^2 \\approx {(4 / 7) ** 2:.3f}", "\\text{only independent given } p"),
    47: ("\\text{rate } \\frac{1}{10}:\\ E[T_3] = 30",),
    48: ("T_3 > 30 \\iff \\text{at most 2 buses}", "\\text{count} \\sim \\text{Poisson}(3)"),
    49: (f"e^{{-3}}\\left(1 + 3 + \\frac92\\right) \\approx {poisson_below(3, 3):.4f}",),
    50: ("X \\sim \\text{Gamma}(2),\\ Y \\sim \\text{Gamma}(3)", "\\text{rate } \\frac{1}{10},\\ 2000"),
    51: ("\\text{each dot: total, share}",),
    52: (f"\\text{{mean share}} \\approx {MEAN_SHARE:.2f}", f"\\text{{correlation}} \\approx {CORR:.2f}"),
    53: ("\\text{correlation } 0 \\ne \\text{independence}", "~\\text{proof: change of variables}"),
    54: ("\\text{5th arrival at 50 min}", "\\text{2nd arrival: on average?}"),
    55: ("\\text{2nd: Gamma}(2)", "\\text{next 3: Gamma}(3)", "!\\text{share: Beta}(2,3)"),
    56: (f"50 \\times \\frac25 = {int(SEC)}",),
    58: ("\\text{Beta}(1,1) + 7H,\\ 3T", "!\\text{Beta}(8, 4)"),
    59: ("\\text{mean } \\frac{8}{12} = \\frac23", "\\text{not } \\frac{7}{10}"),
    60: (f"!P(p > \\frac12) = {TL}", f"\\approx {float(TAIL):.4f} \\approx 89\\%"),
    61: ("\\text{prior} + \\text{data}",),
    62: ("\\text{Beta}(a,b):\\ \\text{mean } \\frac{a}{a+b}",),
    63: ("\\text{Beta}(a,b) \\to \\text{Beta}(a+h,\\ b+t)",),
    64: ("P(\\text{Beta}(a,b) > x) = P(\\text{Bin}(a+b-1, x) \\le a-1)",),
    65: ("P(T_n > t) = P(\\text{Poisson}(\\lambda t) < n)", "E[T_n] = n/\\lambda"),
    66: ("\\frac{X}{X+Y} \\sim \\text{Beta}(a,b),\\ \\text{independent of } X+Y",),
    67: ("\\text{drill: transformations, section 3}",),
}
# fmt: on


def t(text: str, size: int = 30, colour: object = IN) -> mn.Text:
    return mn.Text(text, font_size=size, color=colour)


def minutes(mins: float) -> float:
    return -6 + 12 * mins / 60


def timeline(times: list[float], names: list[str], lit: int = 2) -> mn.VGroup:
    ticks = [
        mn.Line([minutes(b), -0.75, 0], [minutes(b), -0.25, 0], color=PK if i == lit else IN)
        for i, b in enumerate(times)
    ]
    labels = [t(name, 24).next_to(k, mn.UP, buff=0.1) for name, k in zip(names, ticks, strict=True)]
    return mn.VGroup(mn.Line([-6, -0.5, 0], [6, -0.5, 0], color=GH), *ticks, *labels)


def marker(mins: float, label: str, colour: object = IN, side: mn.Mobject = mn.UP) -> mn.VGroup:
    top = 0.2 if side is mn.UP else -0.5
    line = mn.DashedLine([minutes(mins), -1.0, 0], [minutes(mins), top, 0], color=colour)
    return mn.VGroup(line, t(label, 24, colour).next_to(line, side, buff=0.1))


def flash(mob: mn.Mobject) -> mn.ShowPassingFlash:
    return mn.ShowPassingFlash(mn.SurroundingRectangle(mob, color=PK), time_width=1.0)


SLOW = {3: 0.28}  # extra seconds where the 4K voice ran past its slot


class GammaAndBeta(LessonScene):
    n = 0
    panel: mn.Mobject | None = None
    title: mn.Mobject
    pos = (4.2, 0.3)
    axes: mn.Axes
    curve: mn.Mobject

    def say(self, *animations: mn.Animation, run_time: float = 1.0, hold: float = 0.0) -> None:
        words = len(LINES[self.n].split())
        hold += SLOW.get(self.n, 0.0) + (0.9 if words >= 31 else 0.4 if words >= 27 else 0)
        self.n += 1
        super().say(*animations, run_time=run_time, hold=hold)

    def go(self, *animations: mn.Animation, run_time: float = 1.0) -> None:
        """Say the next line with `animations`, and the side panel the ROWS table holds for it."""
        rows = ROWS.get(self.n + 1)
        self.say(*animations, *(self.panel_for(rows) if rows else []), run_time=run_time)

    def panel_for(self, rows: tuple[str, ...]) -> list[mn.Animation]:
        mobs = []
        for r in rows:
            row = mn.MathTex(
                r.lstrip("!~"), font_size=34, color=PK if r[0] == "!" else GH if r[0] == "~" else IN
            )
            mobs.append(row.scale_to_fit_width(min(row.width, 4.8 if self.pos[0] > 1 else 11)))
        new = mn.VGroup(*mobs).arrange(mn.DOWN, aligned_edge=mn.LEFT, buff=0.35).move_to([*self.pos, 0])
        old, self.panel = self.panel, new
        return [mn.FadeIn(new)] + ([mn.FadeOut(old)] if old else [])

    def wipe(self, *new: mn.Mobject, pos: tuple[float, float] = (4.2, 0.3)) -> mn.Succession:
        gone, self.panel, self.pos = [m for m in self.mobjects if m is not self.title], None, pos
        out = mn.FadeOut(*gone, run_time=0.5)
        return mn.Succession(out, mn.FadeIn(*new, run_time=1.0)) if new else out

    def pdf(self, a: int, b: int, colour: object = PK) -> mn.Mobject:
        plot = self.axes.plot(lambda x: beta_pdf(a, b, x), x_range=[0, 1, 0.01], use_smoothing=False)
        return plot.set_color(colour)

    def make_axes(self, a: int = 1, b: int = 1) -> mn.VGroup:
        self.axes = mn.Axes([0, 1, 0.5], [0, 3.5, 1], 7, 3.8, tips=False, x_axis_config=AX).move_to(
            [-2.6, -0.5, 0]
        )
        self.curve = self.pdf(a, b)
        return mn.VGroup(self.axes, t("p", 26, GH).next_to(self.axes.c2p(1, 0), mn.RIGHT), self.curve)

    def vline(self, p: float, label: str, colour: object, below: bool = False) -> mn.VGroup:
        top = 3.3 * (not below)
        line = mn.DashedLine(self.axes.c2p(p, 0), self.axes.c2p(p, 3.3), color=colour)
        return mn.VGroup(
            line,
            t(label, 24, colour).next_to(
                self.axes.c2p(p, top), mn.UP if not below else mn.DOWN, buff=0.1 + 0.5 * below
            ),
        )

    def construct(self) -> None:
        self.title = t("Gamma and Beta", 30, GH).to_corner(mn.UL)
        self.add(self.title)
        self.question()
        self.update_rule()
        self.beta_facts()
        self.gamma_detour()
        self.practice()
        self.recap()

    def question(self) -> None:
        self.go(mn.FadeIn(self.make_axes()), run_time=1.5)
        for _ in range(5):
            self.go()

    def update_rule(self) -> None:
        self.go(flash(self.curve))
        lik = self.axes.plot(lambda x: x, x_range=[0, 1], color=GH)
        self.go(mn.Create(lik))
        self.go(mn.FadeOut(lik), mn.Transform(self.curve, self.pdf(2, 1)))
        row = mn.VGroup(*(mn.VGroup(mn.Circle(0.22, color=PK if f == "H" else GH), t(f, 24)) for f in FLIPS))
        steps = [mn.Transform(self.curve, self.pdf(1, 1), run_time=0.4)]
        for i, c in enumerate(row):
            c[1].move_to(c[0])
            c.move_to([-2.6 + (i - 4.5) * 0.6, 2.7, 0])
            h = FLIPS[: i + 1].count("H")
            steps.append(
                mn.AnimationGroup(
                    mn.FadeIn(c), mn.Transform(self.curve, self.pdf(1 + h, 2 + i - h)), run_time=0.5
                )
            )
        self.go(mn.Succession(*steps), run_time=5.4)
        self.go(flash(row))
        self.mean = self.vline(2 / 3, "average", MT, True)
        self.go(mn.FadeIn(self.vline(0.7, "peak 0.7", PK)), mn.FadeIn(self.mean))

    def beta_facts(self) -> None:
        for _ in range(6):
            self.go()
        two_x = self.axes.plot(lambda x: 2 * x, x_range=[0, 1], color=LV)
        self.go(mn.Create(two_x))
        self.go(mn.FadeOut(two_x))
        self.go()
        area = self.axes.get_area(self.curve, x_range=(0.5, 1), color=PK, opacity=0.35)
        self.go(mn.FadeIn(area))
        self.go()
        x0 = self.axes.c2p(0, 0)[0]
        base = mn.Line(self.axes.c2p(0, 0), self.axes.c2p(1, 0), color=GH).set_y(-3.4)
        dots = mn.VGroup(
            *(
                mn.Dot([x0 + 7 * p, -3.4, 0], 0.07, color=PK if i == 7 else MT)
                for i, p in enumerate(uniform_points())
            )
        )
        self.go(mn.FadeIn(base), mn.FadeIn(dots))
        self.go(mn.Create(mn.DashedLine([x0 + 3.5, -3.1, 0], [x0 + 3.5, -3.7, 0], color=IN)))
        for _ in range(3):
            self.go()

    def gamma_detour(self) -> None:
        title = t("coin \u2192 clock", 40, PK)
        self.go(self.wipe(title, pos=(0, 2.2)))
        self.go(mn.FadeOut(title), mn.FadeIn(timeline(BUSES[:3], ["1", "2", "3"])))
        gaps = [
            t(f"G{i + 1}", 24, LV).move_to([minutes((a + b) / 2), -1.2, 0])
            for i, (a, b) in enumerate(zip([0, *BUSES], BUSES[:3], strict=False))
        ]
        self.go(*(mn.FadeIn(g) for g in gaps))
        self.go()
        self.go(mn.Create(marker(30, "t = 30 min")))
        for _ in range(5):
            self.go()

    def practice(self) -> None:
        self.go(self.wipe(self.make_axes(2, 2)))
        ghost = self.pdf(4, 2, GH)
        self.go(mn.Transform(self.curve, self.pdf(5, 3)), mn.Create(ghost))
        self.go()
        self.go(mn.Transform(self.curve, self.pdf(1, 1)), mn.FadeOut(ghost))
        self.go(mn.Transform(self.curve, self.pdf(4, 3)))
        self.go(mn.Transform(self.curve, self.pdf(5, 3)))
        self.go()
        self.go()
        self.go(self.wipe(timeline(BUSES[:3], ["1", "2", "3"]), marker(30, "30 min"), pos=(0, 2.2)))
        self.go()
        self.go()
        axes = mn.Axes([0, 160, 40], [0, 1, 0.5], 7.5, 4, tips=False, axis_config=AX)
        axes.move_to([-2.9, -0.4, 0])
        labels = mn.VGroup(
            t("total X + Y (minutes)", 24, GH).next_to(axes, mn.DOWN),
            t("share X / (X + Y)", 24, GH).next_to(axes, mn.UP),
        )
        self.go(self.wipe(axes, labels))
        dots = mn.VGroup(*(mn.Dot(axes.c2p(a, b), 0.025, color=MT) for a, b in PTS))
        self.go(mn.FadeIn(dots), run_time=2.0)
        self.go(mn.FadeIn(mn.DashedLine(axes.c2p(0, MEAN_SHARE), axes.c2p(160, MEAN_SHARE), color=PK)))
        self.go()
        self.go(self.wipe(timeline([23, 50], ["2nd (one run)", "5th"], 1), pos=(0, 2.2)))
        brace = mn.VGroup(
            mn.Brace(mn.Line([minutes(0), -0.5, 0], [minutes(23), -0.5, 0]), mn.DOWN, color=LV),
            mn.Brace(mn.Line([minutes(23), -0.5, 0], [minutes(50), -0.5, 0]), mn.DOWN, color=MT),
        )
        self.go(mn.FadeIn(brace))
        self.go(mn.FadeIn(marker(float(SEC), "average 20", PK, mn.DOWN)))
        self.go()

    def recap(self) -> None:
        self.go(self.wipe(*self.make_axes(8, 4), pos=(4.2, 0.3)))
        self.go(mn.FadeIn(self.vline(2 / 3, "mean", MT, True)))
        self.go(mn.FadeIn(self.axes.get_area(self.curve, x_range=(0.5, 1), color=PK, opacity=0.35)))
        self.go()
        self.go(self.wipe(pos=(0, 0)))
        for _ in range(5):
            self.go()
