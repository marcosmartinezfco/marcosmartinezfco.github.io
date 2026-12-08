"""Step 19, The normal, standardised: the video for the page in this folder (see `script.md`)."""

from math import erf, exp, pi, sqrt
from pathlib import Path

import manim as mn
import numpy as np
from video_style import GHOST as GH
from video_style import INCORRECT as BAD
from video_style import INK as IN
from video_style import LAVENDER as LV
from video_style import MINT as MT
from video_style import PEACH as PK
from video_style import LessonScene
from voice_track import script_lines

LINES = script_lines(Path(__file__).parent)
MU, SIGMA, FIVE_DAY_SD = 100, 2, 100 * sqrt(5)
CX, SC, Y0, H = -3.2, 1.0, 0.0, 6.0  # plot: centre x, units per sd, baseline y, height of one density unit
RX, RW, TOP = 3.5, 5.6, 3.4  # right-hand panel: centre x, width, top


def phi(z: float) -> float:
    return exp(-z * z / 2) / sqrt(2 * pi)


def big_phi(z: float) -> float:
    return 0.5 * (1 + erf(z / sqrt(2)))


def within(k: float) -> float:
    return big_phi(k) - big_phi(-k)


def decimal(x: float, places: int = 4) -> str:
    return f"{x:.{places}f}"


def m(tex: str, colour: object = IN, size: int = 36) -> tuple:
    return "$" + tex, size, colour


def t(text: str, colour: object = IN, size: int = 28) -> tuple:
    return text, size, colour


def make(item: tuple) -> mn.MathTex | mn.Text:
    text, size, colour = item
    shape = mn.MathTex if text[0] == "$" else mn.Text
    return shape(text.removeprefix("$"), color=colour, font_size=size)


def density(u: float, sd: float = 1.0, scale: float = 1.0) -> float:
    return Y0 + H * scale * phi(u / sd)


def px(u: float) -> float:
    return CX + u * SC


def bell(sd: float = 1.0, scale: float = 1.0, colour: object = IN) -> mn.VMobject:
    def point(u: float) -> np.ndarray:
        return np.array([px(u), density(u, sd, scale), 0])

    return mn.ParametricFunction(point, t_range=[-3.5, 3.5, 0.05], color=colour, stroke_width=4)


def shade(a: float, b: float, colour: object, opacity: float = 0.4, fit: tuple = (1.0, 1.0)) -> mn.Polygon:
    us = np.linspace(a, b, 40)
    points = [[px(a), Y0, 0], *[[px(u), density(u, *fit), 0] for u in us], [px(b), Y0, 0]]
    return mn.Polygon(*points, color=colour, fill_opacity=opacity, stroke_width=0)


def vline(u: float, colour: object, height: float = 2.8) -> mn.DashedLine:
    return mn.DashedLine([px(u), Y0, 0], [px(u), Y0 + height, 0], color=colour)


def words(text: str, x: float, y: float, colour: object = GH, size: int = 22) -> mn.Text:
    return make(t(text, colour, size)).move_to([x, y, 0])


def ticks(labels: list[str], us: list[float], y: float, colour: object = GH) -> mn.VGroup:
    return mn.VGroup(*(words(s, px(u), y, colour) for s, u in zip(labels, us, strict=True)))


