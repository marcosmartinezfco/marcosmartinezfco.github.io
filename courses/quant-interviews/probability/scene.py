"""Step 5, Naive probability, and where it breaks: the video for the page in this folder (see `script.md`)."""

from collections.abc import Callable
from fractions import Fraction
from math import comb, exp, factorial, log, prod

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UP,
    UR,
    Axes,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    Line,
    MathTex,
    Rectangle,
    Square,
    Text,
    VGroup,
    Write,
)
from video_style import GHOST, INK, MINT, PEACH, PLATE, LessonScene

DAYS, ROOM, FACES = 365, 23, range(1, 7)


def birthday_match(people: int) -> float:
    """Chance that at least two of `people` share a birthday: 1 - ordered without / ordered with."""
    return 1 - prod(DAYS - k for k in range(people)) / DAYS**people


def pair_shortcut(people: int) -> float:
    """The pairs route: P(match) is about 1 - exp(-C(n,2)/365), treating the pairs as independent."""
    return 1 - exp(-comb(people, 2) / DAYS)


def half_pairs() -> float:
    """The number of pairs at which the shortcut reaches one half: 365 ln 2."""
    return DAYS * log(2)


def two_cards() -> tuple[int, int, Fraction]:
    """Ordered pairs of cards, ordered pairs of aces, and the chance both are aces."""
    return 52 * 51, 4 * 3, Fraction(4 * 3, 52 * 51)


def sum_ways(total: int) -> int:
    return sum(a + b == total for a in FACES for b in FACES)


def multiset_ways(letters: tuple[int, ...]) -> int:
    """Ordered draws, out of 3**3 = 27, that give a multiset with these letter counts."""
    return factorial(3) // prod(factorial(c) for c in letters)


def mx(tex: str, size: int = 36, colour: object = INK) -> MathTex:
    return MathTex(tex, color=colour, font_size=size)


def tx(text: str, size: int = 30, colour: object = INK) -> Text:
    return Text(text, font_size=size, color=colour)


def boxes(labels: list[str], colour: object = INK) -> VGroup:
    row = VGroup(*(VGroup(Square(0.9, stroke_color=PLATE), tx(s, 24, colour)) for s in labels))
    for box in row:
        box[1].move_to(box[0])
    return row.arrange(RIGHT, buff=0.2)


def deck() -> VGroup:
    """52 cards, one column per rank; the four aces (first column) are filled."""
    cards = VGroup()
    for rank in range(13):
        for suit in range(4):
            card = Square(0.36, stroke_color=PLATE, stroke_width=2).move_to([rank * 0.46, -suit * 0.46, 0])
            cards.add(card.set_fill(PEACH, 0.6 if rank == 0 else 0))
    return cards.move_to(UP * 1.5)


def sum_board() -> VGroup:
    """The 36 ordered pairs of two dice, each cell showing its sum; `cell.pair` holds the dice."""
    cells = VGroup()
    for a, b in ((a, b) for a in FACES for b in FACES):
        cell = Square(0.6, stroke_color=PLATE, stroke_width=2).move_to([(b - 1) * 0.66, -(a - 1) * 0.66, 0])
        cell.pair = (a, b)
        cells.add(cell.add(tx(str(a + b), 22, GHOST).move_to(cell)))
    return cells.move_to(LEFT * 3 + UP * 0.1)


def room_graph() -> VGroup:
    """23 people on a circle, one line for each of the 253 pairs."""
    spots = [
        2.0 * np.array([np.cos(t), np.sin(t), 0.0]) for t in np.linspace(0, 2 * np.pi, ROOM, endpoint=False)
    ]
    pairs = ((spots[i], spots[j]) for i in range(ROOM) for j in range(i))
    lines = VGroup(*(Line(p, q, stroke_width=1, color=GHOST, stroke_opacity=0.4) for p, q in pairs))
    return VGroup(lines, *(Dot(p, color=PEACH, radius=0.07) for p in spots)).move_to(LEFT * 3.6 + DOWN * 0.2)


def curve(axes: Axes, chance: Callable[[int], float], colour: object, width: int, opacity: float) -> VGroup:
    """The chance for 1 to 60 people as a line on `axes`."""
    people = np.arange(1, 61)
    line = axes.plot_line_graph(people, [chance(int(n)) for n in people], add_vertex_dots=False)["line_graph"]
    return line.set_color(colour).set_stroke(width=width, opacity=opacity)


