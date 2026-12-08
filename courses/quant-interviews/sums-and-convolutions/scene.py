"""Step 28, Sums and convolutions: the video for the page in this folder (see `script.md`)."""

import math
from fractions import Fraction
from functools import cache
from pathlib import Path

import manim as mn
import numpy as np
from video_style import GHOST as G
from video_style import INK as I
from video_style import LAVENDER as L
from video_style import MINT as M
from video_style import PEACH as P
from video_style import LessonScene
from voice_track import script_lines

F, HERE = Fraction, Path(__file__).parent
RUNS, SEED, WIDTH, RUN_SEED = 1_000_000, 7, 12, 24
# SLOW: extra seconds on the script lines (0-based) where the 4K voice ran past its slot
RATE_A, RATE_B, SLOW = F(3, 2), F(5, 2), {58: 0.73}
SQ, STAGE, PANEL, BAR = 4.2, mn.LEFT * 3.7 + mn.UP * 0.2, mn.RIGHT * 3.5 + mn.UP * 0.2, 0.34
AXIS_MARKS = (("1", 1, -0.18), ("2", 2, -0.18), ("s", 2.25, -0.18), ("density", 0.4, 1.12))
DENSITY = r"$\text{density of } S_n,\ 0 \le s \le 1"
COLOURS = {"I": I, "P": P, "M": M, "G": G, "L": L}


def tri(s: float) -> float:
    return max(0.0, min(s, 2 - s))  # density of the sum of two uniforms


def corner_above(t: F) -> F:
    return (2 - t) ** 2 / 2  # P(X + Y > t) for 1 <= t <= 2


def density_n(n: int, s: float) -> float:
    return s ** (n - 1) / math.factorial(n - 1)  # S_n on (0, 1)


def p_wait_exceeds(n: int) -> F:
    return F(1, math.factorial(n))  # P(N > n)


def mean_wait() -> float:
    return sum(1 / math.factorial(n) for n in range(40))


@cache
def waits() -> np.ndarray:
    rng = np.random.default_rng(SEED)
    return (rng.random((RUNS, WIDTH)).cumsum(axis=1) > 1).argmax(axis=1) + 1


def example_run() -> list[float]:
    rng, draws = np.random.default_rng(RUN_SEED), []
    while sum(draws) <= 1:
        draws.append(float(rng.random()))
    return draws


def pois(rate: float, k: int) -> float:
    return math.exp(-rate) * rate**k / math.factorial(k)


def total_by_sum(n: int) -> float:
    return sum(pois(1.5, k) * pois(2.5, n - k) for k in range(n + 1))


def p_a_given_total(k: int, n: int) -> F:
    p = RATE_A / (RATE_A + RATE_B)
    return math.comb(n, k) * p**k * (1 - p) ** (n - k)


def phi(x: np.ndarray | float, var: float = 1.0) -> np.ndarray | float:
    return np.exp(-(x**2) / (2 * var)) / math.sqrt(2 * math.pi * var)


def p_normal_sum_above(t: float) -> float:
    return 0.5 * math.erfc(t / 2)  # sum of two standard normals has sd root two


def conv_exp(s: float) -> float:
    return s * math.exp(-s)


def tail_exp_sum(t: float) -> float:
    return (1 + t) * math.exp(-t)


def fr(f: F) -> str:
    return str(f.numerator) if f.denominator == 1 else rf"\frac{{{f.numerator}}}{{{f.denominator}}}"


def facts() -> dict[str, str]:
    p13 = p_a_given_total(1, 3)
    inv = ", ".join(fr(p_wait_exceeds(n)) for n in range(1, 6))
    return {
        "eighth": rf"P(X + Y > \frac32) = \frac12 \cdot \frac12 \cdot \frac12 = {fr(corner_above(F(3, 2)))}",
        "chances": inv.replace(", ", r",\ "),
        "e": rf"e \approx {mean_wait():.4f}",
        "sim": rf"\approx {waits().mean():.2f}",
        "none": rf"e^{{-4}} \approx {pois(4, 0):.4f}",
        "cond": rf"3 \cdot \frac38 \left(\frac58\right)^2 = {fr(p13)} \approx {float(p13):.4f}",
        "norm": rf"1 - \Phi(\sqrt{{2}}) \approx {p_normal_sum_above(2):.4f}",
        "exp": rf"4e^{{-3}} \approx {tail_exp_sum(3):.4f}",
    }