def curve_overlays() -> dict[str, mn.VMobject]:
    marks = [(1.645, "1.645"), (1.96, "1.96"), (2.576, "2.576")]
    lines = [
        mn.VGroup(vline(z, LV, 1.8 - 0.4 * i), words(s, px(z), Y0 + 2.05 - 0.4 * i, LV))
        for i, (z, s) in enumerate(marks)
    ]
    zs = list(range(-3, 4))
    pay = [[px(z), Y0 + 0.75 * max(z, 0), 0] for z in (-3.5, 0, 3.2)]
    arrow = mn.DoubleArrow([px(0), Y0 + 0.6, 0], [px(1), Y0 + 0.6, 0], buff=0, color=PK, tip_length=0.15)
    return {
        "bell": mn.VGroup(mn.Line([px(-3.5), Y0, 0], [px(3.5), Y0, 0], color=GH), bell()),
        "dollars": ticks([str(MU + SIGMA * z) for z in zs], zs, Y0 - 0.35),
        "zrow": mn.VGroup(ticks([str(z) for z in zs], zs, Y0 - 0.8, PK), words("z", px(-3.7), Y0 - 0.8, PK)),
        "strike": mn.VGroup(vline(0, GH), words("strike $100", px(0), Y0 - 1.25, GH)),
        "payout": mn.VGroup(
            mn.VMobject(color=MT, stroke_width=5).set_points_as_corners(pay),
            words("payout", px(2.2), Y0 + 2.2, MT),
        ),
        "sd": mn.VGroup(arrow, words("sd $2", px(0.5), Y0 + 0.9, PK)),
        "right": shade(0, 3.5, MT, 0.35),
        "full": shade(-3.5, 3.5, LV, 0.25),
        "left": mn.VGroup(shade(-3.5, 0, PK, 0.3), words("put pays here", px(-2.5), Y0 + 0.8, PK)),
        "peak": mn.VGroup(mn.Dot([px(0), density(0), 0], color=PK), words("φ(0)", px(-0.6), density(0), PK)),
        "cdf": mn.VGroup(shade(-3.5, 1, LV, 0.2), vline(1, LV)),
        "band1": shade(-1, 1, MT, 0.4),
        "band2": shade(-2, 2, MT, 0.25),
        "band3": shade(-3, 3, MT, 0.15),
        "tails": mn.VGroup(shade(-3.5, -2, PK, 0.5), shade(2, 3.5, PK, 0.5)),
        "points": mn.VGroup(*lines),
    }


def sum_overlays() -> dict[str, mn.VMobject]:
    us = [-3, -2, -1, 0, 1, 2, 3]
    total_sd = FIVE_DAY_SD / 100  # in units of one day's sd
    return {
        "plaxis": mn.VGroup(
            mn.Line([px(-3.5), Y0, 0], [px(3.5), Y0, 0], color=GH),
            ticks([str(100 * u) for u in us], us, Y0 - 0.35),
        ),
        "day": mn.VGroup(bell(1, 1, MT), words("one day: sd 100", px(1.9), Y0 + 2.3, MT)),
        "total": mn.VGroup(
            bell(total_sd, 1 / total_sd, PK), words("five days: sd 223.6", px(-2.3), Y0 + 1.9, PK)
        ),
        "wrong": mn.VGroup(bell(5, 0.2, BAD), words("sd 500?", px(-2.4), Y0 + 0.9, BAD)),
        "cutoff": mn.VGroup(
            shade(-3.5, -3, PK, 0.6, (total_sd, 1 / total_sd)),
            vline(-3, IN, 1.0),
            words("-300", px(-3), Y0 - 0.8, IN),
        ),
    }


SHOW_TEXT = (  # the overlays on screen from each line on, until the next entry
    "0 bell dollars; 1 bell dollars strike; 2 bell dollars strike payout;"
    "5 bell dollars strike payout sd; 6 bell dollars strike payout right;"
    "7 bell dollars strike payout right zrow; 10 bell zrow; 11 bell zrow full; 12 bell zrow;"
    "13 bell zrow right; 16 bell zrow right peak; 21 bell zrow right left; 23 bell zrow cdf;"
    "24 bell zrow cdf band1; 25 bell zrow band1 band2 band3; 26 bell zrow tails; 27 bell zrow points;"
    "28 plaxis day; 31 plaxis day total; 32 plaxis day total wrong; 33 plaxis day total cutoff;"
    "35 bell dollars strike payout right zrow peak"
)
SHOW = {int(e.split()[0]): e.split()[1:] for e in SHOW_TEXT.split(";")}


D = decimal
INTEGRAL = m(r"E[\max(Z,0)] = \int_0^\infty z\,\varphi(z)\,dz", PK, 34)
TRICK = m(r"\varphi'(z) = -z\,\varphi(z)", MT, 38)
RULE = m(r"\frac{\sigma}{\sqrt{2\pi}} \approx 0.4\, S\, \sigma_{\text{vol}} \sqrt{T}", PK, 38)