class Probability(LessonScene):
    def construct(self) -> None:
        self.add(tx("Naive probability, and where it breaks", 30, GHOST).to_corner(UL))
        self.panel, self.work = VGroup(), VGroup()
        for part in (self.question, self.intuition, self.derivation, self.shortcut):
            part()
        for part in (self.demonstration, self.failures, self.answer, self.recap):
            part()

    def put(self, *new: object, at: object = RIGHT * 3.4) -> list:
        old, self.panel = self.panel, VGroup(*new).arrange(DOWN, buff=0.45).move_to(at)
        return [FadeOut(old), FadeIn(self.panel)]

    def clear(self) -> FadeOut:
        gone = FadeOut(self.panel, *self.work)
        self.panel, self.work = VGroup(), VGroup()
        return gone

    def question(self) -> None:
        ask = tx("How many people in a room\nbefore two share a birthday\nis more likely than not?", 44)
        self.say(Write(ask), run_time=2, hold=0.4)
        guess = mx(r"365 \text{ days} \;\Rightarrow\; 100+\,?", 40, GHOST).next_to(ask, DOWN, 0.7)
        self.say(FadeIn(guess))
        formula = mx(r"P = \frac{\text{favourable}}{\text{total}}", 56, PEACH).move_to(UP * 0.4)
        corner = ask.animate.scale(0.45).to_corner(UR, buff=0.5).set_color(GHOST)
        self.say(FadeOut(guess), corner, Write(formula))
        note = tx("every outcome equally likely:\ncount both the same way", 32, MINT).next_to(
            formula, DOWN, 0.7
        )
        self.say(Indicate(formula, color=INK), FadeIn(note))
        self.work.add(formula, note)

    def intuition(self) -> None:
        cards, cap = deck(), tx("two cards, order matters, no put-back", 28, GHOST)
        self.say(self.clear(), FadeIn(cards, cap.next_to(cards, UP, 0.3)), hold=0.5)
        total, aces, chance = two_cards()
        count = mx(rf"52 \times 51 = {total} \text{{ ordered pairs}}", 36).move_to(DOWN * 0.6)
        self.say(Write(count), hold=0.5)
        both = rf"4 \times 3 = {aces} \Rightarrow \tfrac{{{aces}}}{{{total}}}"
        both += rf" = \tfrac{{1}}{{{chance.denominator}}}"
        favourable = mx(both, 36, PEACH).move_to(DOWN * 1.5)
        self.say(Write(favourable), Indicate(VGroup(*cards[:4]), color=INK), hold=0.9)
        chain = mx(r"\tfrac{4}{52} \times \tfrac{3}{51}", 40, MINT).move_to(DOWN * 2.8)
        self.say(Write(chain), hold=0.4)
        self.work.add(cards, cap, count, favourable, chain)
        row = boxes(["365", "365", "365", "..."]).move_to(UP * 0.8)
        replace = tx("each birthday: any of 365 days, with replacement", 30, PEACH).next_to(row, DOWN, 0.6)
        self.say(self.clear(), FadeIn(row, replace))
        self.work.add(row, replace)

    def derivation(self) -> None:
        row, replace = self.work
        lists = mx(r"365 \times 365 \times \cdots \times 365 = 365^n \text{ lists}", 36).move_to(UP * 0.8)
        self.say(row.animate.move_to(UP * 2.0), FadeOut(replace), Write(lists), hold=0.4)
        falling = boxes(["365", "364", "363", "..."], MINT).move_to(DOWN * 0.3)
        none = mx(r"365 \times 364 \times \cdots \times (365-n+1)", 36, MINT).move_to(DOWN * 1.4)
        self.say(FadeIn(falling), Write(none), hold=0.4)
        self.work = VGroup(row, lists, falling, none)
        ratio = mx(r"P(\text{no match}) = \frac{365 \times 364 \times \cdots \times (365-n+1)}{365^n}", 40)
        match = mx(r"P(\text{match}) = 1 - P(\text{no match})", 40, PEACH)
        self.say(self.clear(), *self.put(ratio, match, at=UP * 1.5), hold=0.4)
        rows = VGroup(
            *(
                mx(rf"n = {n}:\; P(\text{{match}}) = {birthday_match(n):.4f}", 40, c)
                for n, c in ((22, GHOST), (23, PEACH))
            )
        )
        self.say(FadeIn(rows.arrange(DOWN, buff=0.4).move_to(DOWN * 1.0)))
        self.work.add(rows)

    def shortcut(self) -> None:
        graph = room_graph()
        pairs = mx(r"\binom{n}{2} \text{ pairs}", 38).move_to(RIGHT * 3.4 + UP * 2.3)
        self.say(self.clear(), FadeIn(graph, pairs))
        self.work.add(graph, pairs)
        side = RIGHT * 3.4 + UP * 0.6
        pair = mx(rf"\binom{{{ROOM}}}{{2}} = {comb(ROOM, 2)}", 40, PEACH)
        self.say(*self.put(pair, mx(r"P(\text{a pair matches}) = \tfrac{1}{365}", 34), at=side + UP * 0.3))
        avoid = mx(r"P(\text{pair avoids}) = 1 - \tfrac{1}{365}", 34)
        self.say(*self.put(avoid, mx(r"\approx e^{-1/365}", 38, PEACH), at=side))
        shortcut = mx(r"P(\text{no match}) \approx e^{-\binom{n}{2}/365}", 38, PEACH)
        near = tx("pairs treated as independent:\nclose, not exact", 26, GHOST)
        self.say(*self.put(shortcut, near, at=side), hold=0.9)
        half = mx(rf"\binom{{n}}{{2}} = 365 \ln 2 = {half_pairs():.3f}", 38)
        self.say(*self.put(tx("set it to one half", 28, MINT), half, at=side), hold=0.9)
        short = mx(rf"\text{{shortcut}}\; {pair_shortcut(ROOM):.3f}", 34, MINT)
        exact = mx(rf"\text{{exact}}\; {birthday_match(ROOM):.3f}", 34)
        self.say(*self.put(pair.copy(), short, exact, at=side), Indicate(graph, color=PEACH), hold=0.9)

    def demonstration(self) -> None:
        axes = Axes(x_range=[0, 60, 10], y_range=[0, 1, 0.25], x_length=10, y_length=4.2)
        axes.set_color(GHOST).shift(DOWN * 0.4)
        axes.add_coordinates(font_size=24)
        short = curve(axes, pair_shortcut, MINT, 8, 0.6)
        exact = curve(axes, birthday_match, PEACH, 3, 1).set_z_index(2)
        half = Line(axes.c2p(0, 0.5), axes.c2p(60, 0.5), color=GHOST, stroke_width=2)
        across = tx("people in the room", 24, GHOST).next_to(axes.x_axis, DOWN, 0.5)
        legend = VGroup(tx("exact", 26, PEACH), tx("pairs shortcut", 26, MINT)).arrange(RIGHT, buff=0.5)
        dot = Dot(axes.c2p(ROOM, birthday_match(ROOM)), color=INK)
        mark = tx(f"{ROOM}", 28).next_to(dot, DOWN + RIGHT, 0.15)
        shown = (axes, across, short, exact, half, legend.next_to(axes, UP, 0.2), dot, mark)
        drawn = [Create(m) for m in (axes, short, exact, half)]
        self.say(self.clear(), *drawn, FadeIn(legend, across, dot, mark), run_time=3, hold=0.4)
        grows = mx(r"\binom{n}{2} \sim n^2/2", 38, PEACH).move_to(RIGHT * 3.0 + DOWN * 0.9)
        self.say(Write(grows))
        later = tx(f"30: {birthday_match(30):.4f}     100: {birthday_match(100):.7f}", 30, PEACH)
        late = Dot(axes.c2p(30, birthday_match(30)), color=INK)
        self.say(FadeIn(later.move_to(RIGHT * 3.0 + DOWN * 1.9), late), Indicate(exact, color=INK))
        self.work.add(*shown, grows, later, late)

    def failures(self) -> None:
        title = tx("the naive definition fails when...", 34, PEACH).move_to(UP * 2.6)
        board = sum_board()
        self.say(self.clear(), FadeIn(title, board), hold=0.4)
        seven = VGroup(*(c for c in board if sum(c.pair) == 7))
        rule = mx(rf"P(7) = \tfrac{{{sum_ways(7)}}}{{36}} \;\neq\; \tfrac{{1}}{{11}}", 40, PEACH).move_to(
            RIGHT * 3.6
        )
        head = tx("1. outcomes not equally likely", 30).move_to(UP * 2.6)
        self.say(seven.animate.set_fill(PEACH, 0.6), FadeIn(rule), FadeOut(title), FadeIn(head), hold=0.4)
        fix = tx("36 ordered pairs,\neach 1/36", 34, MINT).move_to(RIGHT * 3.6 + DOWN * 1.4)
        self.say(*(c.animate.set_stroke(MINT, 3) for c in board), FadeIn(fix))
        kinds = [((3, 0, 0), "a, a, a"), ((2, 1, 0), "a, a, b"), ((1, 1, 1), "a, b, c")]
        rows = VGroup(*(mx(rf"\{{{n}\}}:\; \tfrac{{{multiset_ways(c)}}}{{27}}", 40) for c, n in kinds))
        rows.arrange(DOWN, buff=0.5).move_to(DOWN * 0.1)
        self.say(FadeOut(board, rule, fix), FadeIn(rows), hold=0.4)
        two, clause = (
            tx("2. the space must be finite", 30).move_to(UP * 2.6),
            tx("a clause to know, not an interview trap", 32, GHOST),
        )
        self.say(FadeOut(rows, head), FadeIn(two, clause), hold=0.3)
        three = tx("3. unequal weights: a biased coin", 30).move_to(UP * 2.6)
        bars = VGroup(
            *(
                Rectangle(width=1.4, height=h, color=c).set_fill(c, 0.35)
                for h, c in ((2.8, PEACH), (1.2, MINT))
            )
        )
        bars.arrange(RIGHT, buff=1.0, aligned_edge=DOWN).move_to(DOWN * 0.4)
        names = VGroup(
            tx("heads", 28, PEACH).next_to(bars[0], UP, 0.2),
            tx("tails", 28, MINT).next_to(bars[1], UP, 0.2),
        )
        naive = tx("favourable over total says 1/2 each?", 30, GHOST).move_to(DOWN * 2.8)
        self.say(FadeOut(two, clause), FadeIn(three, bars, names, naive), hold=0.3)
        need = tx("needs the full definition, next", 30, PEACH).move_to(DOWN * 2.8)
        self.say(FadeOut(naive), FadeIn(need))
        self.work = VGroup(three, bars, names, need)

    def answer(self) -> None:
        ans = tx(f"{ROOM} people", 60, PEACH).move_to(UP * 1.9)
        spoken = mx(
            rf"\binom{{{ROOM}}}{{2}} = {comb(ROOM, 2)}, \qquad 365 \ln 2 \approx {half_pairs():.1f}", 40
        )
        self.say(self.clear(), FadeIn(ans, spoken.next_to(ans, DOWN, 0.5)), hold=0.4)
        trap = tx('"fifty-fifty: it either happens or it does not"', 32, GHOST).move_to(DOWN * 0.6)
        fixed = tx("what can happen is not thereby equally likely", 32, MINT).next_to(trap, DOWN, 0.4)
        self.say(FadeIn(trap, fixed), hold=0.4)
        self.work = VGroup(ans, spoken, trap, fixed)

    def recap(self) -> None:
        points = [
            "Naive probability: favourable over total, counted the same way.",
            f"At least one = 1 - none. Birthdays: {ROOM}, from {comb(ROOM, 2)} pairs.",
            "Fails when not equally likely: dice sums, multisets, biased coins.",
            "Page: chess final, fair decision from a biased coin.",
        ]
        rows = VGroup(*(tx(p, 30) for p in points)).arrange(DOWN, aligned_edge=LEFT).shift(DOWN * 0.2)
        more = tx("Page: the dice demo and variants · Chapter drill: the exercises", 28, PEACH).next_to(
            rows, DOWN, 0.7
        )
        self.say(self.clear(), FadeIn(rows[0]))
        for row in rows[1:]:
            self.say(FadeIn(row), hold=0.5 if row is rows[2] else 0.0)
        self.say(FadeIn(more))
