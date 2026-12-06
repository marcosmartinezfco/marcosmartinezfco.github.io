"""Step 1, Probability: the video for the page in this folder (see `script.md`)."""

from collections.abc import Callable
from fractions import Fraction
from math import prod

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
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    MathTex,
    Square,
    Succession,
    Text,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene

SEED = 2026
ROLLS = 3000
EARLY = 300  # the first stretch of rolls, where the share still jumps around
FIRST_SHOWN = 12  # the share after one roll is 0 or 1; the plot starts once it fits the axes
FACES = range(1, 7)


def share_of_sixes(rolls: int = ROLLS, seed: int = SEED) -> np.ndarray:
    """The running share of sixes after each roll of a fair die."""
    faces = np.random.default_rng(seed).integers(1, 7, size=rolls)
    return np.cumsum(faces == 6) / np.arange(1, rolls + 1)


def pairs() -> list[tuple[int, int]]:
    return [(a, b) for a in FACES for b in FACES]


def at_least_one_six() -> Fraction:
    return 1 - Fraction(5, 6) ** 2


def pairs_with_a_six() -> int:
    return sum(6 in pair for pair in pairs())


def birthday_match(people: int) -> float:
    """Chance that at least two of `people` share a birthday, ignoring leap years."""
    return 1 - prod((365 - k) / 365 for k in range(people))


def grid() -> VGroup:
    """The 36 pairs of two dice: second die across, first die up."""
    cells = VGroup(*(Square(0.62, stroke_color=PLATE, stroke_width=2) for _ in pairs()))
    cells.arrange_in_grid(6, 6, buff=0.06, flow_order="ru")
    for cell, (a, b) in zip(cells, pairs(), strict=True):
        cell.pair = (a, b)
    labels = VGroup(
        *(Text(str(f), font_size=22, color=GHOST).next_to(cells[f - 1], DOWN, 0.15) for f in FACES),
        *(Text(str(f), font_size=22, color=GHOST).next_to(cells[(f - 1) * 6], LEFT, 0.15) for f in FACES),
    )
    across = Text("second die", font_size=22, color=GHOST).next_to(labels[:6], DOWN, 0.15)
    up = Text("first die", font_size=22, color=GHOST).rotate(np.pi / 2).next_to(labels[6:], LEFT, 0.15)
    return VGroup(cells, labels, across, up)


def axis_titles(axes: Axes, across: str, up: str) -> VGroup:
    return VGroup(
        Text(across, font_size=22, color=GHOST).next_to(axes.x_axis, DOWN, 0.5),
        Text(up, font_size=22, color=GHOST).next_to(axes.y_axis, UP, 0.15),
    )


def die_face(face: int, size: float = 0.62) -> VGroup:
    """A square holding a face number; the label sits above the fill."""
    square = Square(size, stroke_color=PLATE, stroke_width=2)
    label = Text(str(face), font_size=int(size * 40), color=INK).move_to(square).set_z_index(2)
    return VGroup(square, label)


def cells_where(board: VGroup, test: Callable[[tuple[int, int]], bool]) -> VGroup:
    return VGroup(*(cell for cell in board[0] if test(cell.pair)))