def question_panels() -> list[list[tuple]]:
    return [
        [t("S is normal", PK, 34), m(r"\text{mean } 100,\ \text{sd } 2", IN, 34)],
        [t("at-the-money call", PK, 34), t("strike 100, ignore interest", GH)],
        [m(r"\text{payout} = \max(S - 100,\ 0)", PK, 34), t("worth = average payout", GH)],
        [t("1. shrink to one standard bell", IN), t("2. find the one integral", PK)],
        [t("normal = bell curve", IN), t("centre = mean = 100", MT)],
        [t("standard deviation: 2", PK), t("typical distance from the centre", GH)],
        [t("pays only above 100", PK), t("the right half of the bell", GH)],
        [m(r"Z = \frac{S - 100}{2}", PK, 44), t("standard deviations from the mean", GH)],
        [m(r"S = 100 + 2Z", PK, 44), t("Z: mean 0, sd 1", MT)],
        [m(r"\text{payout} = 2\max(Z,\ 0)", PK, 40), t("average of max(Z, 0)?", IN)],
    ]


def derivation_panels() -> list[list[tuple]]:
    peak = m(rf"\varphi(0) = \frac{{1}}{{\sqrt{{2\pi}}}} = {D(phi(0))}", PK, 36)
    c2 = D(2 * phi(0))
    return [
        [m(r"\varphi(z) = \frac{e^{-z^2/2}}{\sqrt{2\pi}}", PK, 42)],
        [m(r"\int_{-\infty}^{\infty}\varphi(z)\,dz = 1", IN, 36), t("polar-coordinates trick", GH, 24)],
        [m(r"E[g(Z)] = \int g(z)\,\varphi(z)\,dz", PK, 36), t("LOTUS, step 13", GH, 24)],
        [INTEGRAL],
        [INTEGRAL, TRICK],
        [INTEGRAL, TRICK, m(r"= \left[-\varphi(z)\right]_0^\infty = \varphi(0)", PK, 36)],
        [INTEGRAL, TRICK, peak],
        [m(rf"\text{{call}} = \sigma \times {D(phi(0))}", PK, 38), m(rf"\sigma = 2:\ {c2}", PK, 40)],
        [m(r"\sigma = S\,\sigma_{\text{vol}} \sqrt{T}", PK, 40), t("dollar sd at expiry", GH)],
        [RULE, t("the prep-site rule", GH)],
        [RULE, t("≈ Black-Scholes at the money, to first order", MT, 24)],
        [t("put: pays below the strike", IN), t("mirror image of the call", MT)],
        [
            m(r"\text{straddle} = \text{call} + \text{put}", IN, 34),
            m(r"\frac{2\sigma}{\sqrt{2\pi}} \approx 0.8\,\sigma", PK, 44),
        ],
    ]


def values_panels() -> list[list[tuple]]:
    return [
        [m(r"\Phi(z) = P(Z \le z)", PK, 44), t("the values to know", GH)],
        [
            m(rf"\Phi(1) = {D(big_phi(1))}", PK, 44),
            m(rf"P(|Z| \le 1) = 2\Phi(1) - 1 \approx {D(100 * within(1), 0)}\%", IN, 32),
        ],
        [
            m(rf"P(|Z| \le 2) \approx {D(100 * within(2), 0)}\%", IN, 34),
            m(rf"P(|Z| \le 3) \approx {D(100 * within(3), 1)}\%", IN, 34),
            t("68-95-99.7", GH),
        ],
        [m(rf"P(|Z| > 2) = {D(1 - within(2))}", PK, 40), m(r"\approx \frac{1}{22}", MT, 40)],
        [t("one-sided points", GH), m(r"5\%:\ 1.645", PK), m(r"2.5\%:\ 1.96", PK), m(r"0.5\%:\ 2.576", PK)],
    ]


def sum_panels() -> list[list[tuple]]:
    sd5, z5 = FIVE_DAY_SD, -300 / FIVE_DAY_SD
    return [
        [t("daily P&L", GH), m(r"N(0,\ 100^2)\ \text{each day}", IN, 34)],
        [m(r"N(0,\ 100^2)\ \text{each day}", IN, 34), m(r"P(\text{total} < -300)\,?", PK, 38)],
        [t("independent normals add", PK), t("means add · variances add", MT), t("variance = sd²", GH)],
        [m(r"5 \times 100^2", IN, 36), m(rf"\text{{sd}} = 100\sqrt{{5}} = {D(sd5, 1)}", PK, 38)],
        [m(r"\text{not } 5 \times 100 = 500", BAD, 36), m(r"\text{spread} \sim \sqrt{n}", PK, 40)],
        [
            m(rf"z = \frac{{-300}}{{{D(sd5, 1)}}} = {D(z5, 3)}", IN, 34),
            m(rf"\Phi(z) = {D(big_phi(z5))}", PK, 40),
        ],
        [t("sums of normals: proof in ch. 8"), t("sums of other draws: ch. 10", GH)],
    ]


