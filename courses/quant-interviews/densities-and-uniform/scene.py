"""Step 16, Densities and the uniform: the video for the page in this folder (see `script.md`)."""

import math
import random
from fractions import Fraction
from functools import partial
from pathlib import Path

from manim import (
    DOWN,
    LEFT,
    ORIGIN,
    PI,
    RIGHT,
    UL,
    UP,
    AnimationGroup,
    Axes,
    Circle,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    Polygon,
    Sector,
    Square,
    Succession,
    Text,
    VGroup,
    Write,
)
from video_style import GHOST as G
from video_style import INK as I
from video_style import MINT as M
from video_style import PEACH as P
from video_style import LessonScene
from voice_track import script_lines

B, HALF, WAIT, LAM = Fraction(3, 4), Fraction(1, 2), Fraction(1, 4), 2
DRAWS, SEED, DOTS, DIGIT_COST = 40, 1, 300, 10**2
GOLDEN, X0, SIDE = PI * (3 - math.sqrt(5)), 0.6, 4.4
STAGE, PANEL = LEFT * 3.4 + DOWN * 0.2, RIGHT * 3.5


def triangle(base: Fraction, height: Fraction) -> Fraction:
    return Fraction(base) * height / 2


def disk_radii(rule: str) -> list[float]:
    us = [(i + 0.5) / DRAWS for i in range(DRAWS)]
    return us if rule == "wrong" else [math.sqrt(u) for u in us]


def inside_half(rule: str) -> int:
    return sum(r < 0.5 for r in disk_radii(rule))


def exp_tail(lam: float = LAM, t: float = 1) -> float:
    return math.exp(-lam * t)


def p_miss(wait: Fraction = WAIT) -> Fraction:
    return 2 * triangle(1 - wait, 1 - wait)


def square_points(n: int, seed: int = SEED) -> list[tuple[float, float]]:
    rng = random.Random(seed)  # noqa: S311 - seeded on purpose: the picture must repeat
    return [(rng.random(), rng.random()) for _ in range(n)]


def frac(f: Fraction) -> str:
    return str(f.numerator) if f.denominator == 1 else rf"\frac{{{f.numerator}}}{{{f.denominator}}}"


def texts() -> dict[str, str]:
    """Every formula that carries a computed number, as maths source."""
    third, miss, meet = frac(1 - WAIT), frac(p_miss()), frac(1 - p_miss())
    return {
        "area": rf"\text{{area}} = \frac{{1 \cdot 2}}{{2}} = {triangle(1, 2)}",
        "below": rf"\frac{{{frac(HALF)} \cdot 1}}{{2}} = {frac(triangle(HALF, 1))}",
        "cdf": r"F(x) = \frac{x \cdot 2x}{2} = x^2",
        "wrong": rf"\text{{radius }} \frac12:\ {inside_half('wrong')} \text{{ of }} {DRAWS}",
        "right": rf"\text{{radius }} \frac12:\ {inside_half('right')} \text{{ of }} {DRAWS}",
        "tail": rf"\lambda = {LAM}:\ P(U < e^{{-{LAM}}}) \approx {exp_tail():.4f}",
        "triangle": rf"\text{{each: }} \frac12 \left({third}\right)^2",
        "miss": rf"P(\text{{miss}}) = 2 \cdot \frac12 \left({third}\right)^2 = {miss}",
        "meet": rf"P(\text{{meet}}) = 1 - {miss} = {meet}",
        "digit": rf"10\times \text{{smaller error}} \Rightarrow {DIGIT_COST}\times \text{{points}}",
    }


def place(mob: object, y: float, x: object) -> object:
    return mob.scale_to_fit_width(min(mob.width, 12.5 if x is ORIGIN else 6.6)).move_to(x + UP * y)


def tx(src: str, colour: object, y: float, size: int = 40, x: object = ORIGIN) -> MathTex:
    return place(MathTex(src, color=colour, font_size=size), y, x)


def tt(src: str, colour: object, y: float, size: int = 32, x: object = ORIGIN) -> Text:
    return place(Text(src, font_size=size, color=colour), y, x)


pm = partial(tx, x=PANEL)  # maths in the right-hand panel; `go("p")` clears what sits there
pt = partial(tt, x=PANEL)


