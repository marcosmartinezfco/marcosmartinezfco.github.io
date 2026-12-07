"""Step 27, Change of variables: the video for the page in this folder (see `script.md`)."""

from math import erf, exp, log, pi, sqrt
from pathlib import Path

import manim as mn
import numpy as np
from video_style import GHOST as GH
from video_style import INK as IN
from video_style import LAVENDER as LV
from video_style import MINT as MT
from video_style import PEACH as PK
from video_style import LessonScene
from voice_track import script_lines

RULE = [
    r"$P(S \le s) = P(R \le \ln s)$",
    r"$\frac{ds}{dr} = e^{r} = s$",
    r"$f_S(s) = \frac{f_R(\ln s)}{s}$",
]  # fmt: skip
LINES = script_lines(Path(__file__).parent)
SIGMA, LEVEL, K, BH = 0.2, 1.3, 4.0, 1.0  # return sd, the gain asked about, units per unit, per density
LX, RX, LB, RB = -4.0, 3.6, -0.5, -2.5  # the return panel, the price panel (s = 1.2 at RX), their baselines


def phi(z: float) -> float:
    return exp(-z * z / 2) / sqrt(2 * pi)


def big_phi(z: float) -> float:
    return 0.5 * (1 + erf(z / sqrt(2)))


def f_return(r: float) -> float:
    return phi(r / SIGMA) / SIGMA


def f_price(s: float) -> float:
    return phi(log(s) / SIGMA) / (SIGMA * s)


def f_recip(t: float) -> float:
    return f_price(1 / t) / t**2


def mean_price(sigma: float = SIGMA) -> float:
    return exp(sigma**2 / 2)


def gain_z() -> float:
    return log(LEVEL) / SIGMA


def gain_prob() -> float:
    return 1 - big_phi(gain_z())


def gain_tex(size: int) -> mn.Mobject:
    return tt(r"$1 - \Phi(" + decimal(gain_z()) + ") = " + decimal(gain_prob()) + "$", 0, 0, PK, size)


square_cdf = sqrt


def recip_above(y: float) -> float:
    return 1 / y


def decimal(x: float, places: int = 4) -> str:
    return f"{x:.{places}f}"


def lp(r: float, d: float = 0.0) -> np.ndarray:
    return np.array([LX + K * r, LB + BH * d, 0])


def rp(s: float, d: float = 0.0) -> np.ndarray:
    return np.array([RX + K * (s - 1.2), RB + BH * d, 0])


def tt(text: str, x: float = 0.0, y: float = 0.0, colour: object = IN, size: int = 36) -> mn.Mobject:
    if text[0] == "$":
        return mn.MathTex(text.strip("$"), color=colour, font_size=size).move_to([x, y, 0])
    return mn.Text(text, color=colour, font_size=size * 0.7).move_to([x, y, 0])


def rt(text: str, y: float, colour: object = IN, size: int = 38) -> mn.Mobject:
    return tt(text, 3.5, y, colour, size)


def ct(text: str, y: float, colour: object = IN, size: int = 36) -> mn.Mobject:
    return tt(text, 0, y, colour, size)


def pt(at: object, text: str, x: float, y: float, colour: object = GH) -> mn.Mobject:
    return tt(text, *at(x, y)[:2], colour, 28)


def bell(at: object, f: object, span: tuple[float, float], colour: object, fill: float = 0.0) -> mn.VMobject:
    lo, hi = span
    pts = [at(t, f(t)) for t in np.linspace(lo, hi, 90)]
    if fill:
        return mn.Polygon(at(lo), *pts, at(hi), color=colour, fill_opacity=fill, stroke_width=0)
    return mn.VMobject(color=colour, stroke_width=4).set_points_smoothly(pts)


def trace(point: object, span: tuple[float, float], colour: object) -> mn.VMobject:
    pts = [point(u) for u in np.linspace(*span, 90)]
    return mn.VMobject(color=colour, stroke_width=4).set_points_smoothly(pts)


def axis(at: object, span: tuple[float, float], ticks: list[float], label: tuple[str, object]) -> mn.VGroup:
    (lo, hi), (name, colour) = span, label
    marks = [tt(f"{t:g}", *at(t, -0.3)[:2], GH, 28) for t in ticks]
    return mn.VGroup(
        mn.Line(at(lo), at(hi), color=GH), *marks, tt(name, *at((lo + hi) / 2, -1.0)[:2], colour, 30)
    )