def answer_panels() -> list[list[tuple]]:
    return [
        [
            m(r"\text{payout} = 2\max(Z,0)", IN, 34),
            m(rf"\frac{{2}}{{\sqrt{{2\pi}}}} = {D(2 * phi(0))}", PK, 44),
            t("80 cents ≈ 0.4 σ", GH),
        ],
        [t("say it:", GH), t("σ × max(Z, 0)", IN), m(r"\varphi(0) \approx 0.4", PK, 40)],
        [m(r"0.4\, S\, \sigma_{\text{vol}} \sqrt{T}", PK, 44), t("80 cents", MT)],
    ]


def panels() -> list[list[tuple]]:
    return [*question_panels(), *derivation_panels(), *values_panels(), *sum_panels(), *answer_panels()]


CARDS = [
    m(rf"S = 100 + \sigma Z,\ \Phi(1) = {decimal(big_phi(1))},\ 68 \cdot 95 \cdot 99.7\%", PK, 36),
    m(r"1.645 \cdot 1.96 \cdot 2.576\ \ (5\%,\ 2.5\%,\ 0.5\%)", MT, 34),
    m(r"E[\max(Z,0)] = \varphi(0) = \frac{1}{\sqrt{2\pi}},\ z\varphi(z) = -\varphi'(z)", PK, 34),
    m(r"\text{call}\approx0.4\sigma,\ \text{straddle}\approx0.8\sigma", IN, 34),
    t("independent normals: means and variances add; spread grows like √n", IN, 28),
    t("page: variants, problems · drill: continuous random variables", GH, 26),
]


class NormalDistribution(LessonScene):
    def construct(self) -> None:
        self.shapes = {**curve_overlays(), **sum_overlays()}
        self.add(mn.Text("The normal, standardised", font_size=30, color=GH).to_corner(mn.UL))
        self.on: tuple[str, ...] = ()
        self.items: dict[tuple, mn.Mobject] = {}
        for i, items in enumerate(panels()):
            self.step(i, items)
        self.recap()

    def step(self, i: int, items: list[tuple]) -> None:
        now = SHOW.get(i, self.on)
        gone = [mn.FadeOut(self.shapes[n]) for n in self.on if n not in now]
        came = [mn.FadeIn(self.shapes[n]) for n in now if n not in self.on]
        keys = {(slot, item[0]): (slot, item) for slot, item in enumerate(items)}
        gone += [mn.FadeOut(self.items.pop(k)) for k in list(self.items) if k not in keys]
        for key, (slot, item) in keys.items():
            if key not in self.items:
                mob = make(item)
                mob.scale_to_fit_width(min(mob.width, RW))
                self.items[key] = mob.move_to([RX, TOP - 0.5 - slot * 1.05, 0])
                came.append(mn.FadeIn(self.items[key]))
        self.on = now
        plan = [*gone, *came]
        if len(gone) > 4:  # a clear-out: fade the old picture first, then bring in the new
            plan = [mn.Succession(mn.AnimationGroup(*gone, run_time=0.3), mn.AnimationGroup(*came))]
        words_in_line = len(LINES[i].split())
        hold = 0.9 if words_in_line >= 28 else 0.4 if words_in_line >= 22 else 0.0
        self.say(*plan, hold=hold + (0.5 if LINES[i].startswith("Within two") else 0.0))

    def recap(self) -> None:
        cards = mn.VGroup(*(make(x) for x in CARDS)).arrange(mn.DOWN, buff=0.35).move_to([0, 0.2, 0])
        shown = [self.shapes[n] for n in self.on] + list(self.items.values())
        self.say(mn.Succession(mn.FadeOut(*shown, run_time=0.3), mn.FadeIn(cards[0])), hold=0.4)
        for card in cards[1:]:
            self.say(mn.FadeIn(card), hold=0.4 if card is cards[-1] else 0.0)
        self.wait(1)