def at(x: float, y: float) -> np.ndarray:
    return STAGE + mn.RIGHT * (x - 0.5) * SQ + mn.UP * (y - 0.5) * SQ


def col(top: float, *rows: str, where: np.ndarray = PANEL) -> mn.VGroup:
    items = []  # rows are "C40|text": C a colour letter, 40 the size, text starting with $ is maths
    for row in rows:
        head, _, body = row.partition("|")
        make = mn.MathTex if body[0] == "$" else mn.Text
        items.append(make(body.removeprefix("$"), color=COLOURS[head[0]], font_size=int(head[1:] or 36)))
    group = mn.VGroup(*items).arrange(mn.DOWN, buff=0.3)
    wide = 12.5 if where is mn.ORIGIN else 6.6
    return group.scale_to_fit_width(min(group.width, wide)).move_to(where + mn.UP * top)


def tagged(mob: mn.Mobject, tag: str) -> mn.Mobject:
    mob.tag = tag
    return mob


def note(text: str) -> mn.Mobject:
    make = mn.MathTex if text[0] == "$" else mn.Text
    return make(text.removeprefix("$"), font_size=26, color=G).move_to(mn.LEFT * 3.7 + mn.UP * 2.3)


def tag_of(m: mn.Mobject) -> str:
    x = m.get_center()[0]
    return getattr(m, "tag", "p" if x > 1.2 else "s" if x < -1.2 else "c")


def curve_name(ax: mn.Axes, text: str, colour: mn.ManimColor, x: float, y: float) -> mn.Text:
    return mn.Text(text, font_size=22, color=colour).move_to(ax.c2p(x, y))


def lab(text: str, x: float, y: float, colour: mn.ManimColor = G) -> mn.Text:
    return tagged(mn.Text(text, font_size=24, color=colour).move_to(at(x, y)), "h")


def square() -> mn.VGroup:
    sq = mn.Square(SQ, color=G).move_to(STAGE).set_fill(M, 0.1)
    names = (("0", -0.05, -0.06), ("1", 1.04, -0.06), ("1", -0.07, 1), ("X", 0.5, -0.2), ("Y", -0.08, 0.5))
    return mn.VGroup(sq, *(mn.Text(t, font_size=22, color=G).move_to(at(x, y)) for t, x, y in names))


def cut(s: float) -> mn.Line:
    a, b = max(0, s - 1), min(1, s)
    return mn.Line(at(a, s - a), at(b, s - b), color=P, stroke_width=6)


def shape(corners: list[tuple[float, float]], colour: mn.ManimColor, opacity: float) -> mn.Polygon:
    return tagged(mn.Polygon(*(at(*c) for c in corners), color=colour).set_fill(colour, opacity), "h")


def gantt() -> mn.VGroup:
    draws, parts, total = example_run(), [], 0.0
    for i, u in enumerate(draws):
        a, b, y = -6.4 + 5.2 * total, -6.4 + 5.2 * (total + u), 1.8 - 0.7 * i
        bar = mn.Rectangle(width=b - a, height=0.45, color=M if i < len(draws) - 1 else P, stroke_width=2)
        bar.set_fill(bar.get_color(), 0.4).move_to(mn.RIGHT * (a + b) / 2 + mn.UP * y)
        parts += [bar, mn.Text(f"{u:.2f}", font_size=22, color=I).move_to(bar.get_left() + mn.RIGHT * 0.4)]
        total += u
    line = mn.DashedLine(mn.RIGHT * -1.2 + mn.UP * 2.3, mn.RIGHT * -1.2 + mn.DOWN * 0.1, color=G)
    one = mn.Text("1", font_size=24, color=G).next_to(line, mn.UP, buff=0.1)
    return tagged(mn.VGroup(*parts, line, one), "s")


def bars(
    vals: list[float], colour: mn.ManimColor, origin: np.ndarray, unit: float, first: int = 0
) -> mn.VGroup:
    out = []
    for i, v in enumerate(vals):
        x = origin + mn.RIGHT * i * (BAR + 0.1)
        rect = mn.Rectangle(width=BAR, height=max(v * unit, 0.02), color=colour, stroke_width=1)
        out += [rect.set_fill(colour, 0.6).move_to(x, aligned_edge=mn.DOWN)]
        out += [mn.Text(str(first + i), font_size=20, color=G).move_to(x + mn.DOWN * 0.25)]
    return mn.VGroup(*out)


