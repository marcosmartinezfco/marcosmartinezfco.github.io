"""Step 23, Joint distributions: the video for the page in this folder (see `script.md`)."""

import math
import random
from collections import Counter
from fractions import Fraction
from pathlib import Path

import manim as mn
from video_style import GHOST as G
from video_style import INK as I
from video_style import MINT as M
from video_style import PEACH as P
from video_style import LessonScene
from voice_track import script_lines

F = Fraction
REGION, SIDE, CELL, DOTS, SEED = F(1, 2), 4.4, 0.38, 140, 2
STAGE, PANEL, COLOURS = mn.LEFT * 3.4 + mn.DOWN * 0.2, mn.RIGHT * 3.5, {"I": I, "P": P, "M": M, "G": G}


def tri(a: Fraction, b: Fraction) -> Fraction:
    return F(a) * F(b) / 2


def density() -> Fraction:
    return 1 / REGION


def p_above(t: Fraction) -> Fraction:
    return tri(1 - t, 1 - t) / REGION  # P(X > t | X + Y < 1)


def marginal(x: Fraction) -> Fraction:
    return density() * (1 - x)


def mean_given() -> Fraction:
    return density() * (F(1, 2) - F(1, 3))  # the integral of 2x(1 - x)


def p_both_above(t: Fraction) -> Fraction:
    return F(0) if 2 * t >= 1 else tri(1 - 2 * t, 1 - 2 * t) / REGION


def dice() -> Counter[tuple[int, int]]:
    return Counter((a, a + b) for a in range(1, 7) for b in range(1, 7))  # by (first die, sum)


def p_x_given_s(x: int, s: int) -> Fraction:
    row = {k: v for k, v in dice().items() if k[1] == s}
    return F(row.get((x, s), 0), sum(row.values()))


def p_s_given_x(s: int, x: int) -> Fraction:
    col_ = {k: v for k, v in dice().items() if k[0] == x}
    return F(col_.get((x, s), 0), sum(col_.values()))


def p_s(s: int) -> Fraction:
    return F(sum(v for k, v in dice().items() if k[1] == s), 36)


def gap_tail(d: Fraction) -> Fraction:
    return 2 * tri(1 - d, 1 - d)  # two corner triangles of leg 1 - d


def mean_gap() -> Fraction:
    return sum(c * F(1, k + 1) for k, c in enumerate((1, -2, 1)))  # integral of 1 - 2d + d^2


def lotus_outer() -> Fraction:
    return F(1, 2) * F(1, 3)  # the integral of x^2 / 2 over (0, 1), after the inner integral of x - y


def mean_gap_lotus() -> Fraction:
    return 2 * lotus_outer()  # twice the part below the diagonal


def uniform_within(a: Fraction) -> Fraction:
    return 2 * a / 2  # a uniform x on (-1, 1) lands in (-a, a) with chance 2a over the length 2


def disk_closed() -> float:
    return math.sqrt(3) / (2 * math.pi) + 1 / 3


def lose_area() -> Fraction:
    return tri(1, F(1, 2))  # X > 2Y: legs 1 and 1/2


def strip_area() -> Fraction:
    return F(1, 2) * F(1, 2)  # between y = x / 2 and y = x: the integral of x / 2 over (0, 1)


def p_x_above_y_given_below_twice() -> Fraction:
    return strip_area() / (1 - lose_area())


def fr(f: Fraction) -> str:
    return str(f.numerator) if f.denominator == 1 else rf"\frac{{{f.numerator}}}{{{f.denominator}}}"