def stage_axes() -> tuple[Axes, VGroup]:
    ax = Axes(x_range=[0, 1, 0.25], y_range=[0, 2, 1], x_length=5.4, y_length=3.4, tips=False)
    ax.set_color(G).move_to(STAGE)
    xs = ((0, "0"), (0.25, r"\frac14"), (0.5, r"\frac12"), (0.75, r"\frac34"), (1, "1"))
    marks = VGroup(*(MathTex(s, font_size=26, color=G).move_to(ax.c2p(v, 0) + DOWN * 0.45) for v, s in xs))
    marks.add(*(MathTex(str(v), font_size=26, color=G).move_to(ax.c2p(0, v) + LEFT * 0.3) for v in (1, 2)))
    return ax, VGroup(ax, marks)


def square_at(x: float, y: float) -> object:
    return STAGE + RIGHT * (x - 0.5) * SIDE + UP * (y - 0.5) * SIDE


def dots(points: list[tuple[float, float]], colour: object) -> VGroup:
    return VGroup(*(Dot(square_at(x, y), radius=0.03, color=colour) for x, y in points))


def disk_points(rule: str, colour: object) -> VGroup:
    rings = [(2.1 * r, i * GOLDEN) for i, r in enumerate(disk_radii(rule))]
    spots = [STAGE + r * (math.cos(t) * RIGHT + math.sin(t) * UP) for r, t in rings]
    return VGroup(*(Dot(s, radius=0.06, color=colour) for s in spots))


def area(ax: Axes, line: object, a: float, b: float, colour: object) -> object:
    return ax.get_area(line, x_range=(a, b), color=colour, opacity=0.5)


