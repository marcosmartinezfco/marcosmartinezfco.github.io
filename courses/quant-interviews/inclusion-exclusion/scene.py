"""Step 6, Nobody gets their own hat: the video for the page here (see `script.md`)."""

from fractions import Fraction
from itertools import combinations
from math import comb, e, factorial, lcm

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UP,
    Circle,
    FadeIn,
    FadeOut,
    Indicate,
    Intersection,
    Line,
    MathTex,
    Square,
    Succession,
    Text,
    Transform,
    VGroup,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, LessonScene

GUESTS = 5
DRAW = (2, 3, 1, 5, 4)  # who gets which hat: nobody matched
ONE_MATCH = (1, 3, 2, 5, 4)  # guest 1 matched
LIMIT, DIVISORS = 100, (2, 3, 5)
COLS = (-1.6, 0.4, 2.4, 4.4)  # n = 2..5 in the table
ROWS = (1.4, 0.5, -0.4, -1.3)


def match_term(n: int, k: int) -> Fraction:
    """The k-th term: n choose k sets of guests, each all matched with chance (n-k)!/n!."""
    return Fraction(comb(n, k) * factorial(n - k), factorial(n))


def p_at_least_one(n: int) -> Fraction:
    return sum(((-1) ** (k + 1) * match_term(n, k) for k in range(1, n + 1)), Fraction(0))


def p_none(n: int) -> Fraction:
    return 1 - p_at_least_one(n)


def no_match_orders(n: int) -> int:
    """D_n: the orders of n hats with nobody matched."""
    return round(factorial(n) * p_none(n))