def axes(xr: list[float], yr: list[float], size: tuple[float, float]) -> mn.Axes:
    return mn.Axes(x_range=xr, y_range=yr, x_length=size[0], y_length=size[1], tips=False).set_color(G)


def corners_picture() -> mn.VGroup:
    sq = [mn.LEFT * 6 + mn.DOWN + 2 * (mn.RIGHT * x + mn.UP * y) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]
    front = [p + mn.RIGHT * 3.4 for p in sq]
    back = [p + mn.RIGHT * 0.9 + mn.UP * 0.7 for p in front]
    grey = [mn.Polygon(*sq), mn.Polygon(*front), mn.Polygon(*back)]
    peach = [mn.Polygon(sq[0], sq[1], sq[3]), mn.Polygon(front[1], front[3], back[0])]
    tags = [
        mn.Text(str(p_wait_exceeds(k)), font_size=28, color=P).next_to(grey[k - 2], mn.DOWN) for k in (2, 3)
    ]
    return mn.VGroup(
        *(m.set_color(G) for m in grey),
        *(mn.Line(a, b, color=G) for a, b in zip(front, back, strict=True)),
        *(m.set_color(P).set_fill(P, 0.5) for m in peach),
        *(mn.Line(front[0], v, color=P) for v in (front[1], front[3], back[0])),
        *tags,
    )


