"""Step 7, Indicators and linearity: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction

import numpy as np
from manim import (
    DOWN,
    LEFT,
    UL,
    UP,
    Brace,
    Circle,
    Create,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    MathTex,
    Rectangle,
    ReplacementTransform,
    Text,
    Triangle,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene

SEED = 2026
HATS = 100
SHUFFLES = 5000
SMALL, LARGE = 3, 50  # the two hat counts simulated
FACES = 6
SIDE = 10  # the hundred people are drawn as a 10 x 10 grid
PANEL = 3.6  # centre of the right-hand panel


def expected_matches(n: int) -> Fraction:
    """Sum of n indicators, each on with chance 1/n."""
    return sum((Fraction(1, n) for _ in range(n)), Fraction(0))


def matches(n: int, shuffles: int = SHUFFLES, seed: int = SEED) -> np.ndarray:
    """People who get their own hat, in each of `shuffles` random hand-backs of n hats."""
    rng = np.random.default_rng(seed)
    return np.array([int((rng.permutation(n) == np.arange(n)).sum()) for _ in range(shuffles)])


def one_shuffle(n: int = HATS, seed: int = SEED) -> list[int]:
    """The people (0-based) who got their own hat in a single hand-back."""
    return [int(i) for i in np.flatnonzero(np.random.default_rng(seed).permutation(n) == np.arange(n))]


def shares(counts: np.ndarray, top: int = 6) -> dict[int, float]:
    return {k: float(np.mean(counts == k)) for k in range(top + 1)}


def coupon_stages(faces: int = FACES) -> list[Fraction]:
    """Rolls to wait, on average, at each stage: the k-th new face has chance (faces - k) / faces."""
    return [Fraction(faces, faces - k) for k in range(faces)]


def coupon_total(faces: int = FACES) -> Fraction:
    return sum(coupon_stages(faces), Fraction(0))


def grid() -> VGroup:
    dots = VGroup(*(Circle(radius=0.17, stroke_color=GHOST, stroke_width=2) for _ in range(HATS)))
    return dots.arrange_in_grid(SIDE, SIDE, buff=0.12).move_to([-3.6, 0.1, 0])


def histogram(freq: dict[int, float], title: str, centre: float) -> VGroup:
    """Bars for the share of shuffles with k matches, k = 0..6, standing on y = BASE."""
    body, nums = VGroup(), VGroup()
    for k, p in freq.items():
        bar = Rectangle(width=0.5, height=max(p, 0.004) * 5, stroke_width=0).set_fill(PEACH, 0.85)
        bar.move_to([centre + (k - 3) * 0.7, -1.0, 0], aligned_edge=DOWN)
        body.add(bar)
        nums.add(Text(str(k), font_size=24, color=GHOST).next_to(bar, DOWN, 0.15))
    name = Text(title, font_size=28, color=INK).move_to([centre, 2.0, 0])
    return VGroup(body, nums, name)


def pointer(x: float) -> Triangle:
    return Triangle(stroke_width=0).scale(0.2).set_fill(MINT, 1).move_to([x, -1.9, 0], aligned_edge=UP)


class Indicators(LessonScene):
    def construct(self) -> None:
        self.add(Text("Indicators and linearity", font_size=30, color=GHOST).to_corner(UL))
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.back_to_the_question()
        self.recap()

    def question(self) -> None:
        ask = Text(
            "100 hats, shuffled.\nAverage number of\npeople with their own hat?", font_size=42, color=INK
        )
        ask.shift(UP * 0.6)
        hard = Text("count every shuffle?", font_size=36, color=GHOST).move_to([0, -1.8, 0])
        pieces = Text("yes / no pieces", font_size=36, color=PEACH).move_to([0, -1.8, 0])
        self.say(Write(ask), run_time=2)
        self.say(Indicate(ask, color=PEACH))
        self.say(FadeIn(hard))
        self.say(FadeOut(hard), FadeIn(pieces))
        self.asked = VGroup(ask, pieces)

    def intuition(self) -> None:
        self.dots = grid()
        self.say(FadeOut(self.asked), Create(self.dots), run_time=2)
        lit = [self.dots[i] for i in one_shuffle()]
        count = Text(f"lights on: {len(lit)}", font_size=30, color=PEACH).move_to([PANEL, 1.5, 0])
        self.say(*(d.animate.set_fill(PEACH, 0.9) for d in lit), FadeIn(count))
        probe = self.dots[0]
        self.say(
            *(d.animate.set_fill(opacity=0) for d in lit),
            probe.animate.set_stroke(MINT, 6),
            FadeOut(count),
        )
        chance = MathTex(r"P(\text{on})=\tfrac1{100}", color=INK).move_to([PANEL, 1.5, 0])
        avg = MathTex(r"E[I]=\tfrac1{100}", color=PEACH).next_to(chance, DOWN, 0.5)
        self.say(Write(chance), Write(avg), *(d.animate.set_fill(PEACH, 0.2) for d in self.dots))
        self.panel = VGroup(chance, avg)

    def derivation(self) -> None:
        define = MathTex(r"I=1\text{ or }0", color=INK).move_to([PANEL, 2.5, 0])
        self.say(FadeOut(self.panel), Write(define))
        mean = MathTex(r"E[I]=1\cdot P+0\cdot(1-P)=P", color=PEACH, font_size=38).move_to([PANEL, 1.5, 0])
        self.say(Write(mean))
        rule = MathTex(r"E[X]=E[I_1]+\dots+E[I_n]", color=MINT, font_size=38).move_to([PANEL, 0.5, 0])
        self.say(Write(rule))
        self.say(Indicate(rule, color=PEACH))
        forced = Text("99 on ⇒ the 100th is on", font_size=28, color=LAVENDER).move_to([PANEL, -0.8, 0])
        self.say(
            LaggedStart(*(d.animate.set_fill(LAVENDER, 0.9) for d in self.dots), lag_ratio=0.02),
            FadeIn(forced),
            run_time=3,
        )
        slices = VGroup(
            *(Rectangle(width=0.05, height=0.5, stroke_color=PEACH, stroke_width=1) for _ in range(HATS))
        )
        slices.arrange(buff=0).set_fill(PEACH, 0.9).move_to([PANEL, -0.8, 0])
        one = Text("= one full light", font_size=28, color=PEACH).next_to(slices, DOWN, 0.2)
        self.say(
            LaggedStart(*(FadeIn(s) for s in slices), lag_ratio=0.02),
            FadeIn(one),
            FadeOut(forced),
            *(d.animate.set_fill(PEACH, 0.2) for d in self.dots),
            run_time=3,
        )
        general = MathTex(r"n\cdot\tfrac1n=1", color=INK).move_to([PANEL, -2.6, 0])
        self.say(Write(general))
        self.shown = VGroup(self.dots, define, mean, rule, slices, one, general)

    def demonstration(self) -> None:
        few, many = matches(SMALL), matches(LARGE)
        small = histogram(shares(few), f"{SMALL} hats", -3.5)
        large = histogram(shares(many), f"{LARGE} hats", 3.5)
        mean_s, mean_l = few.mean(), many.mean()
        notes = [
            Text(f"average {m:.2f}", font_size=28, color=MINT).move_to([x, -2.7, 0])
            for m, x in ((mean_s, -3.5), (mean_l, 3.5))
        ]
        tips = [pointer(-3.5 + (mean_s - 3) * 0.7), pointer(3.5 + (mean_l - 3) * 0.7)]
        self.say(FadeOut(self.shown), FadeIn(small))
        self.say(
            Indicate(small[0][2], color=INK, scale_factor=1.3),
            Indicate(small[0][0], color=INK, scale_factor=1.1),
        )
        self.say(FadeIn(tips[0]), FadeIn(notes[0]))
        self.say(FadeIn(large), FadeIn(tips[1]), FadeIn(notes[1]))
        self.say(Indicate(notes[0], color=PEACH), Indicate(notes[1], color=PEACH))
        self.shown = VGroup(small, large, *tips, *notes)

    def back_to_the_question(self) -> None:
        hats = MathTex(
            rf"{HATS}\cdot\tfrac1{{{HATS}}}={int(expected_matches(HATS))}", color=PEACH, font_size=60
        )
        hats.move_to([0, 0.3, 0])
        self.say(FadeOut(self.shown), Write(hats))
        ask = Text("rolls until every face has shown?", font_size=40, color=INK).move_to([0, 2.6, 0])
        self.say(FadeOut(hats), FadeIn(ask))
        stages = coupon_stages()
        blocks = VGroup(*(Rectangle(width=float(s) * 0.7, height=0.8, stroke_color=PLATE) for s in stages))
        blocks.arrange(buff=0.04).move_to([0, -0.4, 0])
        numbers = VGroup(*(Text(f"k={i}", font_size=18, color=INK).move_to(b) for i, b in enumerate(blocks)))
        self.say(Create(blocks), FadeIn(numbers))
        chance = MathTex(
            r"k\text{ faces seen}\ \Rightarrow\ \text{new face with chance }\tfrac{6-k}{6}",
            color=MINT,
            font_size=36,
        ).move_to([0, 1.5, 0])
        rule = MathTex(
            r"k\text{ faces seen}\ \Rightarrow\ \tfrac{6}{6-k}\text{ rolls}", color=MINT, font_size=36
        ).move_to([0, 1.5, 0])
        self.say(Write(chance), FadeOut(ask))
        self.say(ReplacementTransform(chance, rule))
        self.say(*self.fill(blocks))
        self.say(*self.add_up(blocks))
        self.finale = VGroup(blocks, numbers, rule)

    def fill(self, blocks: VGroup) -> list:
        fractions = VGroup(
            *(
                MathTex(f"{float(stage):g}", color=INK, font_size=40).next_to(b, UP, 0.15)
                for stage, b in zip(coupon_stages(), blocks, strict=True)
            )
        )
        self.fractions = fractions
        fills = [b.animate.set_fill(PEACH if k == FACES - 1 else MINT, 0.3) for k, b in enumerate(blocks)]
        return [*fills, FadeIn(fractions)]

    def add_up(self, blocks: VGroup) -> list:
        brace = Brace(blocks, DOWN, color=PEACH)
        total = MathTex(rf"={float(coupon_total()):.1f}\text{{ rolls}}", color=PEACH, font_size=44).next_to(
            brace, DOWN, 0.2
        )
        self.finale_extra = VGroup(brace, total, self.fractions)
        return [Create(brace), Write(total)]

    def recap(self) -> None:
        points = [
            "An indicator is 1 or 0; E[I] is the chance of its event.",
            "Linearity: E of a sum is the sum of the E's, dependent or not.",
            "Hats: expected matches = 1, for any number of hats.",
            "Coupon collector: all six faces take 14.7 rolls.",
        ]
        rows = VGroup(*(Text(p, font_size=32, color=INK) for p in points)).arrange(DOWN, aligned_edge=LEFT)
        rows.shift(UP * 0.5)
        more = Text("Page: the hats plot · Notebook: the exercises", font_size=28, color=PEACH)
        more.next_to(rows, DOWN, 0.8)
        self.say(FadeOut(self.finale, self.finale_extra), FadeIn(rows[0]))
        for row in rows[1:]:
            self.say(FadeIn(row))
        self.say(FadeIn(more))