def divisible_totals(limit: int, divisors: tuple[int, ...]) -> list[list[int]]:
    """For each subset size, how many numbers up to `limit` divide by every divisor of each subset."""
    return [[limit // lcm(*s) for s in combinations(divisors, size)] for size in range(1, len(divisors) + 1)]


def divisible_count(limit: int, divisors: tuple[int, ...]) -> int:
    totals = divisible_totals(limit, divisors)
    return sum((-1) ** i * sum(row) for i, row in enumerate(totals))


def frac(v: Fraction) -> str:
    return rf"\tfrac{{{v.numerator}}}{{{v.denominator}}}" if v.denominator > 1 else str(v.numerator)


def over(v: Fraction, n: int) -> str:
    """`v` over n factorial, not reduced: the form said aloud."""
    return rf"\tfrac{{{v.numerator * factorial(n) // v.denominator}}}{{{factorial(n)}}}"


def dec(v: float) -> str:
    return f"{v:.3f}"


def mx(tex: str, size: int = 36, colour: object = INK) -> MathTex:
    return MathTex(tex, color=colour, font_size=size)


def tx(text: str, size: int = 30, colour: object = INK) -> Text:
    return Text(text, font_size=size, color=colour)


def seat_x(i: int) -> float:
    return (i - 2) * 1.7


class Hats(LessonScene):
    def construct(self) -> None:
        self.add(tx("Inclusion-exclusion", 30, GHOST).to_corner(UL))
        self.panel = VGroup()
        self.work = VGroup()
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.answers()
        self.recap()

    def swap(self, *new: object, at: object = DOWN * 2.0) -> list:
        old, self.panel = self.panel, VGroup(*new).arrange(DOWN, buff=0.3).move_to(at)
        return [FadeOut(old), FadeIn(self.panel)]

    def clear(self) -> FadeOut:
        gone = FadeOut(self.panel, *self.work)
        self.panel, self.work = VGroup(), VGroup()
        return gone

    def seats(self) -> VGroup:
        out = VGroup()
        for i in range(GUESTS):
            guest = Circle(radius=0.3, color=INK).move_to([seat_x(i), 1.5, 0])
            hat = Square(0.6, color=LAVENDER).move_to([seat_x(i), -0.5, 0])
            out.add(
                guest, hat, tx(str(i + 1), 24, INK).move_to(guest), tx(str(i + 1), 24, LAVENDER).move_to(hat)
            )
        return out

    def links(self, draw: tuple[int, ...]) -> VGroup:
        out = VGroup()
        for i, hat in enumerate(draw):
            hit = hat == i + 1
            line = Line([seat_x(i), 1.2, 0], [seat_x(hat - 1), -0.2, 0], color=PEACH if hit else GHOST)
            out.add(line.set_stroke(width=6 if hit else 3))
        return out

    def question(self) -> None:
        self.seats_, self.draw = self.seats(), self.links(DRAW)
        ask = mx(r"P(\text{nobody gets their own hat}) = \;?", 36, PEACH)
        self.say(FadeIn(self.seats_, self.draw), *self.swap(ask), run_time=1.5)
        grow = mx(r"n = 5,\ 10,\ 100,\ \dots", 36, INK)
        self.say(*self.swap(ask.copy(), grow))
        self.say(*self.swap(tx("de Montmort's matching problem", 32, PEACH)))
        self.say(*self.swap(tx("inclusion-exclusion", 36, PEACH)))

    def venn(self) -> VGroup:
        a = Circle(radius=1.3, color=INK).move_to(LEFT * 0.9 + UP * 0.3)
        b = Circle(radius=1.3, color=LAVENDER).move_to(RIGHT * 0.9 + UP * 0.3)
        both = Intersection(a, b, color=PEACH, fill_opacity=0.5)
        names = VGroup(
            mx("A_1", 36, INK).move_to(LEFT * 1.6 + UP * 0.3),
            mx("A_2", 36, LAVENDER).move_to(RIGHT * 1.6 + UP * 0.3),
        )
        return VGroup(a, b, both, names)

    def intuition(self) -> None:
        flip = mx(r"P(\text{nobody}) = 1 - P(\text{at least one})", 34)
        self.say(*self.swap(flip), hold=0.4)
        self.say(
            *self.swap(mx(r"A_i = \text{guest } i \text{ gets their own hat}", 34)),
            Transform(self.draw, self.links(ONE_MATCH)),
            Indicate(self.seats_[0], color=PEACH),
        )
        self.say(*self.swap(mx(r"P(A_1 \cup A_2 \cup \dots \cup A_n)", 40, PEACH)))
        venn = self.venn()
        self.say(
            FadeOut(self.seats_, self.draw),
            FadeIn(venn),
            *self.swap(tx("both: counted twice", 30, PEACH)),
            run_time=1.2,
        )
        rule = mx(r"P(A_1 \cup A_2) = P(A_1) + P(A_2) - P(A_1 \cap A_2)", 34)
        self.say(*self.swap(rule), Indicate(venn[2], color=INK))
        axioms = VGroup(
            mx(r"P(\emptyset) = 0", 34),
            mx(r"P(S) = 1", 34),
            mx(r"P\Big(\bigcup_i B_i\Big) = \sum_i P(B_i) \ \ \text{if the } B_i \text{ are disjoint}", 34),
        ).arrange(DOWN, buff=0.3)
        axioms.move_to(UP * 0.3)
        self.say(FadeOut(venn), FadeOut(self.panel), FadeIn(axioms[0], axioms[1]), run_time=1.5)
        ghost = tx("the full definition: weights need not be equal", 26, GHOST).move_to(DOWN * 1.5)
        self.say(FadeIn(axioms[2], ghost), hold=0.4)
        self.panel = VGroup(*axioms, ghost)

    def derivation(self) -> None:
        rows = VGroup(
            mx(r"+\ \text{singles:}\ \sum_i P(A_i)", 34),
            mx(r"-\ \text{pairs:}\ \sum_{i<j} P(A_i \cap A_j)", 34),
            mx(r"+\ \text{triples, and so on}", 34),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        rows.move_to(UP * 0.3)
        self.say(
            *self.swap(tx("stated, not proved here", 28, GHOST)),
            Succession(*(FadeIn(r) for r in rows)),
            run_time=2.0,
            hold=0.9,
        )
        seats, links = self.seats(), self.links((1, 2, 3, 5, 4))
        self.work.add(seats, links)
        self.say(
            *self.swap(mx(r"k \text{ guests all matched}", 38, PEACH)),
            FadeOut(rows),
            FadeIn(seats, links),
            hold=0.4,
        )
        self.say(*self.swap(mx(r"\frac{(n-k)!}{n!}", 44)), hold=0.4)
        self.say(*self.swap(mx(r"\binom{n}{k}\,\frac{(n-k)!}{n!}", 44, PEACH)))
        chain = mx(r"\frac{1}{k!}\cdot\frac{n!}{(n-k)!}\cdot\frac{(n-k)!}{n!} = \frac{1}{k!}", 44)
        gone = FadeOut(*self.work)
        self.work = VGroup()
        self.say(*self.swap(chain, at=UP * 0.5), gone, hold=0.4)
        fade, show = self.swap(mx(r"k\text{-th term} = \frac{1}{k!}", 48, PEACH), at=UP * 0.5)
        self.say(fade, Succession(show, Indicate(self.panel, color=INK)))
        none = mx(r"P(\text{none}) = 1 - \Big(1 - \tfrac{1}{2!} + \tfrac{1}{3!} - \cdots\Big)", 34)
        self.say(*self.swap(none, at=UP * 0.5), hold=0.4)

    def column(self, n: int) -> VGroup:
        x = COLS[n - 2]
        orders, d = factorial(n), no_match_orders(n)
        cells = [tx(str(n), 30, PEACH), mx(str(orders), 32), mx(str(d), 32), mx(frac(p_none(n)), 32, MINT)]
        return VGroup(*(c.move_to([x, y, 0]) for c, y in zip(cells, ROWS, strict=True)))

    def table(self) -> None:
        names = ("guests n", "orders", "no match", "chance")
        labels = VGroup(*(tx(t, 24, GHOST).move_to([-4.3, y, 0]) for t, y in zip(names, ROWS, strict=True)))
        self.cols = {n: self.column(n) for n in (2, 3, 4, 5)}
        self.labels = labels

    def demonstration(self) -> None:
        self.table()
        signs = [f"{'-' if k % 2 == 0 else '+'} {frac(match_term(4, k))}" for k in range(2, 5)]
        four = mx(rf"{frac(match_term(4, 1))} {' '.join(signs)}", 40)
        self.say(self.clear(), *self.swap(four, at=UP * 1.2))
        total = p_at_least_one(4)
        got = mx(rf"= {over(total, 4)}", 36, PEACH)
        none = mx(rf"P(\text{{none}}) = 1 - {over(total, 4)} = {over(p_none(4), 4)} = {float(p_none(4))}", 36)
        self.say(*self.swap(four.copy(), got, none, at=UP * 0.8))
        count = rf"{no_match_orders(4)} \text{{ of }} {factorial(4)} \text{{ orders}} = {frac(p_none(4))}"
        self.say(*self.swap(mx(count, 40, PEACH), at=UP * 0.8))
        self.work.add(self.labels, *self.cols.values())
        self.say(FadeOut(self.panel), FadeIn(self.labels, self.cols[4], self.cols[5]), hold=0.4)
        self.say(FadeIn(self.cols[2], self.cols[3]))
        self.panel = VGroup()
        shown = VGroup(
            *(mx(dec(float(p_none(n))), 32, PEACH).move_to([COLS[n - 2], -2.2, 0]) for n in (2, 3, 4, 5))
        )
        self.say(FadeIn(shown), hold=0.9)
        self.work.add(shown)
        limit = mx(
            rf"1 - 1 + \tfrac{{1}}{{2!}} - \tfrac{{1}}{{3!}} + \cdots \to \tfrac1e \approx {e**-1:.4f}",
            34,
        )
        self.say(*self.swap(limit, at=UP * 2.2))
        self.say(
            *self.swap(
                mx(rf"P(\text{{at least one}}) \to 1 - \tfrac{{1}}{{e}} \approx {1 - e**-1:.4f}", 34, PEACH),
                at=UP * 2.2,
            )
        )
        self.numbers()

    def numbers(self) -> None:
        totals = divisible_totals(LIMIT, DIVISORS)
        ask = tx("1 to 100: divisible by 2, 3 or 5?", 34, PEACH)
        self.say(self.clear(), *self.swap(ask, at=UP * 1.5))
        singles = mx(" + ".join(map(str, totals[0])) + rf" = {sum(totals[0])}", 38)
        self.say(*self.swap(ask.copy(), singles, at=UP * 1.5))
        pairs = mx(" + ".join(map(str, totals[1])) + rf" = {sum(totals[1])}", 38, MINT)
        triple = mx(rf"\text{{triple}}: {totals[2][0]}", 38, LAVENDER)
        self.say(*self.swap(singles.copy(), pairs, at=UP * 1.0), hold=0.4)
        self.say(*self.swap(singles.copy(), pairs.copy(), triple, at=UP * 1.0))
        s = [sum(r) for r in totals]
        total = mx(rf"{s[0]} - {s[1]} + {s[2]} = {divisible_count(LIMIT, DIVISORS)}", 44, PEACH)
        self.say(
            *self.swap(
                total, mx(rf"{LIMIT - divisible_count(LIMIT, DIVISORS)} \text{{ with none}}", 34), at=UP * 1.0
            )
        )

    def answers(self) -> None:
        p5 = p_none(5)
        first = mx(
            rf"n = 5:\quad P(\text{{nobody}}) = \frac{{{no_match_orders(5)}}}{{{factorial(5)}}} = {frac(p5)}",
            38,
        )
        self.say(self.clear(), *self.swap(first, at=UP * 1.0))
        second = mx(rf"n \ge 5:\ \approx \tfrac{{1}}{{e}} \approx {e**-1:.2f}", 38, PEACH)
        third = mx(rf"P(\text{{at least one}}) \approx {1 - e**-1:.2f}", 38, PEACH)
        self.say(*self.swap(first.copy(), second, third, at=UP * 1.0))
        self.say(*self.swap(mx(r"\frac{1}{k!}\ \text{has no } n", 48, MINT), at=UP * 1.0))

    def recap(self) -> None:
        points = [
            "add singles, subtract pairs,\nadd triples, keep alternating",
            "hats: k-th term = 1/k!, whatever n is",
            "so nobody matching → 1/e",
        ]
        cards = (
            VGroup(*(tx(p, 30, c) for p, c in zip(points, (INK, MINT, LAVENDER), strict=True)))
            .arrange(DOWN, buff=0.5)
            .move_to(UP * 0.4)
        )
        self.say(self.clear(), FadeIn(cards[0]))
        self.say(FadeIn(cards[1]))
        more = tx("Page: hat shuffles, exactly one match, four suits · Drill: every number", 26, PEACH)
        self.say(FadeIn(cards[2]), FadeIn(more.move_to(DOWN * 2.4)), hold=0.4)
        self.wait(1)  # the 15 fps preview drifts a frame or two behind the subtitles