class Sums(LessonScene):
    def construct(self) -> None:
        self.script, self.count, self.work, self.facts = script_lines(HERE), 0, [], facts()
        self.sweep = mn.ValueTracker(0.8)
        self.add(mn.Text("Sums of independent draws", font_size=30, color=G).to_corner(mn.UL))
        for name in "question intuition derivation tail_sum simulation counts conditional normals".split():  # noqa: SIM905
            getattr(self, name)()
        self.exponentials(), self.back(), self.recap()
        self.wait(1)

    def go(self, *mobs: mn.Mobject, drop: str = "", t: float = 1.0, extra: tuple = ()) -> None:
        # say the next line over `mobs`; drop: tags to clear first (a all, p panel, s stage, h highlights)
        gone = [m for m in self.work if drop == "a" or tag_of(m) in drop]
        anims = [mn.FadeIn(m) for m in mobs] or [mn.Wait(0.1)]
        if gone:
            anims = [mn.Succession(mn.FadeOut(mn.VGroup(*gone), run_time=0.3), mn.AnimationGroup(*anims))]
            self.work = [m for m in self.work if m not in gone]
        self.work.extend(mobs)
        words, self.count = len(self.script[self.count].split()), self.count + 1
        hold = 0.4 * (words > 22) + 0.5 * (words > 25) + SLOW.get(self.count - 1, 0.0)
        self.say(*anims, *extra, run_time=t, hold=hold)

    def p(
        self, *rows: str, s: tuple = (), top: float = 0.8, drop: str = "p", mid: bool = False, **kw: object
    ) -> None:
        # one line: stage mobjects `s`, then the panel rows (mid centres them); drop "a" starts a new picture
        self.go(*s, col(top, *rows, where=mn.ORIGIN if mid else PANEL), drop=drop, t=2 - (drop != "a"), **kw)

    def question(self) -> None:
        self.go(gantt(), t=2)
        self.p("P44|N = 3 in this run", "M34|N: the number of draws", top=-1.3, drop="", mid=1)
        self.p(r"P40|$N > n \iff S_n \le 1", top=-2.4, drop="", mid=1)
        self.p(r"M36|$P(S_n \le 1) = \,?\quad\text{the law of a sum}", top=-2.4, drop="c", mid=1)

    def intuition(self) -> None:
        dot = tagged(mn.Dot(at(0.35, 0.6), color=M), "h")
        self.p("P40|a chance is an area", s=(square(), dot), top=1.4, drop="a")
        cutline = mn.always_redraw(lambda: cut(self.sweep.get_value()))
        self.add(cutline)
        self.work.append(cutline)
        self.go(lab("x + y = s", 0.62, 0.78, P), drop="p")
        arrow = tagged(mn.DoubleArrow(at(0, 0.05), at(0.8, 0.05), color=I, buff=0, tip_length=0.15), "h")
        ax = tagged(axes([0, 2, 1], [0, 1, 1], (5.2, 2.4)).move_to(PANEL + mn.UP * 0.9), "k")
        names = (mn.Text(t, font_size=22, color=G).move_to(ax.c2p(x, y)) for t, x, y in AXIS_MARKS)
        ticks = tagged(mn.VGroup(*names), "k")
        marks = (shape([(0, 0.8), (0.8, 0), (0.88, 0), (0, 0.88)], P, 0.7), arrow, lab("width", 0.4, 0.13, I))
        strip = r"I36|$\text{strip} = \text{width}\cdot\mathrm{d}s"
        self.p(strip, "P36|density = width", s=(*marks, ax, ticks), top=-1.4, drop="")
        self.sweep.set_value(0.02)
        val = self.sweep.get_value
        part = lambda: ax.plot(tri, x_range=[0, max(val(), 0.01)], color=P, use_smoothing=False)  # noqa: E731
        trace = mn.always_redraw(lambda: mn.VGroup(part(), mn.Dot(ax.c2p(val(), tri(val())), color=I)))
        self.add(trace)
        self.work.append(trace)
        self.go(drop="hp", t=12, extra=(self.sweep.animate(rate_func=mn.linear).set_value(2),))
        line = ax.plot(tri, x_range=[0, 2], color=P, use_smoothing=False)
        area = ax.get_area(line, x_range=(1.5, 2), color=P, opacity=0.5)
        corner, back = shape([(0.5, 1), (1, 0.5), (1, 1)], P, 0.5), self.sweep.animate.set_value(1.5)
        self.p("M34|$" + self.facts["eighth"], s=(corner, area, line), top=-1.4, extra=(back,))

    def derivation(self) -> None:
        dot = tagged(mn.Dot(at(0.3, 0.5), color=M), "s")
        names = (dot, lab("x", 0.3, -0.07), lab("s − x", 0.52, 0.5, L))
        back = (self.sweep.animate.set_value(0.8),)
        self.p("M36|X near x", "L36|Y near s − x", s=names, top=1.0, drop="phk", extra=back)
        self.p(r"P44|$f_X(x)\,f_Y(s - x)", "G30|independent: chances multiply")
        self.p(r"P44|$f_S(s) = \int f_X(x)\,f_Y(s - x)\,dx", "M34|the convolution")
        self.p("I34|uniforms: f = 1 where not zero", "P34|the integral = width of the cut")
        ax = axes([0, 1, 0.5], [0, 1.1, 0.5], (4.4, 3.4)).move_to(STAGE)
        spec = ((1, M, 1), (2, L, 0.8), (3, P, 0.4))
        curves = [ax.plot(lambda s, n=n: density_n(n, s), x_range=[0, 1], color=c) for n, c, _ in spec]
        names = [mn.Text(f"n = {n}", font_size=22, color=c).move_to(ax.c2p(1.15, y)) for n, c, y in spec]
        step = r"I40|$S_{n+1} = S_n + U"
        self.p(step, "G28|U: one more uniform draw", s=(ax, *curves, *names, note(DENSITY)), drop="a")
        self.p(step, r"M42|$f_{S_n}(s) = \frac{s^{n-1}}{(n-1)!}", "G28|for s at most 1")
        self.p(r"P42|$f_U(s - x) = 1 \quad (0 < x < s)", "G30|only x from 0 to s counts")
        self.p(r"P40|$\int_0^s \frac{t^{n-1}}{(n-1)!}\,dt = \frac{s^n}{n!}")
        self.p(r"I40|$f_{S_{n+1}}(s) = \frac{s^n}{n!}", "M34|the claim for n + 1: induction")
        area = ax.get_area(curves[2], x_range=(0, 0.8), color=P, opacity=0.4)
        self.p(r"P44|$P(S_n \le s) = \frac{s^n}{n!}", "G28|the same integral: area up to s", s=(area,))
        self.p(r"I36|$P(S_n \le 1) = \frac{1}{n!}", r"M36|$" + self.facts["chances"])
        self.p("M34|n dimensions", r"P50|$\frac{1}{n!}", s=(corners_picture(),), drop="a")

    def tail_sum(self) -> None:
        self.p(r"P44|$N > n \iff S_n \le 1", "G30|n = 0: certain", s=(gantt(),), drop="a")
        self.p(r"I42|$E[N] = \sum_{n \ge 0} P(N > n)", "G28|step thirteen's tail sum")
        vals = bars([float(p_wait_exceeds(n)) for n in range(6)], P, mn.LEFT * 4.6 + mn.DOWN * 1.8, 3.3)
        self.go(vals, note("P(N > n)"), drop="s")
        self.p(r"I34|$1 + 1 + \frac12 + \frac16 + \frac1{24} + \cdots", "M44|$" + self.facts["e"])
        self.p(r"G34|$\sum \frac{1}{n} = \infty \quad \text{(step seventeen)}", r"P40|$\sum \frac{1}{n!} = e")

    def simulation(self) -> None:
        shares = [float((waits() == n).mean()) for n in range(2, 9)]
        mean = r"I40|$\text{average of } N " + self.facts["sim"]
        rows = ("G30|1,000,000 seeded runs", mean, "M40|$" + self.facts["e"])
        chart = bars(shares, P, mn.LEFT * 5.2 + mn.DOWN * 1.8, 6.0, 2)
        self.p(*rows, s=(chart, note("share of runs with N = n")), drop="a")

    def counts(self) -> None:
        a = bars([pois(1.5, k) for k in range(9)], M, mn.LEFT * 6.2 + mn.UP * 0.2, 4.0)
        b = bars([pois(2.5, k) for k in range(9)], L, mn.LEFT * 6.2 + mn.DOWN * 1.9, 4.0)
        self.p("M34|A: rate 1.5 a minute", "L34|B: rate 2.5 a minute", "P34|total = ?", s=(a, b), drop="a")
        self.p("I32|$P(A + B = n)", r"P32|$= \sum_k P(A = k)\,P(B = n - k)", top=1.9)
        times = r"L30|$\times\, e^{-2.5}\frac{2.5^{n-k}}{(n-k)!}"
        self.p(r"M30|$\sum_k e^{-1.5}\frac{1.5^k}{k!}", times, top=1.6)
        self.p(r"I30|$= \frac{e^{-4}}{n!}\sum_k \binom{n}{k}\,1.5^k\,2.5^{n-k}", top=0.0, drop="")
        self.p(r"P36|$= \frac{e^{-4}\,4^n}{n!}", "G26|binomial theorem", top=-1.2, drop="")
        total = bars([total_by_sum(n) for n in range(11)], P, mn.LEFT * 6.2 + mn.DOWN * 1.2, 7.0)
        zero = "I36|$P(\\text{total} = 0) = " + self.facts["none"]
        self.p("P40|total: Poisson(4)", zero, s=(total,), drop="a")
        self.p("M32|rates add: 1.5 + 2.5 = 4", "G28|step fifteen: slices; here: convolution")

    def conditional(self) -> None:
        cond = bars([float(p_a_given_total(k, 3)) for k in range(4)], M, mn.LEFT * 5.2 + mn.DOWN * 1.2, 6.0)
        top = r"I30|$P(A = k \mid \text{total} = 3)"
        self.p(top, r"P30|$= \frac{P(A = k)\,P(B = 3 - k)}{P(\text{total} = 3)}", s=(cond,), drop="a")
        self.p("M34|A is binomial", r"P36|$n = 3,\quad p = \frac{1.5}{4} = \frac38")
        pick = tagged(mn.SurroundingRectangle(cond[2], color=P, buff=0.1), "h")
        self.p(r"P36|$" + self.facts["cond"], s=(pick,))

    def normals(self) -> None:
        ax = axes([-5, 5, 1], [0, 0.45, 0.1], (6.4, 3.0)).move_to(STAGE)
        one = ax.plot(lambda x: float(phi(x)), x_range=[-5, 5], color=M)
        two = ax.plot(lambda x: float(phi(x, 2)), x_range=[-5, 5], color=P)
        r1, r2 = (
            r"I34|$N(\mu_1, \sigma_1^2) + N(\mu_2, \sigma_2^2)",
            r"P34|$= N(\mu_1 + \mu_2,\ \sigma_1^2 + \sigma_2^2)",
        )
        cap = curve_name(ax, "N(0, 1)", M, 2.2, 0.3)
        self.p(r1, r2, "G28|step nineteen: stated", s=(ax, one, cap), drop="a")
        self.p(r"I42|$f_S(s) = \int \varphi(x)\,\varphi(s - x)\,dx")
        self.p(
            r"I36|$\frac{x^2}{2} + \frac{(s - x)^2}{2}",
            r"P36|$= \left(x - \frac{s}{2}\right)^2 + \frac{s^2}{4}",
        )
        name = curve_name(ax, "N(0, 2)", P, 3.4, 0.16)
        self.p(r"M36|$e^{-s^2/4} = e^{-s^2/(2 \cdot 2)}", "P36|variance 2", s=(two, name), top=-1.6, drop="")
        self.p(r"I36|$M_X(t) = E\!\left[e^{tX}\right]", r"P34|$e^{t(X+Y)} = e^{tX}\,e^{tY}", top=1.0)
        self.p(
            r"I30|$E[e^{tX}e^{tY}] = E[e^{tX}]\,E[e^{tY}]", "G28|independent: step twenty", top=-1.2, drop=""
        )
        self.p(
            r"I36|$X = \mu + \sigma Z", r"P34|$M_X(t) = e^{\mu t}\,M_Z(\sigma t) = e^{\mu t + \sigma^2 t^2/2}"
        )
        self.p(r"P36|$M_{X+Y}(t) = e^{(\mu_1 + \mu_2)\,t + (\sigma_1^2 + \sigma_2^2)\,t^2/2}")
        self.p("G28|determines the distribution (stated)", r"M36|$N(\mu_1 + \mu_2,\ \sigma_1^2 + \sigma_2^2)")
        tail = ax.get_area(two, x_range=(2, 5), color=P, opacity=0.5)
        self.p(r"P36|$\text{standard deviation } \sqrt{2}")
        self.p(r"P36|$P(X + Y > 2) = " + self.facts["norm"], s=(tail,))

    def exponentials(self) -> None:
        ax = axes([0, 6, 1], [0, 1, 0.5], (6.0, 3.0)).move_to(STAGE)
        decay = ax.plot(lambda x: math.exp(-x), x_range=[0, 6], color=M)
        gamma = ax.plot(conv_exp, x_range=[0, 6], color=P)
        self.p("M34|X, Y: independent, rate 1", r"I40|$f(x) = e^{-x}", s=(ax, decay), drop="a")
        self.p(r"I36|$\int_0^s e^{-x}\,e^{-(s - x)}\,dx", r"M36|$= e^{-s}\int_0^s dx")
        self.p(r"P50|$= s\,e^{-s}", "G30|not exponential", s=(gamma,))
        eq = r"I32|$\int_3^\infty s\,e^{-s}\,ds = \left[-(1 + s)\,e^{-s}\right]_3^\infty"
        area = ax.get_area(gamma, x_range=(3, 6), color=P, opacity=0.5)
        self.p(eq, r"P40|$" + self.facts["exp"], s=(area,))
        self.p("G30|step twenty-nine", "P36|the n-th arrival: the Gamma")

    def back(self) -> None:
        self.p(r"P50|$E[N] = e", s=(gantt(),), drop="a")
        self.p(r"P40|$N > n \iff S_n \le 1", r"M40|$\text{corner volume} = \frac{1}{n!}")
        self.p(r"P40|$1 + 1 + \frac12 + \frac16 + \cdots = e \approx 2.72")

    def recap(self) -> None:
        self.p(r"P34|$f_S(s) = \int f_X(x)\,f_Y(s - x)\,dx", top=2.2, drop="a", mid=1)
        self.p(r"M34|$P(N > n) = \frac{1}{n!},\quad E[N] = e", top=1.2, drop="", mid=1)
        self.p("I34|Poisson rates add; normals add means and variances", top=0.2, drop="", mid=1)
        self.p(r"L34|$\text{two rate-one exponentials: } s\,e^{-s}", top=-0.8, drop="", mid=1)
        self.p("G34|page: variants and interviews; drill section 2", top=-1.8, drop="", mid=1)
