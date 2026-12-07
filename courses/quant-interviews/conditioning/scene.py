"""Step 7, Conditioning on evidence: the video for the page in this folder (see `script.md`)."""

from collections.abc import Callable
from fractions import Fraction
from itertools import product

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UP,
    UR,
    AnimationGroup,
    FadeIn,
    FadeOut,
    Indicate,
    Line,
    MathTex,
    Rectangle,
    ShowPassingFlash,
    Square,
    Succession,
    SurroundingRectangle,
    Text,
    Transform,
    VGroup,
    Wait,
    Write,
)
from video_style import GHOST, INK, MINT, PEACH, PLATE, LessonScene

OUTCOMES = ["".join(o) for o in product("HT", repeat=3)]  # row 0 = first flip heads
FACES = range(1, 7)
SIDE = RIGHT * 3.7  # the right-hand panel


def at_least(k: int) -> Callable[[str], bool]:
    return lambda outcome: outcome.count("H") >= k


all_heads, at_least_one, at_least_two = at_least(3), at_least(1), at_least(2)


def first_heads(outcome: str) -> bool:
    return outcome[0] == "H"


def kept(evidence: Callable[[str], bool]) -> list[int]:
    return [i for i, o in enumerate(OUTCOMES) if evidence(o)]


def chance(evidence: Callable[[str], bool]) -> Fraction:
    return Fraction(len(kept(evidence)), len(OUTCOMES))


def given(event: Callable[[str], bool], evidence: Callable[[str], bool]) -> Fraction:
    inside = [OUTCOMES[i] for i in kept(evidence)]
    return Fraction(sum(map(event, inside)), len(inside))


def definition(event: Callable[[str], bool], evidence: Callable[[str], bool]) -> Fraction:
    both = Fraction(sum(event(o) and evidence(o) for o in OUTCOMES), len(OUTCOMES))
    return both / chance(evidence)


def hearts_chain() -> tuple[list[tuple[int, int]], Fraction]:
    """Three hearts in a row: the factors as (hearts left, cards left), and their product."""
    factors = [(13 - k, 52 - k) for k in range(3)]
    return factors, Fraction(13 * 12 * 11, 52 * 51 * 50)


def dice_with_six() -> tuple[int, int, int, Fraction]:
    """Two dice: outcomes, outcomes with no six, outcomes with a six, and P(double six | a six)."""
    pairs = list(product(FACES, FACES))
    none = sum(6 not in p for p in pairs)
    return len(pairs), none, len(pairs) - none, Fraction(1, len(pairs) - none)


def ratio(n: int, d: int) -> str:
    return rf"\tfrac{{{n}}}{{{d}}}"


def frac(f: Fraction) -> str:
    return ratio(f.numerator, f.denominator)


def mx(tex: str, size: int = 36, colour: object = INK) -> MathTex:
    return MathTex(tex, color=colour, font_size=size)


def tx(text: str, size: int = 30, colour: object = INK) -> Text:
    return Text(text, font_size=size, color=colour)