def texts() -> dict[str, str]:
    half, tq, q = F(1, 2), F(3, 4), F(1, 4)
    return {
        "small": rf"$\text{{area}} = \frac12 \cdot \frac12 \cdot \frac12 = {fr(tri(half, half))}",
        "quarter": rf"$\frac{{1/8}}{{1/2}} = {fr(p_above(half))}",
        "mean": rf"$\int_0^1 2x(1 - x)\,dx = {fr(mean_given())}",
        "corner": rf"$\frac{{1/32}}{{1/2}} = {fr(p_above(tq))}",
        "area32": rf"$\text{{area}} = \frac12 \cdot \frac14 \cdot \frac14 = {fr(tri(q, q))}",
        "prod": rf"$\left({fr(p_above(tq))}\right)^2 = {fr(p_above(tq) ** 2)}",
        "miss": rf"$2 \cdot \frac12 \left(\frac34\right)^2 = {fr(gap_tail(q))}",
        "gap": rf"$\int_0^1 (1 - d)^2\,\mathrm{{d}}d = {fr(mean_gap())}",
        "disk": rf"$\frac{{\sqrt3}}{{2\pi}} + \frac13 = {disk_closed():.4f} > \frac12",
        "third": rf"$\frac{{1/4}}{{3/4}} = {fr(p_x_above_y_given_below_twice())}",
        "lose": rf"$\text{{area}}(X > 2Y) = {fr(lose_area())}",
        "holds": rf"$P(X < 2Y) = {fr(1 - lose_area())}",
        "strip": rf"$\text{{strip area}} = {fr(strip_area())}",
        "sixth": rf"$\int_0^1 \frac{{x^2}}{{2}}\,dx = {fr(lotus_outer())}",
        "lotus": rf"$2 \cdot {fr(lotus_outer())} = {fr(mean_gap_lotus())}",
        "uni": f"uniform x on (-1, 1) would give {uniform_within(F(1, 2))}",
        "none": rf"$0 \ne {fr(p_above(tq) ** 2)}",
    }


def at(x: float, y: float) -> object:
    return STAGE + mn.RIGHT * (x - 0.5) * SIDE + mn.UP * (y - 0.5) * SIDE


def col(top: float, *rows: str, where: object = PANEL) -> mn.VGroup:
    # rows are "C:size|text": C a colour letter, text starting with $ is maths
    items = []
    for row in rows:
        head, _, body = row.partition("|")
        c, _, size = head.partition(":")
        make = mn.MathTex if body[0] == "$" else mn.Text
        items.append(make(body.removeprefix("$"), color=COLOURS[c], font_size=int(size)))
    group = mn.VGroup(*items).arrange(mn.DOWN, buff=0.35)
    return group.scale_to_fit_width(min(group.width, 12.5 if where is mn.ORIGIN else 6.6)).move_to(
        where + mn.UP * top
    )


def cc(top: float, *rows: str) -> mn.VGroup:
    return col(top, *rows, where=mn.ORIGIN)


def tagged(mob: object, tag: str) -> object:
    mob.tag = tag
    return mob


def lab(text: str, x: float, y: float, colour: object = G, size: int = 24) -> mn.Text:
    return tagged(mn.Text(text, font_size=size, color=colour).move_to(at(x, y)), "h")


def poly(corners: list[tuple[float, float]], colour: object, opacity: float, tag: str = "h") -> mn.Polygon:
    shape = mn.Polygon(*(at(*c) for c in corners), color=colour, stroke_width=3)
    return tagged(shape.set_fill(colour, opacity), tag)


def corner() -> mn.Polygon:
    return poly([(0.75, 0.75), (1, 0.75), (1, 1), (0.75, 1)], P, 0.5)


def unit_square() -> mn.VGroup:
    sq = mn.Square(SIDE, color=G).move_to(STAGE).set_fill(M, 0.1)
    names = (("0", -0.03, -0.07), ("1", 1.03, -0.07), ("1", -0.06, 1), ("X", 0.5, -0.2), ("Y", -0.08, 0.5))
    return mn.VGroup(sq, *(mn.Text(t, font_size=22, color=G).move_to(at(x, y)) for t, x, y in names))


