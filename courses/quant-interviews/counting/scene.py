"""Step 3, Counting: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from itertools import combinations, permutations
from math import comb, prod

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UP,
    Circle,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    Line,
    MathTex,
    Rectangle,
    RoundedRectangle,
    Succession,
    Text,
    Transform,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PINK, LessonScene

RUNNERS = "ABCDE"
MEDALS = 3
DECK, HAND = 52, 5
SUITS = (MINT, PEACH, LAVENDER, PINK)
LEFT_COLUMN = LEFT * 4.9
FLAT_AT = RIGHT * 2.4 + UP * 0.4
GROUPED_AT = RIGHT * 2.4 + UP * 1.4


def podiums(n: int = len(RUNNERS), k: int = MEDALS) -> list[tuple[str, ...]]:
    return list(permutations(RUNNERS[:n], k))


def teams(n: int = len(RUNNERS), k: int = MEDALS) -> list[tuple[str, ...]]:
    return list(combinations(RUNNERS[:n], k))


def arrangements(k: int, n: int) -> list[str]:
    """Every row of k stars (S) and n - 1 bars (B): the ways to share k identical items among n."""
    return [
        "".join("S" if i in at else "B" for i in range(k + n - 1)) for at in combinations(range(k + n - 1), k)
    ]


def shares(row: str) -> list[int]:
    return [len(part) for part in row.split("B")]


def sharing_count(k: int, n: int) -> int:
    return comb(k + n - 1, k)


def full_house_steps() -> list[int]:
    """Rank of the three, its suits, rank of the pair, its suits."""
    return [13, comb(4, 3), 12, comb(4, 2)]


def full_houses() -> int:
    return prod(full_house_steps())


def hands() -> int:
    return comb(DECK, HAND)


def full_house_chance() -> Fraction:
    return Fraction(full_houses(), hands())


def flat_spot(index: int) -> np.ndarray:
    return FLAT_AT + RIGHT * 0.75 * (index % 10 - 4.5) + DOWN * 0.42 * (index // 10 - 2.5)


def grouped_spot(podium: tuple[str, ...]) -> np.ndarray:
    team = tuple(sorted(podium))
    order = list(permutations(team)).index(podium)
    return GROUPED_AT + RIGHT * 0.8 * (order - 2.5) + DOWN * 0.38 * teams().index(team)


def chip(podium: tuple[str, ...], index: int) -> Text:
    return Text("".join(podium), font_size=20, color=INK).move_to(flat_spot(index))


def hand_of_cards() -> VGroup:
    """Three cards of one rank and two of another."""
    cards = VGroup()
    for rank, colour in zip("KKK77", (PEACH,) * 3 + (MINT,) * 2, strict=True):
        card = RoundedRectangle(width=0.9, height=1.3, corner_radius=0.1, color=colour, stroke_width=3)
        cards.add(VGroup(card, Text(rank, font_size=34, color=colour)))
    return cards.arrange(RIGHT, buff=0.25)


def star_row(row: str) -> VGroup:
    """Stars as dots and bars as short lines, with each person's share underneath."""
    bar = Line(UP * 0.3, DOWN * 0.3, color=GHOST, stroke_width=4)
    symbols = VGroup(*(Dot(radius=0.14, color=PEACH) if s == "S" else bar.copy() for s in row))
    symbols.arrange(RIGHT, buff=0.35)
    note = Text(" ".join(str(s) for s in shares(row)), font_size=28, color=INK).next_to(symbols, DOWN, 0.4)
    return VGroup(symbols, note)


def digits(value: int) -> str:
    return f"{value:,}".replace(",", "{,}")