def dot_pair(r: float, colour: object) -> mn.VGroup:
    a, b = lp(r), rp(exp(r))
    return mn.VGroup(mn.Dot(a, color=MT), mn.Dot(b, color=colour), mn.Line(a, b, color=GH, stroke_width=1.5))


def column(items: list[tuple[str, object]], top: float, gap: float, size: int = 34) -> list[mn.Mobject]:
    return [tt(text, 0, top - gap * i, colour, size) for i, (text, colour) in enumerate(items)]


def slab(width: float, height: float, colour: object) -> mn.Rectangle:
    return mn.Rectangle(width=width, height=height, color=colour, fill_opacity=0.8, stroke_width=0)


class ChangeOfVariables(LessonScene):
    def say(self, *animations: mn.Animation, **kw: float) -> None:
        # long lines get extra hold: the voice runs longer than the estimate
        self.spoken = getattr(self, "spoken", -1) + 1
        words = len(LINES[self.spoken].split())
        super().say(*animations, hold=0.4 * (words > 22) + 0.5 * (words > 28), **kw)

    def show(self, *mobs: mn.Mobject) -> None:
        self.say(*(mn.FadeIn(m) for m in mobs))

    def change(self, *mobs: mn.Mobject) -> None:
        wipe = mn.FadeOut(mn.Group(*[m for m in self.mobjects if m is not self.title]), run_time=0.3)
        self.say(mn.Succession(wipe, mn.FadeIn(mn.Group(*mobs), run_time=0.7)))

    def construct(self) -> None:
        self.title = mn.Text("Change of variables", font_size=30, color=GH).to_corner(mn.UL)
        self.add(self.title)
        for part in ["question", "intuition", "rule", "mean", "gain", "follow_ups", "back", "recap"]:
            getattr(self, part)()

    def question(self) -> None:
        marks = (r"$E[S] = \,?$", -4.5), (r"$\text{median}(S) = \,?$", 0), (r"$P(S > 1.3) = \,?$", 4.5)
        qs = [tt(text, x, 0.4, PK, 42) for text, x in marks]
        self.show(ct(r"$R \sim N(0,\ 0.2^2)$", 2.4, MT, 48), ct("log return over a year", 3.3, GH, 34))
        self.show(qs[0], qs[1])
        self.show(qs[2])
        self.show(tt("reported: lognormal prices, Citadel Securities (Glassdoor)", 0, -1.2, GH))
        self.show(ct(r"$S = e^{R}$", 1.4, IN, 52))
        plan = ("1  the picture", -4.5), ("2  the density rule", 0), ("3  the mean without it", 4.5)
        self.show(*(tt(name, x, -2.5, GH, 34) for name, x in plan))

    def intuition(self) -> None:
        rax = axis(rp, (0.4, 2.0), [0.5, 1, 1.5, 2], (r"$\text{price } S = e^{R}$", PK))
        lax = axis(lp, (-0.5, 0.5), [-0.4, -0.2, 0, 0.2, 0.4], ("return R", MT))
        self.change(lax, rax, bell(lp, f_return, (-0.5, 0.5), MT))
        zero, label = dot_pair(0, PK), tt(r"$e^0 = 1$", *rp(1.45, 0.4)[:2], PK, 30)
        self.show(zero, label)
        half = bell(lp, f_return, (-0.5, 0), MT, 0.3)
        flag = mn.VGroup(mn.DashedLine(rp(1), rp(1, 0.7), color=PK), tt("median 1", *rp(1, 1.0)[:2], PK, 30))
        self.show(half, flag)
        down, up, d = dot_pair(-0.2, PK), dot_pair(0.2, PK), decimal
        tag_down = tt(f"-0.2 gives {d(exp(-0.2), 2)}: down {d(1 - exp(-0.2), 2)}", -4, 2.7, PK, 34)
        tag_up = tt(f"+0.2 gives {d(exp(0.2), 2)}: up {d(exp(0.2) - 1, 2)}", -4, 2.1, PK, 34)
        self.show(down, tag_down)
        self.show(up, tag_up)
        ticks = mn.VGroup(*(dot_pair(r / 10, PK) for r in (-4, -3, -1, 1, 3, 4)))
        self.show(ticks)
        gone = mn.Group(ticks, up, down, zero, label, tag_down, tag_up)
        self.say(mn.FadeOut(gone), mn.FadeIn(bell(rp, f_price, (0.4, 2.0), PK)))

    def rule(self) -> None:
        s = exp(0.2)
        rows = column(list(zip(RULE, (IN, MT, PK), strict=True)), 3.4, 0.85)
        self.show(rows[0])
        shades = bell(lp, f_return, (-0.5, 0.2), MT, 0.35), bell(rp, f_price, (0.4, s), PK, 0.35)
        self.show(*shades, pt(lp, r"$\ln s$", 0.2, -0.65, MT), pt(rp, "s", s, -0.65, PK))
        sl, sr = slab(K * 0.04, BH * f_return(0.2), MT), slab(K * s * 0.04, BH * f_price(s), PK)
        sl.move_to(lp(0.2, f_return(0.2) / 2)), sr.move_to(rp(s, f_price(s) / 2))
        self.show(sl, sr, pt(lp, r"$dr$", 0.2, 1.8, MT), pt(rp, r"$s\,dr$", s, 1.6, PK))
        self.show(rows[1])
        self.show(tt("same area: wider, so lower", -4, -2.0, GH, 34), rows[2])
        general = ct(r"$f_Y(y) = f_X(x)\left|\frac{dx}{dy}\right|$", 3.0, PK, 38)
        self.say(mn.FadeOut(mn.Group(*rows)), mn.FadeIn(general))
        self.show(ct(r"$f_S(s) = \frac{\varphi(\ln s / \sigma)}{\sigma s}, \quad \sigma = 0.2$", 2.1))

    def mean(self) -> None:
        z, g = "z - \\sigma", GH
        fr = r"\frac{(" + z + r")^2}{2}"
        rows = column(
            [
                (r"$R = \sigma Z, \quad Z \sim N(0,1)$", IN),
                (r"$E[e^{\sigma Z}] = \int e^{\sigma z}\,\varphi(z)\,dz$", IN),
                (r"$e^{\sigma z}\varphi(z) = \frac{1}{\sqrt{2\pi}}\,e^{\,\sigma z - z^2/2}$", IN),
                (r"$\sigma z - \frac{z^2}{2} = \frac{\sigma^2}{2} - " + fr + "$", PK),
                (r"$-" + fr + r" = -\frac{z^2}{2} + \sigma z - \frac{\sigma^2}{2}$", g),
                (r"$= e^{\sigma^2/2}\cdot\varphi(" + z + ")$", IN),
                (r"$E[e^{\sigma Z}] = e^{\sigma^2/2}$", PK),
            ],
            2.9,
            0.8,
        )
        self.change(rows[0])
        for row in rows[1:5]:
            self.show(row)
        self.show(rows[5], tt("a normal density: area 1", 4.8, -0.4, g, 30))
        self.show(rows[6], tt("for any sigma, positive or negative", 4.8, -1.2, g, 30))
        self.show(ct(r"$M(t) = e^{t^2/2}\ \text{stated in step 21, now proved}$", -2.5, g, 32))
        self.show(ct(r"$\sigma = 0.2:\quad e^{0.02} = " + decimal(mean_price()) + "$", -3.3, MT, 40))
        self.jensen()

    def jensen(self) -> None:
        def at(x: float, y: float) -> np.ndarray:
            return np.array([2.2 * x, -1.6 + y, 0])

        marks = [pt(at, f"{x}", x, -0.8) for x in (-1, 0, 1)]
        ends = [mn.Dot(at(x, exp(x)), color=PK) for x in (-1, 1)]
        chord, mid = mn.Line(at(-1, exp(-1)), at(1, exp(1)), color=GH), (exp(-1) + exp(1)) / 2
        self.change(
            trace(lambda x: at(x, exp(x)), (-1.3, 1.3), PK), mn.Line(at(-3, -0.4), at(3, -0.4), color=GH),
            *marks, *ends, chord, mn.Dot(at(0, 1), color=MT), mn.Dot(at(0, mid), color=PK),
            tt("g(E X)", 1.3, -1.2, MT, 34), tt("E g(X)", -1.6, 0.7, PK, 34),
            tt("g = e to the x", -4, 1.6, PK, 34),
        )  # fmt: skip
        self.show(ct("a convex g lifts the average: Jensen's inequality", 2.5, IN, 38))

    def gain(self) -> None:
        zb, lg = lambda z, d=0.0: np.array([2.0 * z, -3.0 + 6 * d, 0]), decimal(log(LEVEL))
        r1, r2 = ct(r"$S > 1.3 \iff R > \ln 1.3 = " + lg + "$", 3.0, IN, 38), ct(
            r"$z = \frac{" + lg + r"}{0.2} = " + decimal(gain_z()) + "$", 2.1, PK, 38)  # fmt: skip
        self.change(r1)
        bellz = mn.Line(zb(-2.8), zb(2.8), color=GH), bell(zb, phi, (-2.8, 2.8), MT)
        self.show(
            r2,
            *bellz,
            pt(zb, f"{gain_z():.2f}", gain_z(), -0.05, PK),
            mn.DashedLine(zb(gain_z()), zb(gain_z(), 0.12), color=PK),
        )
        marks = [mn.DashedLine(zb(a), zb(a, b), color=LV) for a, b in ((1, 0.3), (1.645, 0.2))]
        marks += [pt(zb, f"{100 * (1 - big_phi(a)):.0f} %", a, b, LV) for a, b in ((1, 0.35), (1.645, 0.25))]
        marks += [pt(zb, f"{a}", a, -0.05) for a in (1, 1.645)]
        self.show(*marks)
        self.show(bell(zb, phi, (gain_z(), 2.8), PK, 0.5), gain_tex(40).move_to([0, 1.3, 0]))

    def follow_ups(self) -> None:
        names = ("1  exchange rates", -4.5), ("2  a square", 0), ("3  a reciprocal", 4.5)
        self.change(*(tt(n, x, 2.8, GH, 38) for n, x in names))
        self.show(tt("S = dollars per euro", -3.5, 1.4, PK, 40), rt("1/S = euros per dollar", 1.4, LV, 40))
        self.show(
            tt(r"$\frac{1}{S} = e^{-R}$", -3.5, -0.4, IN, 44), rt(r"$-R \sim N(0,\ 0.2^2)$", -0.4, IN, 44)
        )

        def panel(f: object, colour: object, name: str, x: float) -> mn.VGroup:
            g = mn.VGroup(mn.Line(rp(0.4), rp(2.0), color=GH), bell(rp, f, (0.4, 2.0), colour))
            return mn.VGroup(g.scale(0.6).move_to([x, 0.4, 0]), tt(name, x, 1.9, colour, 40))

        words = ct("same curve, same average " + decimal(mean_price()), 3.2, IN, 36)
        self.change(
            panel(f_price, PK, "S", -3.2), panel(f_recip, LV, "1/S", 3.2), tt("=", 0, 0.8, GH, 60), words
        )
        self.show(
            tt("each average is in a different currency", -3.5, -2.8, GH, 34),
            rt(r"$\frac{1}{x}\ \text{is convex}$", -2.8, PK, 40),
        )
        self.square()
        self.reciprocal()

    def square(self) -> None:
        def pa(x: float, y: float) -> np.ndarray:
            return np.array([-3.5 + 2.6 * x, -2.8 + 2.6 * y, 0])

        def box(h: float, colour: object) -> mn.VGroup:  # the stretch of X where Y is below h
            w = sqrt(h)
            lines = [mn.DashedLine(pa(s * w, 0), pa(s * w, h), color=colour) for s in (-1, 1)]
            return mn.VGroup(mn.Line(pa(-w, 0), pa(w, 0), color=colour, stroke_width=8), *lines,
                             mn.DashedLine(pa(-w, h), pa(w, h), color=colour))  # fmt: skip

        axes = mn.VGroup(mn.Line(pa(-1.2, 0), pa(1.2, 0), color=GH), mn.Line(pa(0, 0), pa(0, 1.2), color=GH))
        self.change(
            axes, trace(lambda x: pa(x, x * x), (-1.05, 1.05), PK), rt(r"$Y = X^2,\ X \sim U(-1, 1)$", 2.8)
        )
        ticks = [
            pt(pa, f, x, y, MT)
            for f, x, y in (
                (r"$-\frac12$", -0.5, -0.16),
                (r"$\frac12$", 0.5, -0.16),
                (r"$\frac14$", -0.2, 0.55),
            )
        ]
        self.show(
            box(0.25, MT), *ticks, rt(r"$P(Y < 0.25) = " + decimal(square_cdf(0.25), 1) + "$", 1.5, MT, 40)
        )
        self.show(box(0.09, LV), pt(pa, r"$y$", -0.62, 0.09, LV), pt(pa, r"$\sqrt{y}$", 0.3, -0.14, LV))
        self.show(rt(r"$P(Y \le y) = \sqrt{y}$", 0.4), rt(r"$f_Y(y) = \frac{1}{2\sqrt{y}}$", -0.6, PK, 40))
        self.show(rt("two branches added: 2 times 1/2 times 1/(2 root y)", -1.8, GH, 34))

    def reciprocal(self) -> None:
        def ua(u: float, y: float) -> np.ndarray:
            return np.array([-6 + 5 * u, -3 + 0.3 * y, 0])

        axes = mn.VGroup(mn.Line(ua(0, 0), ua(1.05, 0), color=GH), mn.Line(ua(0, 0), ua(0, 12), color=GH))
        self.change(
            axes, trace(lambda u: ua(u, 1 / u), (0.085, 1), PK), rt(r"$Y = 1/U,\ U \sim U(0, 1)$", 2.8)
        )
        marks = [pt(ua, "0.1", 0.1, -0.9), pt(ua, "10", -0.07, 10)]
        guide = mn.DashedLine(ua(0, 10), ua(0.1, 10), color=GH), mn.Dot(ua(0.1, 10), color=PK)
        self.show(mn.Line(ua(0, 0), ua(0.1, 0), color=MT, stroke_width=8), *guide, *marks,
                  rt(r"$P(Y > y) = \frac{1}{y}$", 2.0, MT, 40),
                  rt(r"$P(Y > 10) = " + decimal(recip_above(10), 1) + "$", 1.1, PK, 40))  # fmt: skip
        self.show(rt(r"$f_Y(y) = \frac{1}{y^2},\ y > 1$", 0.2))
        self.show(rt(r"$P(Y > t) = 1,\ t \le 1;\quad \frac{1}{t},\ t > 1$", -0.7, GH, 34))
        self.show(rt(r"$E[Y] = 1 + \int_1^\infty \frac{dy}{y}$", -1.6))
        self.show(rt(r"$\int_1^{b} \frac{dy}{y} = \ln b \to \infty$", -2.6, PK))
        self.show(rt("finite for sure, like step 17's wait", -3.5, GH, 34))

    def back(self) -> None:
        self.change(ct(r"$S = e^{R},\quad R \sim N(0,\ 0.2^2)$", 3.0, IN, 44))
        med, avg = r"$\text{median} = e^{0} = 1$", r"$E[S] = e^{0.02} = " + decimal(mean_price()) + "$"
        self.show(tt(med, -3.6, 1.4, MT, 42), tt(avg, 3.6, 1.4, PK, 42))
        self.show(ct("convex: the average sits above the median", 0.1, GH, 38))
        self.show(gain_tex(42).move_to([0, -1.2, 0]))
        self.show(
            tt(r"$S = e^{R}$", -5.2, -2.8, GH, 38),
            tt(r"$\text{median } 1,\ E[S] = e^{\sigma^2/2}$", 0, -2.8, GH, 38),
        )
        self.show(tt("log, then table", 5.0, -2.8, GH, 38))

    def recap(self) -> None:
        cards = [
            [(r"$P(g(X) \le y)$", IN), ("the CDF of the event", GH)],
            [(r"$f_Y = f_X\,\left|\frac{dx}{dy}\right|$", PK), ("two branches: add them", GH)],
            [(r"$R = \mu + \sigma Z$", IN), (r"$\text{median}\ e^{\mu}$", MT)],
            [(r"$E[S] = e^{\mu + \sigma^2/2}$", PK), ("above the median", GH)],
            [("completing the square: the mean, no density", IN), ("CDF and table: the probabilities", GH)],
            [(r"$E[S] = E[1/S] > 1$", PK), ("convexity, no free lunch", GH)],
            [(r"$1/U$", IN), ("infinite mean: check the tail integral", LV)],
            [("the page has no demo", GH), ("dollars, drift and the reciprocal are worked there", IN)],
            [("chapter 8 drill, section 1", MT), ("every number in code, and an exercise", GH)],
            [("next: sums", MT), ("independent normals add", IN)],
        ]
        for card in cards:
            self.change(*column(card, 1.2, 1.1, 44))