def square_dots() -> mn.VGroup:
    rng = random.Random(SEED)  # noqa: S311 - seeded on purpose: the picture must repeat
    pts = [(rng.random(), rng.random()) for _ in range(DOTS)]
    return mn.VGroup(*(mn.Dot(at(x, y), radius=0.035, color=M if x + y < 1 else G) for x, y in pts))


def dice_at(x: float, s: float) -> object:
    return STAGE + mn.RIGHT * (x - 3.5) * CELL + mn.UP * (s - 7) * CELL


def dice_grid() -> mn.VGroup:
    cells = [
        mn.Square(CELL, color=G, stroke_width=1).set_fill(M, 0.45).move_to(dice_at(x, s)) for x, s in dice()
    ]
    ticks = [(str(x), dice_at(x, 1.2)) for x in range(1, 7)] + [
        (str(s), dice_at(0.2, s)) for s in range(2, 13)
    ]
    ticks += [("X", dice_at(3.5, 0.2)), ("S", dice_at(-0.8, 7))]
    return mn.VGroup(*cells, *(mn.Text(t, font_size=20, color=G).move_to(p) for t, p in ticks))


def dice_hits(cells: list[tuple[int, int]], colour: object) -> mn.VGroup:
    return tagged(
        mn.VGroup(*(mn.Square(CELL, color=colour, stroke_width=5).move_to(dice_at(*c)) for c in cells)), "h"
    )


def disk_picture() -> mn.VGroup:
    spots = [(math.sqrt((i + 0.5) / DOTS), i * 2.39996) for i in range(DOTS)]
    pos = (STAGE + 2.1 * r * (mn.RIGHT * math.cos(t) + mn.UP * math.sin(t)) for r, t in spots)
    return mn.VGroup(
        mn.Circle(radius=2.1, color=G).move_to(STAGE), *(mn.Dot(p, radius=0.035, color=G) for p in pos)
    )


def disk_cut(x: float) -> mn.Line:
    h = 2.1 * math.sqrt(1 - x * x)
    base = STAGE + mn.RIGHT * 2.1 * x
    return tagged(mn.Line(base + mn.DOWN * h, base + mn.UP * h, color=P, stroke_width=6), "h")


def tail_axes() -> mn.VGroup:
    ax = mn.Axes(x_range=[0, 1, 0.25], y_range=[0, 1, 0.25], x_length=4.2, y_length=3.6, tips=False)
    ax.set_color(G).move_to(STAGE)
    plot = ax.plot(lambda d: (1 - d) ** 2, x_range=[0, 1], color=P)
    under = ax.get_area(plot, x_range=(0, 1), color=P, opacity=0.4)
    d, name = mn.Text("d", font_size=24, color=G), mn.Text("P(gap > d)", font_size=24, color=P)
    return tagged(
        mn.VGroup(ax, plot, under, d.move_to(ax.c2p(0.5, -0.12)), name.move_to(ax.c2p(0.62, 0.62))), "h"
    )


SLOW = {30: 0.49}  # extra seconds where the 4K voice ran past its slot