class Counting(LessonScene):
    def construct(self) -> None:
        self.add(Text("Counting", font_size=30, color=GHOST).to_corner(UL))
        self.work = VGroup()
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.back_to_question()
        self.recap()

    def keep(self, *mobs: object) -> tuple[object, ...]:
        self.work.add(*mobs)
        return mobs

    def clear(self) -> FadeOut:
        gone = FadeOut(*self.work)
        self.work = VGroup()
        return gone

    def question(self) -> None:
        text = Text("How many 5-card hands\nare a full house?", font_size=44, color=INK, line_spacing=1.2)
        text.move_to(UP * 1.8)
        cards = hand_of_cards().move_to(DOWN * 0.7)
        total = MathTex(rf"\binom{{52}}{{5}} = {digits(hands())}", color=PEACH, font_size=44)
        total.move_to(DOWN * 2.8)
        runners = VGroup(
            *(VGroup(Circle(0.28, color=GHOST), Text(r, font_size=24, color=INK)) for r in RUNNERS)
        ).arrange(RIGHT, buff=0.5)
        self.runners = runners.move_to(UP * 0.6)
        self.keep(text, cards, total)
        self.say(Write(text), run_time=2)
        self.say(FadeIn(cards))
        self.say(Write(total))
        self.say(Indicate(total, color=INK), FadeOut(text, cards), FadeIn(runners))

    def intuition(self) -> None:
        runners = self.runners
        product = MathTex(r"5 \times 4 \times 3", r"= 60", color=PEACH, font_size=38)
        product.move_to(LEFT_COLUMN + UP * 1.6)
        self.say(self.clear(), runners.animate.move_to(RIGHT * 2.4 + UP * 2.8), Write(product[0]))
        chips = VGroup(*(chip(p, i) for i, p in enumerate(podiums())))
        self.keep(runners, product, chips)
        self.say(FadeIn(chips), FadeIn(product[1]), run_time=2)
        order = Text("order ignored:\na team", font_size=28, color=MINT).move_to(LEFT_COLUMN + UP * 0.3)
        self.keep(order)
        self.say(FadeIn(order))
        same = [c for c, p in zip(chips, podiums(), strict=True) if set(p) == set("ABC")]
        self.say(*(c.animate.set_color(PEACH) for c in same), run_time=1.5)
        moves = [
            c.animate.move_to(grouped_spot(p)).set_color(self.team_colour(p))
            for c, p in zip(chips, podiums(), strict=True)
        ]
        self.say(LaggedStart(*moves, lag_ratio=0.02), run_time=4)
        six = MathTex(r"3! = 6", color=MINT, font_size=38).move_to(LEFT_COLUMN + DOWN * 0.8)
        ten = MathTex(rf"\frac{{60}}{{6}} = {len(teams())}", color=PEACH, font_size=44)
        self.keep(six, ten.move_to(LEFT_COLUMN + DOWN * 2.0))
        self.say(FadeIn(six), Write(ten))

    def team_colour(self, podium: tuple[str, ...]) -> object:
        index = teams().index(tuple(sorted(podium)))
        return PEACH if index == 0 else (GHOST if index % 2 else INK)

    def derivation(self) -> None:
        perm = MathTex(
            r"P(n, k) = n(n-1)\cdots(n-k+1)", r"= \frac{n!}{(n-k)!}", color=INK, font_size=42
        ).move_to(RIGHT * 1.0 + UP * 1.6)
        self.say(self.clear(), Write(perm[0]))
        self.say(Write(perm[1]))
        choose = MathTex(r"\binom{n}{k} = \frac{n!}{", r"k!", r"\,(n-k)!}", color=INK, font_size=42).move_to(
            RIGHT * 1.0 + UP * 0.2
        )
        example = MathTex(rf"\binom{{5}}{{3}} = \frac{{60}}{{6}} = {comb(5, 3)}", color=PEACH, font_size=42)
        example.move_to(RIGHT * 1.0 + DOWN * 1.4)
        self.keep(perm, choose, example)
        self.say(Write(choose), FadeIn(example))
        self.stars_and_bars()
        order = (
            VGroup(
                Text("order matters: permutations", font_size=32, color=PEACH),
                Text("order does not: combinations", font_size=32, color=MINT),
            )
            .arrange(DOWN, aligned_edge=LEFT)
            .move_to(RIGHT * 1.0 + DOWN * 2.9)
        )
        self.keep(order)
        self.say(FadeIn(order))

    def stars_and_bars(self) -> None:
        third = Text("third tool: stars and bars", font_size=36, color=MINT).move_to(RIGHT * 1.0 + UP * 3.0)
        self.say(self.clear(), FadeIn(third))
        coins = VGroup(*(Dot(radius=0.18, color=PEACH) for _ in range(3))).arrange(RIGHT, buff=0.4)
        people = Text("3 coins, 5 people", font_size=34, color=INK)
        VGroup(coins, people).arrange(DOWN, buff=0.3).move_to(RIGHT * 1.0 + UP * 1.6)
        rows = arrangements(3, 5)
        row = star_row(rows[3]).move_to(RIGHT * 1.0 + DOWN * 0.1)
        self.say(FadeIn(coins, people, row))
        other, last = star_row(rows[20]).move_to(row), star_row(rows[30]).move_to(row)
        self.say(Succession(Transform(row, other), Transform(row, last)), run_time=2)
        total = MathTex(rf"\binom{{7}}{{3}} = {sharing_count(3, 5)}", color=PEACH, font_size=46)
        total.move_to(RIGHT * 1.0 + DOWN * 1.5)
        self.keep(third, coins, people, row, total)
        self.say(Write(total))

    def demonstration(self) -> None:
        ranks = (
            VGroup(*(Rectangle(width=0.5, height=0.5, color=GHOST, stroke_width=3) for _ in range(13)))
            .arrange(RIGHT, buff=0.1)
            .move_to(RIGHT * 2.5 + UP * 2.0)
        )
        suits_a, suits_b = self.suit_row(UP * 0.7, (0, 1, 2)), self.suit_row(DOWN * 0.6, (1, 3))
        formula = MathTex(
            "13", r"\times 4", r"\times 12", r"\times 6", "=", r"3{,}744", color=PEACH, font_size=48
        )
        formula.move_to(RIGHT * 2.5 + DOWN * 2.3)
        self.say(self.clear(), FadeIn(ranks))
        self.keep(ranks, suits_a, suits_b, formula)
        words = [("13 ranks", 2.0), (r"\binom43 = 4", 0.7), ("12 left", 2.0), (r"\binom42 = 6", -0.6)]
        notes = [self.caption(text, y) for text, y in words]
        self.say(ranks[5].animate.set_fill(PEACH, 0.8), FadeIn(notes[0], formula[0]))
        self.say(FadeIn(suits_a, notes[1], formula[1]))
        self.say(ranks[9].animate.set_fill(MINT, 0.8), FadeOut(notes[0]), FadeIn(notes[2], formula[2]))
        self.say(FadeIn(suits_b, notes[3], formula[3]))
        self.say(FadeIn(formula[4]), Write(formula[5]), hold=1.0)
        self.keep(*notes[1:])

    def caption(self, text: str, y: float) -> Text | MathTex:
        shown = MathTex(text, font_size=38) if "binom" in text else Text(text, font_size=30)
        return shown.set_color(INK).move_to(LEFT * 3.9 + UP * y)

    def suit_row(self, at: np.ndarray, chosen: tuple[int, ...]) -> VGroup:
        """Four suits; the chosen ones are filled."""
        circles = (Circle(0.22, color=c, stroke_width=3) for c in SUITS)
        row = VGroup(*(c.set_fill(c.color, 0.8 if i in chosen else 0) for i, c in enumerate(circles)))
        return row.arrange(RIGHT, buff=0.3).move_to(RIGHT * 2.5 + at)

    def back_to_question(self) -> None:
        answer = MathTex(rf"{digits(full_houses())} \text{{ full houses}}", color=PEACH, font_size=52)
        answer.move_to(UP * 2.6)
        total = MathTex(rf"\binom{{52}}{{5}} = {digits(hands())}", color=INK, font_size=46)
        total.move_to(UP * 1.4)
        self.say(self.clear(), Write(answer), Write(total))
        self.say(Indicate(total, color=PEACH))
        chance = MathTex(
            rf"P = \frac{{{digits(full_houses())}}}{{{digits(hands())}}} \approx {full_house_chance():.5f}",
            color=PEACH,
            font_size=46,
        )
        self.say(Write(chance))
        bar = Rectangle(width=8, height=0.5, color=GHOST, stroke_width=3).move_to(DOWN * 1.5)
        sliver = Rectangle(
            width=8 / round(1 / full_house_chance()), height=0.5, color=PEACH, stroke_width=3
        ).set_fill(PEACH, 1)
        sliver.move_to(bar.get_left(), aligned_edge=LEFT)
        tag = Text(f"1 in {round(1 / full_house_chance())}", font_size=30, color=PEACH).next_to(
            bar, DOWN, 0.3
        )
        self.say(FadeIn(bar, sliver, tag))
        self.keep(answer, total, chance, bar, sliver, tag)
        self.small_case()

    def small_case(self) -> None:
        title = Text("3 coins, 2 people", font_size=36, color=INK).move_to(UP * 2.4)
        self.say(self.clear(), FadeIn(title))
        rows = VGroup(*(star_row(r) for r in arrangements(3, 2))).arrange_in_grid(2, 2, buff=(1.2, 0.4))
        rows.move_to(LEFT * 1.5 + DOWN * 0.4)
        check = MathTex(rf"\binom{{4}}{{3}} = {sharing_count(3, 2)}", color=PEACH, font_size=46)
        self.keep(title, rows, check.move_to(RIGHT * 3.5))
        self.say(FadeIn(rows), Write(check), run_time=2)

    def recap(self) -> None:
        points = [
            "Probability = a count divided by a count.",
            "Order matters: permutations. Else divide by k!.",
            "Identical items to share: stars and bars.",
            "Build in steps and multiply. Check small.",
        ]
        rows = VGroup(*(Text(p, font_size=32, color=INK) for p in points)).arrange(DOWN, aligned_edge=LEFT)
        rows.shift(UP * 0.5)
        more = Text("Page: the counting demo · Notebook: the exercises", font_size=28, color=PEACH)
        more.next_to(rows, DOWN, 0.8)
        self.say(self.clear(), FadeIn(rows[0]))
        for row in (*rows[1:], more):
            self.say(FadeIn(row))
