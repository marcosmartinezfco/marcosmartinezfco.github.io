"""Step 2, How to tackle an interview question: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UP,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    FadeTransform,
    Indicate,
    Line,
    MathTex,
    Polygon,
    Rectangle,
    Square,
    Succession,
    Text,
    Transform,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene

SEED = 2026
STICKS = 800
SIDE = 4.4
CENTRE = RIGHT * 3.0 + DOWN * 0.2
STICK_AT = RIGHT * 3.0 + UP * 3.0
STICK_LEN = 5.6
BAR = 8.0
MOVES = ["Restate", "Guess", "Extreme case", "Draw it", "Symmetry", "Small cases", "Check"]


def makes_triangle(x: float, y: float) -> bool:
    """Each of the pieces x, y - x, 1 - y (sorted) must be under one half."""
    low, high = min(x, y), max(x, y)
    return max(low, high - low, 1 - high) < 0.5


def broken_sticks(count: int = STICKS, seed: int = SEED) -> np.ndarray:
    return np.random.default_rng(seed).random((count, 2))


def triangle_share(points: np.ndarray) -> float:
    return float(np.mean([makes_triangle(x, y) for x, y in points]))


def corner_area() -> Fraction:
    """The triangle x < 1/2, y > 1/2, y - x < 1/2 has two legs of one half."""
    return Fraction(1, 2) * Fraction(1, 2) * Fraction(1, 2)


def triangle_chance() -> Fraction:
    return 2 * corner_area()


def duel_split() -> tuple[Fraction, Fraction, Fraction]:
    """Alice wins the round, Bob wins the round, both miss and the game restarts."""
    six = Fraction(1, 6)
    return six, (1 - six) * six, (1 - six) ** 2


def alice_chance() -> Fraction:
    now, _, restart = duel_split()
    return now / (1 - restart)


def frac(value: Fraction) -> str:
    return rf"\tfrac{{{value.numerator}}}{{{value.denominator}}}"


def slash(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def square_point(x: float, y: float) -> np.ndarray:
    return CENTRE + np.array([(x - 0.5) * SIDE, (y - 0.5) * SIDE, 0])


def corner_polygon(corners: list[tuple[float, float]], colour: object) -> Polygon:
    shape = Polygon(*(square_point(x, y) for x, y in corners), color=colour, stroke_width=3)
    return shape.set_fill(colour, 0.3)


def stick(x: float, y: float) -> VGroup:
    """The stick broken at x and y, each piece in its own colour."""
    cuts = [0, min(x, y), max(x, y), 1]
    left = STICK_AT + LEFT * STICK_LEN / 2
    return VGroup(
        *(
            Line(left + RIGHT * STICK_LEN * a, left + RIGHT * STICK_LEN * b, color=c, stroke_width=10)
            for a, b, c in zip(cuts, cuts[1:], (MINT, PEACH, LAVENDER), strict=False)
        )
    )


def bar(width: float, left_edge: np.ndarray) -> VGroup:
    """One round of the duel as a bar split into Alice wins, Bob wins, restart."""
    cells, edge = VGroup(), left_edge
    for part, colour in zip(duel_split(), (MINT, LAVENDER, PEACH), strict=True):
        cell = Rectangle(width=width * float(part), height=width * 0.1, color=colour, stroke_width=3)
        cell.set_fill(colour, 0.35).move_to(edge + RIGHT * width * float(part) / 2)
        cells.add(cell)
        edge = edge + RIGHT * width * float(part)
    return cells


class InterviewMethod(LessonScene):
    def construct(self) -> None:
        self.add(Text("How to tackle an interview question", font_size=30, color=GHOST).to_corner(UL))
        self.work = VGroup()
        self.rows = VGroup(*(Text(f"{i + 1}  {m}", font_size=26, color=GHOST) for i, m in enumerate(MOVES)))
        self.rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(LEFT * 5.2 + DOWN * 0.3)
        self.note: Text | MathTex | None = None
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.duel()
        self.recap()

    def keep(self, *mobs: object) -> tuple[object, ...]:
        self.work.add(*mobs)
        return mobs

    def clear(self) -> FadeOut:
        gone = FadeOut(*self.work)
        self.work = VGroup()
        return gone

    def focus(self, index: int) -> list:
        return [r.animate.set_color(PEACH if j == index else GHOST) for j, r in enumerate(self.rows)]

    def swap(self, new: Text | MathTex) -> list:
        old, self.note = self.note, new
        self.work.add(new)
        return ([FadeOut(old)] if old is not None else []) + [FadeIn(new)]

    def question(self) -> None:
        first = Text("A puzzle you have never seen.\nWhat do you do?", font_size=44, color=INK)
        first.move_to(DOWN * 0.5)
        text = Text(
            "Break a stick at two random points.\nDo the three pieces\nmake a triangle?",
            font_size=40,
            color=INK,
        )
        text.move_to(DOWN * 0.5)
        whole = Line(
            STICK_AT + LEFT * STICK_LEN / 2, STICK_AT + RIGHT * STICK_LEN / 2, color=INK, stroke_width=10
        )
        self.stick = stick(0.35, 0.8)
        self.say(Write(first))
        self.say(
            FadeOut(first),
            Write(text),
            Succession(Create(whole), FadeTransform(whole, self.stick)),
            run_time=3,
        )
        self.say(FadeOut(text), FadeIn(self.rows))
        plan = Text("1  the stick\n2  a dice game", font_size=34, color=PEACH, line_spacing=1.3).move_to(
            CENTRE
        )
        self.say(FadeIn(plan), Indicate(self.stick, color=PEACH))
        self.keep(self.stick, plan)
        self.note = plan

    def intuition(self) -> None:
        both = MathTex(r"X, Y:\ \text{any point equally likely}", color=INK, font_size=38).move_to(CENTRE)
        self.say(*self.focus(0), *self.swap(both))
        half = MathTex(r"\text{every piece} < \tfrac12", color=MINT, font_size=44).move_to(CENTRE)
        self.say(*self.swap(half))
        guess = MathTex(r"\text{guess: } P < \tfrac12", color=PEACH, font_size=44).move_to(CENTRE)
        self.say(*self.focus(1), *self.swap(guess))
        extreme = Text("both breaks near one end", font_size=32, color=INK).move_to(CENTRE)
        self.say(*self.focus(2), *self.swap(extreme), Transform(self.stick, stick(0.1, 0.2)))
        none = Text("no triangle", font_size=36, color=PEACH).move_to(CENTRE)
        self.say(*self.swap(none), Indicate(self.stick[2], color=INK))

    def derivation(self) -> None:
        square = Square(SIDE, color=GHOST, stroke_width=3).move_to(CENTRE)
        labels = VGroup(
            Text("first break", font_size=22, color=GHOST).next_to(square, DOWN, 0.15),
            Text("second break", font_size=22, color=GHOST).rotate(np.pi / 2).next_to(square, LEFT, 0.15),
        )
        dot = self.dot = Dot(square_point(0.35, 0.8), color=INK)
        self.keep(square, labels, dot)
        self.say(
            *self.focus(3),
            FadeOut(self.note),
            Transform(self.stick, stick(0.35, 0.8)),
            Create(square),
            FadeIn(labels, dot),
        )
        self.say(square.animate.set_fill(PLATE, 0.6), Indicate(dot, color=PEACH))
        diagonal = DashedLine(square_point(0, 0), square_point(1, 1), color=MINT)
        self.keep(diagonal)
        self.say(*self.focus(4), Create(diagonal))
        rules = (
            MathTex(r"x < \tfrac12", r"y > \tfrac12", r"y - x < \tfrac12", color=INK, font_size=40)
            .arrange(DOWN, aligned_edge=LEFT)
            .move_to(LEFT * 1.4 + UP * 0.5)
        )
        self.keep(rules)
        self.say(Write(rules))
        corner = corner_polygon([(0, 0.5), (0.5, 0.5), (0.5, 1)], PEACH)
        self.keep(corner)
        self.say(FadeIn(corner))
        mirror = corner_polygon([(0.5, 0), (0.5, 0.5), (1, 0.5)], LAVENDER)
        total = MathTex(
            rf"2 \times {frac(corner_area())} = {frac(triangle_chance())}", color=PEACH, font_size=44
        )
        total.move_to(LEFT * 1.4 + DOWN * 1.6)
        self.keep(mirror, total)
        self.say(FadeIn(mirror), Write(total))

    def demonstration(self) -> None:
        points = broken_sticks()
        lit, unlit = VGroup(), VGroup()
        for x, y in points:
            (lit if makes_triangle(x, y) else unlit).add(Dot(square_point(x, y), radius=0.02, color=GHOST))
        self.keep(lit, unlit)
        self.say(*self.focus(6), FadeOut(self.dot), FadeIn(lit, unlit), run_time=2)
        self.say(lit.animate.set_color(PEACH))
        share = Text(f"{len(lit)} of {STICKS} lit: {triangle_share(points):.3f}", font_size=26, color=PEACH)
        share.move_to(LEFT * 1.4 + DOWN * 2.3)
        self.keep(share)
        self.say(FadeIn(share))
        verdict = MathTex(r"\tfrac14 < \tfrac12\ \checkmark", color=MINT, font_size=44).move_to(
            LEFT * 1.4 + DOWN * 3.1
        )
        self.keep(verdict)
        self.say(Write(verdict), Indicate(share, color=INK))

    def duel(self) -> None:
        turns = MathTex(r"A \to B \to A \to B \cdots", color=INK, font_size=48).move_to(CENTRE + UP * 1.5)
        self.say(self.clear(), FadeIn(turns), *self.focus(-1))
        ask = MathTex(r"P(\text{Alice wins}) = a", color=INK, font_size=44).move_to(CENTRE + DOWN * 0.3)
        self.say(Write(ask))
        guess = Text("guess: a little over a half", font_size=30, color=PEACH).next_to(ask, DOWN, 0.5)
        self.say(*self.focus(1), FadeIn(guess))
        extreme = Text("sixes certain: Alice always wins", font_size=30, color=GHOST).next_to(
            guess, DOWN, 0.4
        )
        self.say(*self.focus(2), FadeIn(extreme))
        self.keep(turns, ask, guess, extreme)
        self.one_round()
        self.solve()

    def one_round(self) -> None:
        left = LEFT * 1.5 + UP * 0.9
        cells = bar(BAR, left)
        now, other, restart = duel_split()
        tags = [
            MathTex(frac(part), font_size=34, color=c).next_to(cell, UP, 0.2)
            for part, c, cell in zip((now, other, restart), (MINT, LAVENDER, PEACH), cells, strict=True)
        ]
        names = [
            Text(name, font_size=24, color=c).next_to(cell, DOWN, 0.2)
            for name, c, cell in zip(("Alice", "Bob", "restart"), (MINT, LAVENDER, PEACH), cells, strict=True)
        ]
        self.say(self.clear(), *self.focus(5), Create(cells[0]), FadeIn(tags[0], names[0]), run_time=1.5)
        self.say(Create(cells[1]), FadeIn(tags[1], names[1]))
        inner = bar(BAR * float(restart), cells[2].get_left()).move_to(cells[2])
        self.say(Create(cells[2]), FadeIn(tags[2], names[2]), FadeIn(inner), run_time=1.5)
        self.keep(cells, *tags, *names, inner)
        self.inner = inner

    def solve(self) -> None:
        now, _, restart = duel_split()
        equation = MathTex(rf"a = {frac(now)} + {frac(restart)}\, a", color=INK, font_size=46)
        equation.move_to(CENTRE + DOWN * 1.5)
        self.say(Write(equation), Indicate(self.inner, color=INK))
        chance = alice_chance()
        solved = MathTex(
            rf"a = \frac{{{slash(now)}}}{{{slash(1 - restart)}}}"
            rf" = {frac(chance)} \approx {float(chance):.3f}",
            color=PEACH,
            font_size=46,
        ).move_to(CENTRE + DOWN * 2.8)
        self.keep(equation, solved)
        self.say(Write(solved))
        self.say(*self.focus(6), Indicate(solved, color=INK))

    def recap(self) -> None:
        points = [
            "Many puzzles are an area in a square.",
            "Simulate to know you are right.",
            "A restart gives a one-line equation.",
        ]
        rows = VGroup(*(Text(p, font_size=32, color=INK) for p in points)).arrange(DOWN, aligned_edge=LEFT)
        rows.move_to(RIGHT * 2.2 + UP * 0.8)
        more = Text("Page: the broken stick demo · Notebook: the exercises", font_size=26, color=PEACH)
        more.next_to(rows, DOWN, 0.8)
        self.say(self.clear(), *(r.animate.set_color(INK) for r in self.rows))
        self.say(FadeIn(rows[0]))
        self.say(FadeIn(rows[1]))
        self.say(FadeIn(rows[2]))
        self.say(FadeIn(more))