class Joint(LessonScene):
    def construct(self) -> None:
        self.script, self.count, self.work, self.t = script_lines(Path(__file__).parent), 0, [], texts()
        self.add(mn.Text("Joint distributions", font_size=30, color=G).to_corner(mn.UL))
        for step in (self.question, self.intuition, self.derivation, self.tools, self.dice, self.gap):
            step()
        for step in (self.disk, self.strip, self.back, self.recap):
            step()
        self.wait(1)

    def go(self, how: str, *mobs: object) -> None:
        # say the next line over `mobs`; how: a all, p panel, s stage, h highlights, ! write, digit secs
        anims = [mn.Write(m) if "!" in how else mn.FadeIn(m) for m in mobs]
        tag = lambda m: getattr(m, "tag", "p" if m.get_center()[0] > 1 else "s")  # noqa: E731
        gone = [m for m in self.work if "a" in how or tag(m) in how]
        if gone:
            anims = [mn.Succession(mn.FadeOut(mn.VGroup(*gone), run_time=0.3), mn.AnimationGroup(*anims))]
            self.work = [m for m in self.work if m not in gone]
        self.work.extend(mobs)
        words, self.count = len(self.script[self.count].split()), self.count + 1
        seconds = float(next((c for c in how if c.isdigit()), 1))
        hold = 0.4 * (words > 22) + 0.5 * (words > 25) + SLOW.get(self.count - 1, 0.0)
        self.say(*anims, run_time=seconds, hold=hold)

    def question(self) -> None:
        self.go("a2", cc(1.0, "I:32|X, Y: independent, uniform on (0, 1)", r"P:56|$X + Y < 1"))
        self.go("", cc(-1.4, "I:40|still independent?", r"P:44|$P(X > \frac12 \mid X + Y < 1) = \,?"))
        self.go("", cc(-3.0, "G:26|reported on prep sites: SIG, Akuna, DRW, Citadel, Jump, Jane Street"))
        names = (
            "where the pair lives: the joint",
            "what each does alone: the marginals",
            "a test for independence",
        )
        self.go("a3", cc(0.5, *(f"P:40|{s}" for s in names)))
        self.go("", cc(-2.2, "M:36|then: a dice table, a distance, a disk"))

    def intuition(self) -> None:
        self.go("a2", unit_square(), square_dots(), col(1.6, "P:40|a chance is an area"))
        self.go("p", col(1.0, r"P:46|$\text{joint density} = 1", "G:32|flat over the whole square"))
        self.go("p", col(1.2, "I:34|keep the cases where it holds,\nand divide by their chance"))
        big = poly([(0, 0), (1, 0), (0, 1)], P, 0.3, "t")
        self.go("p", big, lab("(1, 0)", 1.12, 0.06), lab("(0, 1)", 0.14, 1.05), col(1.4, r"P:50|$X + Y < 1"))
        self.go("p", col(1.0, r"I:46|$\text{area} = \frac12", "M:32|chance of the condition: a half"))
        rule = r"M:36|$\text{chance} = \frac{\text{part's area}}{\text{triangle's area}}"
        self.go(
            "p",
            lab("density 2", 0.3, 0.1, P),
            col(1.0, r"P:42|$\text{height} = \frac{1}{\text{area}} = 2", rule),
        )

    def derivation(self) -> None:
        t, small = self.t, poly([(0.5, 0), (1, 0), (0.5, 0.5)], M, 0.6)
        mid = tagged(mn.DashedLine(at(0.5, 0), at(0.5, 1), color=G), "h")
        self.go("p", small, mid, lab("1/2", 0.5, -0.07), col(1.6, r"M:50|$X > \frac12"))
        self.go("p", col(0.2, "I:38|" + t["small"], "P:50|" + t["quarter"], "G:28|with no condition: a half"))
        cut = tagged(mn.Line(at(0.2, 0), at(0.2, 0.8), color=M, stroke_width=4), "h")
        self.go(
            "p",
            cut,
            lab("1 - x", 0.31, 0.5, I, 28),
            col(1.0, r"I:44|$\text{slice} = 1 - x", r"P:40|$\text{times density } 2"),
        )
        what = "M:32|marginal: the joint with the other\nvariable added up"
        self.go("p", col(1.0, what, r"P:46|$\text{density of } X:\ 2(1 - x)"))
        dot = tagged(mn.Dot(at(1 / 3, 1 / 3), color=P), "h")
        self.go(
            "p", dot, lab("1/3", 0.33, -0.1, P), col(1.0, r"I:36|$\text{average of } X", "P:40|" + t["mean"])
        )
        rule9 = r"I:44|$P(A \text{ and } B) = P(A)\,P(B)"
        self.go("ph", col(1.0, rule9, "G:28|independent events: step nine's rule"))
        self.go("p", col(1.2, "P:36|for every pair of events:\none failing pair is enough"))
        out = r"P:38|$P(X > \frac34 \text{ and } Y > \frac34) = 0"
        self.go("p", corner(), col(1.0, out, "G:28|given the condition: outside the triangle"))
        far = poly([(0.75, 0), (1, 0), (0.75, 0.25)], M, 0.7)
        self.go("ph", far, col(1.0, "I:36|" + t["area32"], "M:46|" + t["corner"]))
        no = r"P:40|$\text{product} \ne 0 = \text{joint}"
        self.go("p", col(0.8, "I:44|" + t["prod"], no, "P:44|dependent"))
        self.go("p", col(0.6, "I:32|a flat region that is not a rectangle fails:\na corner has density 0"))

    def tools(self) -> None:
        self.go("a2", cc(1.8, "G:32|detour: two tools for the follow-ups", "P:42|1. the tail rule"))
        self.go("!2", cc(0.3, r"I:42|$\text{average of } X = \int_0^\infty P(X > t)\,dt"))
        lotus = r"I:38|$\text{average of } g(X, Y) = \iint g(x, y)\, f(x, y)\,dx\,dy"
        self.go("2", cc(-1.5, "P:42|2. two-dimensional LOTUS", lotus))
        split = r"I:36|$\text{independent: average of } XY = (\text{average of } X)(\text{average of } Y)"
        self.go("a2", cc(0.6, split, "G:30|the table of products splits, as in step 20"))

    def dice(self) -> None:
        self.go("a2", dice_grid(), col(1.4, "I:36|X: first die, S: sum", "G:30|36 outcomes"))
        self.go(
            "p",
            col(1.0, r"P:46|$\frac{1}{36} \text{ per filled cell}", "G:28|S = X + the second die (1 to 6)"),
        )
        a = r"P:40|$P(X = 6 \mid S = 10) = " + fr(p_x_given_s(6, 10))
        self.go("p", dice_hits([(4, 10), (5, 10), (6, 10)], P), col(1.0, a, "I:32|keep one row: 3 cells"))
        b = r"M:40|$P(S = 7 \mid X = x) = " + fr(p_s_given_x(7, 3))
        self.go("ph", dice_hits([(x, 7) for x in range(1, 7)], M), col(1.0, b, "I:32|the same for every x"))
        c = r"I:44|$P(S = 7) = \frac{6}{36} = " + fr(p_s(7))
        self.go("p", col(1.0, c, "M:36|S = 7 is independent of X"))
        two = [
            ("I", "", p_s(2)),
            ("P", r" \mid X = 1", p_s_given_x(2, 1)),
            ("P", r" \mid X = 6", p_s_given_x(2, 6)),
        ]
        rows = (rf"{c}:40|$P(S = 2{g}) = {fr(v)}" for c, g, v in two)
        self.go("ph", dice_hits([(1, 2)], P), col(1.0, *rows))
        self.go("", col(-2.0, "P:36|one failing cell: dependent", "G:28|(step 10's larger and smaller dice)"))

    def gap(self) -> None:
        t, d = self.t, 0.4
        self.go(
            "a2",
            unit_square(),
            col(1.2, r"P:50|$\text{gap} = |X - Y|", "I:32|average gap: two uniform numbers"),
        )
        legs = (poly([(0, 0.25), (0, 1), (0.75, 1)], P, 0.45), poly([(0.25, 0), (1, 0), (1, 0.75)], P, 0.45))
        self.go("p", *legs, col(1.0, "P:38|" + t["miss"], "G:28|step 16: the meeting problem"))
        more = (poly([(0, d), (0, 1), (1 - d, 1)], P, 0.45), poly([(d, 0), (1, 0), (1, 1 - d)], P, 0.45))
        self.go("ph", *more, lab("1 - d", 0.25, 0.8, I, 28), col(1.4, r"P:42|$P(\text{gap} > d) = (1 - d)^2"))
        self.go("psh", tail_axes(), col(1.0, "P:40|" + t["gap"], "G:30|area under the tail = the average"))
        lower = poly([(0, 0), (1, 0), (1, 1)], M, 0.4)
        say = r"I:38|$\text{average gap} = 2\iint_{y < x} (x - y)"
        self.go("ph", unit_square(), lower, lab("gap = x - y", 0.7, 0.3, I, 26), col(1.4, say))
        steps = (r"I:40|$\int_0^x (x - y)\,dy = \frac{x^2}{2}", "I:40|" + self.t["sixth"])
        self.go("p", col(1.0, *steps, "P:40|" + self.t["lotus"]))

    def disk(self) -> None:
        cuts = (disk_cut(0), disk_cut(0.6))
        self.go("a2", disk_picture(), *cuts, col(1.2, "P:36|uniform in the unit disk", "I:36|is X uniform?"))
        marg = r"P:40|$\text{density of } X:\ \frac{2\sqrt{1 - x^2}}{\pi}"
        self.go("p", col(1.0, r"I:38|$\text{area} = \pi \Rightarrow \text{density} = \frac1\pi", marg))
        rim, bar = mn.Circle(radius=2.1).move_to(STAGE), mn.Rectangle(width=2.1, height=4.4).move_to(STAGE)
        band = tagged(mn.Intersection(rim, bar).set_color(M).set_fill(M, 0.4), "h")
        within = (r"I:44|$P(|X| < \frac12)", r"P:40|$\frac{\sqrt3}{2\pi} + \frac13")
        self.go("p", band, col(1.0, *within))
        self.go("p", col(1.0, "P:38|" + self.t["disk"], "I:30|" + self.t["uni"], "M:32|so x is not uniform"))

    def strip(self) -> None:
        out = poly([(0, 0), (1, 0), (1, 0.5)], P, 0.45)
        self.go("a2", unit_square(), out, col(1.2, "I:36|given: X < 2Y", "P:40|" + self.t["lose"]))
        band = poly([(0, 0), (1, 1), (1, 0.5)], M, 0.45)
        pair = (lab("y = x", 0.7, 0.8, I), lab("y = x/2", 0.8, 0.28, I))
        self.go("p", band, *pair, col(1.2, "I:44|" + self.t["holds"], "M:32|strip: X > Y and X < 2Y"))
        self.go("p", col(1.0, "I:44|" + self.t["strip"], "P:50|" + self.t["third"]))

    def back(self) -> None:
        full = poly([(0, 0), (1, 0), (0, 1)], P, 0.3)
        self.go("a2", unit_square(), full, lab("density 2", 0.3, 0.1, P), col(1.6, "I:36|keep the triangle"))
        small = poly([(0.5, 0), (1, 0), (0.5, 0.5)], M, 0.6)
        self.go("ph", small, col(1.0, "P:50|" + self.t["quarter"], "G:30|not the half it was before"))
        self.go("ph", corner(), col(1.0, "P:44|" + self.t["none"], "P:40|dependent"))

    def recap(self) -> None:
        lines = (
            "I:34|flat on a region: chance = area share, marginal = slice × height",
            "I:34|independent: joint = product of marginals, everywhere",
            r"P:36|$P(X > \frac12 \mid X + Y < 1) = \frac14,\ \text{dependent}",
            r"M:34|$\text{average gap} = \frac13;\ \text{2D LOTUS: any } g(X, Y)",
            "M:28|page: no demo; try P(XY < 1/4) there. Chapter 7 drill, section 1",
            "P:30|next: covariance, from the average of XY",
        )
        for how, top, row in zip(
            ("a", "", "", "", "", ""), (2.4, 1.4, 0.4, -0.6, -1.7, -2.6), lines, strict=True
        ):
            self.go(how, cc(top, row))