class Probability(LessonScene):
    def construct(self) -> None:
        self.add(Text("Probability", font_size=30, color=GHOST).to_corner(UL))
        self.question()
        self.intuition()
        board = self.derivation()
        self.demonstration(board)
        self.birthdays()
        self.recap()

    def question(self) -> None:
        text = Text(
            "How many people in a room\nbefore a shared birthday\nis more likely than not?",
            font_size=44,
            color=INK,
            line_spacing=1.2,
        )
        lists = MathTex(r"365 \times 365 \times 365 \times \cdots", color=GHOST).next_to(text, DOWN, 0.7)
        self.say(Write(text), run_time=2)
        self.say(Indicate(text, color=PEACH), FadeIn(lists))
        self.tag = text
        die = die_face(6).scale(2)
        self.die = die
        self.say(
            FadeOut(lists),
            text.animate.scale(0.45).to_corner(UR, buff=0.5).set_color(GHOST),
            FadeIn(die),
        )
        self.say(Indicate(die, color=PEACH))

    def intuition(self) -> None:
        axes = Axes(
            x_range=[0, ROLLS, 1000],
            y_range=[0, 0.5, 0.1],
            x_length=10,
            y_length=4.5,
            axis_config={"color": GHOST, "include_numbers": True, "font_size": 24},
        ).shift(DOWN * 0.4)
        share = share_of_sixes()
        early = np.arange(FIRST_SHOWN, EARLY + 1)
        late = np.arange(EARLY, ROLLS + 1)
        first = axes.plot_line_graph(
            early, share[FIRST_SHOWN - 1 : EARLY], add_vertex_dots=False, line_color=PEACH
        )
        rest = axes.plot_line_graph(late, share[EARLY - 1 :], add_vertex_dots=False, line_color=PEACH)
        sixth = DashedLine(axes.c2p(0, 1 / 6), axes.c2p(ROLLS, 1 / 6), color=MINT)
        label = MathTex(r"\tfrac{1}{6}", color=MINT, font_size=40).next_to(sixth, RIGHT)
        chance = MathTex(r"P(\text{six}) = \tfrac{1}{6}", color=MINT).next_to(self.die, RIGHT, 1.0)
        final = Text(f"share after {ROLLS:,} rolls: {share[-1]:.3f}", font_size=26, color=PEACH)
        final.next_to(axes, UP, 0.2)
        titles = axis_titles(axes, "rolls", "share of sixes")
        self.say(Write(chance))
        self.say(FadeOut(self.die, chance), Create(axes), FadeIn(titles), Create(sixth), FadeIn(label))
        self.say(Create(first), run_time=3)
        self.say(Create(rest), run_time=3)
        self.say(FadeIn(final), Indicate(label, color=PEACH))
        self.gone = [axes, titles, first, rest, sixth, label, final]

    def derivation(self) -> VGroup:
        board = grid().shift(LEFT * 3)
        self.say(FadeOut(*self.gone), Create(board), run_time=2)
        rule = MathTex(r"P = \frac{\text{pairs}}{36}", color=INK).shift(RIGHT * 3.2 + UP * 1.5)
        self.say(Write(rule))
        die = VGroup(*(die_face(f, 0.62) for f in FACES)).arrange(RIGHT, buff=0.06)
        die.shift(RIGHT * 3.2 + DOWN * 0.2)
        add = MathTex(r"\tfrac16 + \tfrac16 = \tfrac13", color=PEACH).next_to(die, DOWN, 0.4)
        self.say(
            FadeIn(die),
            die[4][0].animate.set_fill(PEACH, 0.45),
            die[5][0].animate.set_fill(PEACH, 0.45),
            Write(add),
        )
        never = Text("never both", font_size=28, color=GHOST).next_to(add, DOWN, 0.4)
        self.say(FadeIn(never), Indicate(die[4], color=INK), Indicate(die[5], color=INK))
        both = cells_where(board, lambda p: p == (6, 6))
        times = MathTex(r"\tfrac16 \times \tfrac16 = \tfrac{1}{36}", color=LAVENDER).move_to(add)
        self.say(FadeOut(die, add, never), both.animate.set_fill(LAVENDER, 0.8))
        self.say(Write(times))
        reminder = Text("birthdays need this one", font_size=28, color=PEACH).move_to(
            RIGHT * 3.2 + DOWN * 1.8
        )
        self.say(
            FadeOut(times, rule),
            both.animate.set_fill(opacity=0),
            FadeIn(reminder),
            Indicate(self.tag, color=PEACH),
        )
        complement = MathTex(r"P(\text{at least one}) = 1 - P(\text{none})", color=MINT, font_size=40)
        complement.move_to(RIGHT * 3.2 + DOWN * 2.6)
        self.say(Write(complement))
        self.reminder = reminder
        self.complement = complement
        return board

    def demonstration(self, board: VGroup) -> None:
        ask = MathTex(r"P(\text{at least one six})\,?", color=INK).shift(RIGHT * 3.2 + UP * 1.8)
        self.say(FadeOut(self.complement, self.reminder), Write(ask))
        wrong = MathTex(r"\tfrac16 + \tfrac16 = \tfrac13\ ?", color=GHOST).next_to(ask, DOWN, 0.4)
        self.say(Write(wrong))
        first = cells_where(board, lambda p: p[0] == 6)
        second = cells_where(board, lambda p: p[1] == 6)
        self.say(first.animate.set_fill(PEACH, 0.6), second.animate.set_fill(LAVENDER, 0.6))
        self.say(Indicate(cells_where(board, lambda p: p == (6, 6)), color=INK, scale_factor=1.4))
        none = cells_where(board, lambda p: 6 not in p)
        miss = MathTex(r"\tfrac56 \times \tfrac56 = \tfrac{25}{36}", color=GHOST).next_to(ask, DOWN, 0.4)
        self.say(
            FadeOut(wrong),
            first.animate.set_fill(opacity=0),
            second.animate.set_fill(opacity=0),
            none.animate.set_fill(PLATE, 0.9),
            Write(miss),
            hold=1.5,
        )
        value = float(at_least_one_six())
        answer = MathTex(rf"1 - \tfrac{{25}}{{36}} = \tfrac{{11}}{{36}} \approx {value:.3f}", color=PEACH)
        answer.next_to(miss, DOWN, 0.4)
        self.say(Write(answer))
        lit = cells_where(board, lambda p: 6 in p)
        count = Text(f"{pairs_with_a_six()} of 36 pairs", font_size=30, color=PEACH)
        count.next_to(answer, DOWN, 0.5)
        self.say(lit.animate.set_fill(PEACH, 0.6), FadeIn(count))
        self.shown = VGroup(board, ask, miss, answer, count)

    def birthdays(self) -> None:
        match = MathTex(r"P(\text{match}) = 1 - P(\text{no match})", color=MINT, font_size=40)
        match.to_edge(UP, buff=1.0).shift(LEFT)
        product = (
            MathTex(
                r"P(\text{no match}) =",
                r"\frac{365}{365}",
                r"\cdot",
                r"\frac{364}{365}",
                r"\cdot",
                r"\frac{363}{365}",
                r"\cdots",
                color=INK,
                font_size=40,
            )
            .next_to(match, DOWN, 0.4)
            .align_to(match, LEFT)
        )
        self.say(FadeOut(self.shown), self.tag.animate.set_color(PEACH), Write(match))
        self.say(Succession(Write(product[:4]), Indicate(product[3], color=PEACH)), run_time=3)
        self.say(Succession(Write(product[4:]), Indicate(product[5], color=PEACH)), run_time=3)
        self.say(Indicate(product, color=PEACH), Indicate(match, color=PEACH))
        axes = Axes(
            x_range=[0, 60, 10],
            y_range=[0, 1, 0.25],
            x_length=9,
            y_length=3,
            axis_config={"color": GHOST, "include_numbers": True, "font_size": 24},
        ).shift(DOWN * 1.6)
        curve = axes.plot(lambda n: birthday_match(round(n)), x_range=[1, 60, 1], color=PEACH)
        half = DashedLine(axes.c2p(0, 0.5), axes.c2p(60, 0.5), color=MINT)
        titles = axis_titles(axes, "people in the room", "P(match)")
        self.say(
            Create(axes), FadeIn(titles), Create(half), Create(curve), *self.mark(axes, 22, GHOST), run_time=3
        )
        answer = (
            Text("23 people", font_size=40, color=PEACH)
            .next_to(self.tag, DOWN, 0.4)
            .align_to(self.tag, RIGHT)
        )
        self.say(*self.mark(axes, 23, PEACH), FadeIn(answer))
        tip = Text('see "at least"? count the complement', font_size=36, color=MINT).move_to(
            LEFT * 2.5 + UP * 2.3
        )
        self.say(FadeOut(product, match), FadeIn(tip))
        self.gone = [axes, titles, curve, half, tip, *self.marks]

    def mark(self, axes: Axes, people: int, colour: object) -> tuple[FadeIn, FadeIn]:
        dot = Dot(axes.c2p(people, birthday_match(people)), color=colour)
        note = Text(f"{people}: {birthday_match(people):.3f}", font_size=26, color=colour)
        note.next_to(dot, DOWN + RIGHT if people == 23 else UP + LEFT, 0.15)
        self.marks = [*getattr(self, "marks", []), dot, note]
        return FadeIn(dot), FadeIn(note)

    def recap(self) -> None:
        points = [
            "A probability is a long-run share.",
            "Or: add, if exclusive.  And: multiply, if independent.",
            "At least one: 1 − P(none). Birthdays: 23.",
            "Check by listing the cases, or by simulating.",
        ]
        rows = VGroup(*(Text(p, font_size=32, color=INK) for p in points)).arrange(DOWN, aligned_edge=LEFT)
        rows.shift(DOWN * 0.3)
        more = Text("Page: the dice demo · Notebook: the exercises", font_size=28, color=PEACH)
        more.next_to(rows, DOWN, 0.8)
        self.say(FadeOut(*self.gone), FadeIn(rows[0]))
        for row in rows[1:]:
            self.say(FadeIn(row))
        self.say(FadeIn(more))