def make_board(marked: bool = False) -> VGroup:
    board = VGroup()
    for i, outcome in enumerate(OUTCOMES):
        box = Rectangle(width=1.5, height=1.1, stroke_color=PLATE, stroke_width=3)
        box.move_to([(i % 4) * 1.7, -(i // 4) * 1.3, 0])
        label = tx(" ".join(outcome), 26).move_to(box.get_center() + UP * 0.22)
        board.add(VGroup(box, label))
    if marked:  # the evidence has struck out TTT, and HHH is the event
        board[7][1].set_opacity(0.3)
        board[0][0].set_fill(PEACH, 0.45)
    board.move_to(LEFT * 3.4 + UP * 0.3)
    board.strike = Line(*(board[7][0].get_corner(c) for c in (UL, RIGHT + DOWN)), color=GHOST)
    return board


def boxes(board: VGroup, which: list[int] | range) -> VGroup:
    return VGroup(*(board[i][0] for i in which))


def focus(board: VGroup, which: list[int]) -> list:
    on = [i in which for i in range(len(board))]
    boxes = [
        c[0].animate.set_stroke(MINT if k else PLATE, 5 if k else 3) for c, k in zip(board, on, strict=True)
    ]
    return boxes + [c[1].animate.set_opacity(1 if k else 0.3) for c, k in zip(board, on, strict=True)]


def dice_board() -> VGroup:
    """The 36 ordered pairs of two dice: a six outlines the cell, double six fills it."""
    cells = VGroup()
    for a, b in product(FACES, FACES):
        six = 6 in (a, b)
        cell = Square(0.6, stroke_color=MINT if six else PLATE, stroke_width=4 if six else 2)
        cell.move_to([(b - 1) * 0.66, -(a - 1) * 0.66, 0]).set_fill(PEACH, 0.6 if a == b == 6 else 0)
        cells.add(cell)
    return cells.move_to(LEFT * 3.6 + DOWN * 0.1)


def deck() -> VGroup:  # the first 13 cards are the hearts, in the top row
    cards = VGroup()
    for suit, rank in product(range(4), range(13)):
        card = Square(0.36, stroke_color=PLATE, stroke_width=2).set_fill(PEACH, 0.6 if suit == 0 else 0)
        cards.add(card.move_to([rank * 0.46, -suit * 0.46, 0]))
    return cards.move_to(LEFT * 0.5 + UP * 1.7)


class Conditioning(LessonScene):
    def construct(self) -> None:
        self.add(tx("Conditioning on evidence, and the “at least one” trap", 30, GHOST).to_corner(UL))
        self.panel, self.work = VGroup(), VGroup()
        parts = (self.question, self.intuition, self.derivation, self.demonstration)
        for part in (*parts, self.cards, self.answer, self.recap):
            part()

    def put(self, *new: object, at: object = SIDE) -> list:
        old, self.panel = self.panel, VGroup(*new).arrange(DOWN, buff=0.4).move_to(at)
        return [FadeOut(old), FadeIn(self.panel)]

    def clear(self, run_time: float = 1) -> FadeOut:
        gone = FadeOut(self.panel, *self.work, run_time=run_time)
        self.panel, self.work = VGroup(), VGroup()
        return gone

    def question(self) -> None:
        ask = tx(
            "You flip three fair coins.\nYou hear: at least one is heads.\nChance all three are heads?", 40
        )
        self.say(Write(ask), run_time=2, hold=0.4)
        why = [
            (ratio(1, 4), "one is heads,\nthe other two must be"),
            (ratio(1, 8), "all three\nmust land heads"),
        ]
        guesses = VGroup(*(VGroup(mx(n, 48), tx(s, 26, GHOST)).arrange(DOWN) for n, s in why))
        guesses.arrange(RIGHT, buff=1.5).next_to(ask, DOWN, 0.5)
        wrong = tx("both wrong", 32, PEACH).next_to(guesses, DOWN, 0.4)
        self.say(Succession(FadeIn(guesses), FadeIn(wrong)), hold=0.4)
        formula = mx(r"P = \frac{\text{favourable}}{\text{total}}", 56, PEACH).move_to(UP * 0.5)
        corner = ask.animate.scale(0.45).to_corner(UR, buff=0.5).set_color(GHOST)
        note = tx("equally likely outcomes:\nwhich are still in play?", 32, MINT).next_to(formula, DOWN, 0.7)
        self.say(FadeOut(guesses, wrong), corner, Write(formula), FadeIn(note), hold=0.4)
        idea = tx("conditioning:\nthrow outcomes away, count the rest", 36, PEACH).move_to(DOWN * 1.2)
        self.say(FadeOut(formula, note), FadeIn(idea))
        self.work.add(idea)

    def intuition(self) -> None:
        self.board = make_board()
        eighth = frac(Fraction(1, len(OUTCOMES)))
        self.w8 = VGroup(
            *(mx(eighth, 36, GHOST).move_to(c[0].get_center() + DOWN * 0.27) for c in self.board)
        )
        self.say(self.clear(), FadeIn(self.board, self.w8))
        self.strike = self.board.strike
        evidence = tx("evidence:\nat least one heads", 32, MINT)
        evidence.move_to(SIDE + UP * 0.8)
        gone = AnimationGroup(
            Write(self.strike), self.board[7][1].animate.set_opacity(0.3), FadeOut(self.w8[7])
        )
        self.say(Succession(FadeIn(evidence), gone), hold=0.4)
        left = tx(f"{len(kept(at_least_one))} outcomes remain", 32, PEACH).move_to(SIDE + DOWN * 0.3)
        self.say(*focus(self.board, kept(at_least_one)), FadeIn(left))
        seventh = frac(Fraction(1, len(kept(at_least_one))))
        shows = [Transform(w, mx(seventh, 36, MINT).move_to(w)) for w in self.w8[:7]]
        answer = mx(rf"P = {frac(given(all_heads, at_least_one))}", 60, PEACH).move_to(SIDE + DOWN * 1.5)
        self.say(*shows, self.board[0][0].animate.set_fill(PEACH, 0.45), FadeIn(answer), hold=0.4)
        self.panel = VGroup(evidence, left, answer)

    def derivation(self) -> None:
        defs = [tx("A: all heads", 34, PEACH), tx("B: at least one heads", 34, MINT)]
        self.say(FadeOut(self.w8), *self.put(*defs), hold=0.4)
        p_b = mx(rf"P(B) = {frac(chance(at_least_one))}", 44, MINT)
        self.say(*self.put(p_b), Indicate(boxes(self.board, kept(at_least_one)), color=MINT))
        p_ab = mx(rf"P(A \text{{ and }} B) = {frac(Fraction(1, 8))}", 40, PEACH)
        self.say(*self.put(p_ab), Indicate(self.board[0][0], color=INK), hold=0.4)
        divide = mx(rf"\frac{{1/8}}{{7/8}} = {frac(definition(all_heads, at_least_one))}", 48, PEACH)
        self.say(*self.put(tx("divide by what was kept", 30, GHOST), divide), hold=0.9)
        rule = mx(r"P(A \mid B) = \frac{P(A \text{ and } B)}{P(B)}", 44, PEACH)
        self.say(*self.put(rule, tx("A given B", 30, GHOST)), hold=0.4)
        self.say(*self.put(tx("still a probability:\nevery rule holds inside B", 32, MINT)))

    def demonstration(self) -> None:
        self.say(
            FadeOut(self.strike),
            *focus(self.board, kept(first_heads)),
            *self.put(
                tx("evidence: first flip heads", 30, MINT),
                tx(f"{len(kept(first_heads))} remain", 32),
                mx(rf"P = {frac(given(all_heads, first_heads))}", 52, PEACH),
            ),
            hold=0.4,
        )
        both = [
            ("at least one heads: 7 left", GHOST, at_least_one),
            ("first flip heads: 4 left", MINT, first_heads),
        ]
        rows = [
            VGroup(tx(s, 28, c), mx(frac(given(all_heads, e)), 40, PEACH)).arrange(RIGHT, buff=0.5)
            for s, c, e in both
        ]
        table = VGroup(*rows)
        table.arrange(DOWN, buff=0.6)
        self.say(*self.put(table), hold=0.9)
        two = [
            tx("evidence: at least two heads", 30, MINT),
            tx(f"{len(kept(at_least_two))} remain", 32),
            mx(rf"P = {frac(given(all_heads, at_least_two))}", 52, PEACH),
            tx("same number, other survivors", 28, GHOST),
        ]
        self.say(*focus(self.board, kept(at_least_two)), *self.put(*two), hold=0.4)
        every = (at_least_one, first_heads, at_least_two)
        summary = mx(r" \quad ".join(frac(given(all_heads, e)) for e in every), 60, PEACH)
        self.say(*self.put(summary, tx("write the evidence as a list,\ncount it, then divide", 32, MINT)))
        self.work = VGroup(self.board)

    def cards(self) -> None:
        cards = deck()
        factors, product_value = hearts_chain()
        first = mx(r"P(A_1) = " + ratio(*factors[0]), 32, PEACH).move_to(LEFT * 4.5 + UP * 0.1)
        second = mx(r"P(A_2 \mid A_1) = " + ratio(*factors[1]), 32, MINT).move_to(LEFT * 0.5 + UP * 0.1)
        third = mx(r"P(A_3 \mid A_1, A_2) = " + ratio(*factors[2]), 32, MINT).move_to(RIGHT * 4.3 + UP * 0.1)
        ring = SurroundingRectangle(cards[0], color=INK, buff=0.06)
        lit = ShowPassingFlash(ring, time_width=0.5, run_time=1.5)
        intro = [self.clear(0.6), FadeIn(cards, run_time=1), Wait(5.2), lit]
        self.say(Succession(*intro, Wait(0.9), Write(first, run_time=1.2)), run_time=10.4, hold=0.4)
        both = AnimationGroup(cards[1].animate(run_time=1.5).set_fill(GHOST, 0.3), Write(third, run_time=1.5))
        steps = [cards[0].animate(run_time=1).set_fill(GHOST, 0.3), Wait(3), Write(second, run_time=1.5)]
        self.say(Succession(*steps, Wait(1.3), both), run_time=8.3, hold=0.9)
        times = r" \times ".join(ratio(n, d) for n, d in factors)
        total = mx(rf"{times} = {frac(product_value)} \approx {float(product_value) * 100:.1f}\%", 36, PEACH)
        total.move_to(DOWN * 0.9)
        self.say(Write(total), hold=0.9)
        chain = mx(r"P(A_1, A_2, A_3) = P(A_1)\,P(A_2 \mid A_1)\,P(A_3 \mid A_1, A_2)", 34)
        self.say(Write(chain.move_to(DOWN * 2.1)), Indicate(total, color=INK), hold=0.4)
        self.work = VGroup(cards, first, second, third, total, chain)

    def answer(self) -> None:
        board = make_board(marked=True)
        say_it = mx(rf"P = {frac(given(all_heads, at_least_one))}", 80, PEACH).move_to(SIDE + UP * 0.5)
        self.say(self.clear(), FadeIn(board, say_it, board.strike), hold=0.4)
        note = tx("not 1/4: that is\n“the first one”, not\n“at least one”", 32, MINT).move_to(SIDE + DOWN)
        self.say(FadeIn(note), Indicate(boxes(board, range(4)), color=INK))
        total, none, some, p_double = dice_with_six()
        dice = dice_board()
        lines = [
            tx(f"{total} outcomes", 30),
            tx(f"{none} have no six", 30, GHOST),
            tx(f"{some} have a six", 30, MINT),
        ]
        lines += [mx(rf"P(\text{{double six}}) = {frac(p_double)}", 40, PEACH), tx("not 1/6", 30, GHOST)]
        facts = VGroup(*lines).arrange(DOWN, buff=0.3).move_to(SIDE)
        self.say(FadeOut(board, say_it, note, board.strike), FadeIn(dice, facts), hold=0.4)
        self.work = VGroup(dice, facts)

    def recap(self) -> None:
        points = [
            "Conditioning: keep what fits the evidence. P(A | B) = P(A and B) / P(B)",
            "The evidence sets the denominator: 1/7 for at least one, 1/4 for the first flip.",
            "Chain rule: multiply along the evidence. Three hearts in a row = 11/850.",
            "“At least one” keeps more outcomes than “this one”: check which.",
        ]
        rows = VGroup(*(tx(p, 28) for p in points)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).shift(UP * 0.3)
        more = tx("Page: Tuesday boy, two aces, two children\nDrill: exercises and a timed set", 28, PEACH)
        self.say(self.clear(), FadeIn(rows[0]))
        for row in rows[1:]:
            self.say(FadeIn(row))
        self.say(FadeIn(more.next_to(rows, DOWN, 0.6)), hold=0.4)