class Densities(LessonScene):
    def construct(self) -> None:
        self.script = script_lines(Path(__file__).parent)
        self.count, self.work, self.t = 0, [], texts()
        self.add(tt("Densities and the uniform", G, 0, 30).to_corner(UL))
        first = (self.question, self.intuition, self.derivation, self.general, self.disk)
        for step in (*first, self.exponential, self.meeting, self.pi, self.back, self.recap):
            step()
        self.wait(1)

    def go(self, how: str, *mobs: object) -> None:
        """Say the next line over `mobs`; how: a all, p panel, d dots, c stage, ! write, digit secs."""
        anims = [Write(m) if "!" in how else FadeIn(m) for m in mobs]
        tags = {m: getattr(m, "tag", "") or ("p" if m.get_center()[0] > 1 else "") for m in self.work}
        gone = [m for m in self.work if "a" in how or (tags[m] and tags[m] in how)]
        if gone:
            anims = [Succession(FadeOut(VGroup(*gone), run_time=0.3), AnimationGroup(*anims))]
            self.work = [m for m in self.work if m not in gone]
        self.work.extend(mobs)
        words, self.count = len(self.script[self.count].split()), self.count + 1  # dense lines run long
        seconds = float(next((c for c in how if c.isdigit()), 1))
        self.say(*anims, run_time=seconds, hold=0.4 * (words > 22) + 0.5 * (words > 25))

    def question(self) -> None:
        self.go("2", tt("U: uniform on (0, 1)", I, 1.6), tt("one call: a number between 0 and 1", G, 0.7))
        self.go("!2", tx(r"X: \text{ density } 2x \text{ on } (0, 1)", P, -0.8, 46))
        self.go("", tt("HRT probability phone screen: simulate it in Python (optional step)", G, -2.0, 28))
        names = ("density", "CDF", "one trick: uniform into anything", "then: a disk, a wait, areas")
        look = zip(names, (I, I, P, M), (1.8, 0.8, -0.2, -1.4), strict=True)
        self.go("a3", *(tt(s, c, y, 40) for s, c, y in look))

    def intuition(self) -> None:
        ax, stage = stage_axes()
        self.go("a2", stage, pm(r"P(\text{interval}) = \text{length}", P, 1.8))
        flat = ax.plot(lambda _: 1, x_range=[0, 1], color=M)
        under = area(ax, flat, 0.25, 0.75, M)
        flat.tag = under.tag = "c"
        self.go("p", flat, under, pt("density: area over an interval\n= chance of landing in it", P, 1.0))
        self.go(
            "",
            pm(r"\text{height} = \frac{1}{b - a}", P, -0.8, 46),
            pm(r"P = \frac{\text{length}}{b - a}", I, -2.0),
        )
        self.go("p", pt("one point: chance 0, so a height\nis not a chance, and can exceed 1", I, 1.0))
        line = ax.plot(lambda x: 2 * x, x_range=[0, 1], color=P)
        whole = area(ax, line, 0, 1, P)
        self.go("pc!", line, whole, pm(r"f(x) = 2x", P, 1.8, 50), pm(self.t["area"], I, 0.6, 38))
        self.go("", area(ax, line, 0, 0.5, M), pm(self.t["below"], M, -0.6))
        self.go("", pt("a quarter of the draws land below a half", M, -1.7))
        self.go("p", pm(r"U < \frac14 \;\Rightarrow\; \sqrt{U} < \sqrt{\frac14} = \frac12", M, 0.8))

    def derivation(self) -> None:
        ax, stage = stage_axes()
        line = ax.plot(lambda x: 2 * x, x_range=[0, 1], color=P)
        mark = MathTex("x", color=I, font_size=28).move_to(ax.c2p(X0, 0) + DOWN * 0.8)
        cdf = pm(r"F(x) = P(X \le x)", P, 1.8, 46)
        self.go("a2", stage, line, area(ax, line, 0, X0, P), mark, cdf)
        label = MathTex(r"F(x) = x^2", color=M, font_size=34).move_to(ax.c2p(0.8, 0.3))
        self.go("!2", ax.plot(lambda x: x * x, x_range=[0, 1], color=M), label, pm(self.t["cdf"], M, 0.4))
        self.go("p", pm(r"X = \sqrt{U}", P, 1.9, 50), pm(r"X \le x \iff U \le x^2", I, 0.7, 42))
        self.go("!2", pm(r"P(\sqrt{U} \le x) = P(U \le x^2) = x^2", M, -0.6, 38))
        self.go("", pm(r"\text{density} = F'(x) = 2x", P, -1.8, 44))

    def general(self) -> None:
        said = tx(r"F \text{ continuous, increasing:}", G, 1.8, 36)
        self.go("a!2", said, tx(r"F^{-1}(U) \text{ has CDF } F", P, 0.7, 52))
        chain = tx(r"P\big(F^{-1}(U) \le x\big) = P\big(U \le F(x)\big)", I, -0.6, 42)
        self.go("2", chain, tt("apply F: increasing keeps the inequality", G, -1.4, 28))
        self.go("", tx(r"= F(x)", P, -2.3, 46))
        sample = tx(r"\text{sample } U \text{, return } F^{-1}(U)", P, 0.2, 44)
        self.go("a2", tt("universality of the uniform", M, 1.4, 38), sample)
        both = tx(r"P(\max(U_1, U_2) \le x) = x^2", I, 1.2, 44)
        same = tx(r"\max(U_1, U_2) \text{ and } \sqrt{U}: \text{ same law}", P, -0.2, 40)
        self.go("a!2", both, same)
        self.go(
            "a2",
            tt(
                "step 2: average of max(roll, number)\nuniform roll: an integral; next step: none", G, 1.0, 34
            ),
        )

    def disk(self) -> None:
        inner = Circle(radius=1.05, color=M).move_to(STAGE)
        rim = Circle(radius=2.1, color=G).move_to(STAGE)
        self.go("a2", rim, pm(r"R = U", P, 1.6, 54), pm(r"\text{angle} = 2\pi U'", I, 0.3, 46))
        wrong = disk_points("wrong", P)
        wrong.tag = "d"
        self.go("2", wrong, inner, pt("forty draws, U evenly spaced", G, -1.0, 28))
        fill = Circle(radius=1.05, stroke_width=0).set_fill(M, 0.3).move_to(STAGE)
        self.go("p", fill, pm(self.t["wrong"], P, 1.4), pm(r"\text{area share: } \frac14", M, 0.3))
        self.go(
            "p!2", pm(r"P(R \le r) = \frac{\pi r^2}{\pi} = r^2", P, 0.6, 44), pm(r"R = \sqrt{U}", M, -0.8, 52)
        )
        self.go("pd2", disk_points("right", M), pm(self.t["right"], M, 1.5))

    def exponential(self) -> None:
        self.go(
            "a!2",
            tx(r"F(x) = 1 - e^{-\lambda x}", P, 1.8, 52),
            tt("a waiting time; lambda is its rate", G, 0.8),
        )
        invert = tx(r"x = -\frac{\ln(1 - u)}{\lambda}", I, -0.4, 46)
        self.go("2", invert, tx(r"1 - U \text{ is uniform: } X = -\frac{\ln U}{\lambda}", M, -1.7, 46))
        self.go("2", tx(r"X > 1 \iff U < e^{-\lambda}:\ " + self.t["tail"], P, -2.9, 40))

    def meeting(self) -> None:
        w, b, corner = float(WAIT), float(B), square_at(0, 0)
        self.go(
            "a2",
            pt("two arrivals, each uniform in one hour", I, 1.8, 32),
            pt("they wait 15 minutes = ¼ hour", M, 0.8, 32),
            pm(r"P(\text{meet}) = \,?", P, -0.5, 50),
        )
        across = tt("first arrival", G, 0, 24).move_to(square_at(0.5, 0) + DOWN * 0.4)
        up = tt("second arrival", G, 0, 24).rotate(PI / 2).move_to(square_at(0, 0.5) + LEFT * 0.4)
        self.go("2", Square(SIDE, color=G).move_to(STAGE), across, up, pt("a chance is an area", P, -2.6))
        gap = [
            Line(corner + d * WAIT * SIDE, square_at(*e), color=M, stroke_width=5)
            for d, e in ((UP, (1 - w, 1)), (RIGHT, (1, 1 - w)))
        ]
        self.go(
            "p",
            *gap,
            pm(rf"\text{{meet: gap}} < {frac(WAIT)}", M, 1.8),
            pm(rf"\text{{miss: gap}} > {frac(WAIT)}", P, 0.7),
        )
        tri = [
            Polygon(square_at(0, w), square_at(0, 1), square_at(b, 1)),
            Polygon(square_at(w, 0), square_at(1, 0), square_at(1, b)),
        ]
        self.go("", *(c.set_stroke(P, 2).set_fill(P, 0.45) for c in tri), pm(self.t["triangle"], I, -0.5))
        self.go("2", pm(self.t["miss"], P, -1.6), pm(self.t["meet"], M, -2.7))

    def pi(self) -> None:
        pts = square_points(DOTS)
        inside = [p for p in pts if p[0] ** 2 + p[1] ** 2 < 1]
        quarter = Sector(radius=SIDE, angle=PI / 2, arc_center=square_at(0, 0), color=M, fill_opacity=0.2)
        first = (Square(SIDE, color=G).move_to(STAGE), dots(pts, G), quarter, dots(inside, M))
        self.go("a2", *first, pm(r"\text{hit: } x^2 + y^2 < 1", P, 1.5, 46))
        self.go(
            "!2",
            pm(r"\text{hit rate} = \frac{\pi/4}{1}", I, 0.3, 44),
            pm(r"\pi \approx 4 \times \text{hit rate}", P, -0.9, 46),
        )
        self.go("p2", pm(r"\text{error} \sim \frac{1}{\sqrt{n}}", I, 0.6), pm(self.t["digit"], P, -0.6, 30))

    def back(self) -> None:
        self.go("a!2", tx(r"F(x) = x^2 \;\Rightarrow\; X = F^{-1}(U) = \sqrt{U}", P, 1.5, 52))
        self.go("2", tx(r"P(\sqrt{U} \le x) = P(U \le x^2) = x^2", I, 0.2, 46))

    def recap(self) -> None:
        self.go(
            "a",
            tx(r"\int f = 1,\quad F = \text{running area},\quad \text{uniform: length ratio}", I, 2.4, 36),
        )
        self.go("", tx(r"F^{-1}(U) \text{ has CDF } F:\ \ F = x^2 \Rightarrow X = \sqrt{U}", P, 1.5, 38))
        self.go("", tx(r"\text{disk: } R = \sqrt{U}, \text{ not } U", I, 0.6, 38))
        meet = tx(rf"P(\text{{meet}}) = {frac(1 - p_miss())}", M, -0.4, 40, RIGHT * 3)
        self.go("2", tx(r"X = -\frac{\ln U}{\lambda}", M, -0.4, 40, LEFT * 3), meet)
        self.go(
            "",
            tx(r"\pi \approx 4 \times \text{hit rate}", P, -1.3, 38),
            tt("each digit: 100 times the points", G, -2.0, 28),
        )
        self.go("", tt("page: no demo. chapter drill, section 1", M, -2.8, 28))
