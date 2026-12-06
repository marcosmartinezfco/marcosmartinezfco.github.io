"""Step 5, Expected value: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UP,
    Axes,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    MathTex,
    Rectangle,
    Text,
    Triangle,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, LessonScene

SEED = 2026
PLAYS = 2000
SHOWN_PLAYS = 40  # single plays drawn one by one
FIRST_SHOWN = 10  # the running average is drawn once it fits the axes
STAKE = 4
FACES = range(1, 7)
UNIT = 1.3  # screen distance between neighbouring faces
BASE = -0.6  # screen height of the number line


def fair_die() -> dict[int, Fraction]:
    return {f: Fraction(1, 6) for f in FACES}


def loaded_die() -> dict[int, Fraction]:
    """A six half the time; the other faces share the remaining half."""
    return {f: Fraction(1, 2) if f == 6 else Fraction(1, 10) for f in FACES}


def expected_value(weights: dict[int, Fraction]) -> Fraction:
    return sum(x * p for x, p in weights.items())


def expected_profit(stake: int = STAKE) -> Fraction:
    return expected_value(fair_die()) - stake


def payouts(plays: int = PLAYS, seed: int = SEED) -> np.ndarray:
    return np.random.default_rng(seed).integers(1, 7, size=plays)


def running_average(plays: int = PLAYS, seed: int = SEED) -> np.ndarray:
    return np.cumsum(payouts(plays, seed)) / np.arange(1, plays + 1)


def screen_x(value: float) -> float:
    return (value - 3.5) * UNIT


def weight_bars(weights: dict[int, Fraction]) -> VGroup:
    """One bar per face, as tall as its chance, standing on the number line."""
    bars = VGroup()
    for face, p in weights.items():
        bar = Rectangle(width=0.8, height=float(p) * 5, stroke_width=0)
        bar.set_fill(MINT, 0.85).move_to([screen_x(face), BASE, 0], aligned_edge=DOWN)
        bars.add(bar)
    return bars


def number_line() -> VGroup:
    line = Rectangle(width=8.4, height=0.03, stroke_width=0).set_fill(GHOST, 1).move_to([0, BASE, 0])
    labels = (Text(str(f), font_size=26, color=GHOST).move_to([screen_x(f), BASE - 0.75, 0]) for f in FACES)
    return VGroup(line, *labels)


def fulcrum(value: float) -> Triangle:
    tip = Triangle(stroke_width=0).scale(0.25).set_fill(PEACH, 1)
    return tip.move_to([screen_x(value), BASE - 0.15, 0], aligned_edge=UP)


def money(value: float) -> str:
    return f"{value:g}"


class ExpectedValue(LessonScene):
    def construct(self) -> None:
        self.add(Text("Expected value", font_size=30, color=GHOST).to_corner(UL))
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.back_to_the_question()
        self.recap()

    def question(self) -> None:
        offer = Text(
            "Pay £4.\nRoll a die.\nKeep the pounds shown.", font_size=44, color=INK, line_spacing=1.2
        )
        worth = Text("Worth playing?", font_size=44, color=PEACH).next_to(offer, DOWN, 0.6)
        self.say(Write(offer), run_time=2)
        self.say(FadeIn(worth))
        self.say(Indicate(offer, color=PEACH))
        self.say()
        self.asked = VGroup(offer, worth)

    def intuition(self) -> None:
        self.line = number_line()
        self.bars = weight_bars(fair_die())
        self.say(FadeOut(self.asked), Create(self.line))
        self.say(FadeIn(self.bars))
        self.tip = fulcrum(1)
        self.say(FadeIn(self.tip))
        self.mean = Text(f"{money(float(expected_value(fair_die())))}", font_size=36, color=PEACH)
        self.mean.move_to([0, BASE - 1.3, 0])
        self.say(self.tip.animate.move_to([0, BASE - 0.15, 0], aligned_edge=UP), Write(self.mean))

    def derivation(self) -> None:
        self.say(Indicate(self.bars, color=PEACH))
        terms = MathTex(
            r"1\cdot\tfrac16+2\cdot\tfrac16+\dots+6\cdot\tfrac16", r"=\tfrac{21}{6}=3.5", color=INK
        )
        terms.move_to([0, 2.7, 0])
        self.say(FadeOut(self.mean), Write(terms[0]))
        self.say(Write(terms[1]))
        rule = MathTex(r"E[X]=\sum_x x\,P(X=x)", color=PEACH).next_to(terms, DOWN, 0.4)
        self.say(Write(rule))
        loaded = loaded_die()
        shifted = float(expected_value(loaded))
        new_terms = MathTex(r"6\cdot\tfrac12+(1+2+3+4+5)\cdot\tfrac1{10}=4.5", color=INK).move_to([0, 2.7, 0])
        self.say(self.bars.animate.become(weight_bars(loaded)), FadeOut(terms, rule), run_time=2)
        self.say(
            self.tip.animate.move_to([screen_x(shifted), BASE - 0.15, 0], aligned_edge=UP), FadeIn(new_terms)
        )
        self.say(
            self.bars.animate.become(weight_bars(fair_die())),
            self.tip.animate.move_to([0, BASE - 0.15, 0], aligned_edge=UP),
            FadeOut(new_terms),
            run_time=2,
        )

    def demonstration(self) -> None:
        early = Axes(
            x_range=[0, SHOWN_PLAYS, 10],
            y_range=[0, 6.5, 1],
            x_length=10,
            y_length=4,
            axis_config={"color": GHOST, "include_numbers": True, "font_size": 24},
        ).shift(DOWN * 0.2)
        title = Text("payout of each play", font_size=24, color=GHOST).next_to(early, UP, 0.2)
        early_x = early.get_x_axis_label(Text("play", font_size=24, color=GHOST), edge=DOWN, direction=DOWN)
        plays = payouts()[:SHOWN_PLAYS]
        dots = VGroup(*(Dot(early.c2p(i + 1, p), radius=0.07, color=LAVENDER) for i, p in enumerate(plays)))
        self.say(
            FadeOut(self.line, self.bars, self.tip),
            Create(early),
            FadeIn(title, early_x),
            LaggedStart(*(FadeIn(d) for d in dots), lag_ratio=0.05),
            run_time=4,
        )
        self.say(Indicate(dots, color=INK))
        axes = Axes(
            x_range=[0, PLAYS, 500],
            y_range=[0, 6.5, 1],
            x_length=10,
            y_length=4,
            axis_config={"color": GHOST, "include_numbers": True, "font_size": 24},
        ).shift(DOWN * 0.2)
        title2 = Text("average payout so far", font_size=24, color=GHOST).next_to(axes, UP, 0.2)
        x_label = axes.get_x_axis_label(Text("plays", font_size=24, color=GHOST), edge=DOWN, direction=DOWN)
        mean = float(expected_value(fair_die()))
        guide = DashedLine(axes.c2p(0, mean), axes.c2p(PLAYS, mean), color=MINT)
        guide_label = Text(f"average payout {money(mean)}", font_size=24, color=MINT)
        guide_label.move_to(axes.c2p(PLAYS * 0.5, mean - 0.9))
        shown = np.arange(FIRST_SHOWN, PLAYS + 1)
        path = axes.plot_line_graph(
            shown, running_average()[FIRST_SHOWN - 1 :], add_vertex_dots=False, line_color=PEACH
        )
        self.say(
            FadeOut(early, dots, title, early_x),
            Create(axes),
            FadeIn(title2, x_label, guide_label),
            Create(guide),
            Create(path),
            run_time=4,
        )
        stake = DashedLine(axes.c2p(0, STAKE), axes.c2p(PLAYS, STAKE), color=LAVENDER)
        stake_label = Text("stake £4", font_size=24, color=LAVENDER).next_to(stake, UP, 0.1, RIGHT)
        self.say(Create(stake), FadeIn(stake_label))
        gap = Rectangle(width=0.3, height=axes.c2p(0, STAKE)[1] - axes.c2p(0, mean)[1], stroke_width=0)
        gap.set_fill(PEACH, 0.9).move_to(axes.c2p(PLAYS * 0.9, mean), aligned_edge=DOWN)
        self.say(FadeIn(gap))
        self.shown = VGroup(axes, x_label, title2, guide, guide_label, path, stake, stake_label, gap)

    def back_to_the_question(self) -> None:
        payout = float(expected_value(fair_die()))
        fee = float(STAKE)
        pay_bar = self.hbar(payout, MINT, 1.0)
        stake_bar = self.hbar(fee, PEACH, -0.2)
        pay_label = Text(f"average payout  £{money(payout)}", font_size=28, color=MINT).next_to(
            pay_bar, UP, 0.2, LEFT
        )
        fee_label = Text(f"stake  £{money(fee)}", font_size=28, color=PEACH).next_to(
            stake_bar, DOWN, 0.2, LEFT
        )
        self.say(FadeOut(self.shown), FadeIn(pay_bar), FadeIn(pay_label))
        profit = float(expected_profit())
        sub = MathTex(rf"{money(payout)} - {money(fee)}", color=INK).move_to([0, 2.7, 0])
        self.say(FadeIn(stake_bar), FadeIn(fee_label), Write(sub))
        result = MathTex(rf"{money(payout)} - {money(fee)} = {money(profit)}", color=PEACH).move_to(sub)
        self.say(Indicate(stake_bar, color=INK), FadeOut(sub), Write(result))
        fair = self.hbar(payout, PEACH, -0.2)
        fair_label = Text(f"fair price  £{money(payout)}", font_size=28, color=PEACH).next_to(
            fair, DOWN, 0.2, LEFT
        )
        zero = MathTex(rf"{money(payout)} - {money(payout)} = 0", color=PEACH).move_to(sub)
        self.say(
            stake_bar.animate.become(fair), fee_label.animate.become(fair_label), FadeOut(result), Write(zero)
        )
        self.finale = VGroup(pay_bar, pay_label, stake_bar, fee_label, zero)

    def hbar(self, value: float, colour: object, y: float) -> Rectangle:
        bar = Rectangle(width=value * 1.6, height=0.7, stroke_width=0).set_fill(colour, 0.85)
        return bar.move_to([-3.5, y, 0], aligned_edge=LEFT)

    def recap(self) -> None:
        points = [
            "Expected value: each outcome times its chance, added up.",
            "It need not be a value the game can produce.",
            "Expected profit = expected payout − stake. Fair: zero.",
            "Say the expected value first, then the spread.",
        ]
        rows = VGroup(*(Text(p, font_size=32, color=INK) for p in points)).arrange(DOWN, aligned_edge=LEFT)
        rows.shift(UP * 0.5)
        more = Text(
            "Page: the loaded die, the running average · Notebook: the exercises", font_size=26, color=PEACH
        )
        more.next_to(rows, DOWN, 0.8)
        self.say(FadeOut(self.finale), FadeIn(rows[0]))
        for row in rows[1:]:
            self.say(FadeIn(row))
        self.say(FadeIn(more))
