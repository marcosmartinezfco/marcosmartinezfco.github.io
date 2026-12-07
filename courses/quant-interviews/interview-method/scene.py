"""Step 1, How to tackle an interview question: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from itertools import pairwise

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
    Indicate,
    Line,
    MathTex,
    Polygon,
    Rectangle,
    Square,
    Succession,
    Text,
    VGroup,
    VMobject,
    Wait,
    Write,
)
from video_style import GHOST, INCORRECT, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene

SEED = 1
RACES = 800
SIDE = 4.4
CENTRE = RIGHT * 3.0 + DOWN * 0.2
STICK_AT = RIGHT * 3.0 + UP * 3.0
STICK_LEN = 5.6
BAR = 7.0
MOVES = ["Restate", "Guess", "Small case", "Draw it", "Symmetry", "Work backwards", "Check"]
LEAVES = ("HH", "HT", "TH", "TT")
RULE = r"\text{each piece} < \text{the other two}\\ \text{pieces add to 1, so each} < \tfrac12"
EDGES = (
    (((0.5, 0.5), (0.5, 1)), r"x = \tfrac12", RIGHT),
    (((0, 0.5), (0.5, 0.5)), r"y = \tfrac12", DOWN),
    (((0, 0.5), (0.5, 1)), r"y - x = \tfrac12", LEFT),
)


def first_pattern(flips: str) -> str | None:
    """The pattern, HH or TH, that appears first in `flips`; None if neither has appeared yet."""
    for i in range(1, len(flips)):
        if flips[i] == "H":
            return "HH" if flips[i - 1] == "H" else "TH"
    return None


def leaf_winner(leaf: str) -> str:
    return "HH" if leaf == "HH" else "TH"


def hh_first_chance() -> Fraction:
    return Fraction(sum(leaf_winner(leaf) == "HH" for leaf in LEAVES), len(LEAVES))


def simulated_races(count: int = RACES, seed: int = SEED) -> list[str]:
    rng = np.random.default_rng(seed)
    winners = []
    for _ in range(count):
        flips = ""
        while (winner := first_pattern(flips)) is None:
            flips += "HT"[int(rng.integers(2))]
        winners.append(winner)
    return winners


def triangle_chance() -> Fraction:
    return 2 * Fraction(1, 2) ** 3


def duel_split(bob_dice: int = 1) -> tuple[Fraction, Fraction, Fraction]:
    six = Fraction(1, 6)
    bob_miss = (1 - six) ** bob_dice
    return six, (1 - six) * (1 - bob_miss), (1 - six) * bob_miss


def alice_chance(bob_dice: int = 1) -> Fraction:
    now, _, restart = duel_split(bob_dice)
    return now / (1 - restart)


def frac(value: Fraction) -> str:
    return rf"\tfrac{{{value.numerator}}}{{{value.denominator}}}"


def words(s: str, size: int = 30, colour: object = INK) -> Text:
    return Text(s, font_size=size, color=colour)


def tex(s: str, size: int = 44, colour: object = INK) -> MathTex:
    return MathTex(s, font_size=size, color=colour)


def at(mob: VMobject, x: float, y: float) -> VMobject:
    return mob.move_to(spot(x, y))


def spot(x: float, y: float) -> np.ndarray:
    return CENTRE + RIGHT * x + UP * y


def square_point(x: float, y: float) -> np.ndarray:
    return spot((x - 0.5) * SIDE, (y - 0.5) * SIDE)


def corner(points: list[tuple[float, float]], colour: object) -> Polygon:
    return Polygon(*(square_point(*p) for p in points), color=colour, stroke_width=3).set_fill(colour, 0.3)


def stick(x: float, y: float) -> VGroup:
    """The stick broken at x and y, each piece in its own colour."""
    left, cuts = STICK_AT + LEFT * STICK_LEN / 2, [0, min(x, y), max(x, y), 1]
    pieces = zip(pairwise(cuts), (MINT, PEACH, LAVENDER), strict=True)
    return VGroup(
        *(
            Line(left + RIGHT * STICK_LEN * a, left + RIGHT * STICK_LEN * b, color=c, stroke_width=10)
            for (a, b), c in pieces
        )
    )


def flips(seq: str, marked: int, colour: object) -> VGroup:
    row = (words(f, 48, colour if i >= len(seq) - marked else GHOST) for i, f in enumerate(seq))
    return VGroup(*row).arrange(RIGHT, buff=0.4).move_to(spot(0, 1.4))


def tree() -> tuple[VGroup, dict[str, VGroup]]:
    lines, leaves = VGroup(), {}
    for a, sx in (("H", -2.0), ("T", 2.0)):
        lines.add(Line(spot(0, 2.7), spot(sx, 1.3), color=GHOST))
        for b, dx in (("H", -0.8), ("T", 0.8)):
            lines.add(Line(spot(sx, 1.3), spot(sx + dx, 0), color=GHOST))
            win = leaf_winner(a + b)
            label = words(a + b, 34, GHOST).move_to(spot(sx + dx, -0.1))
            chance = tex(frac(Fraction(1, 4)), 30).next_to(label, DOWN, 0.25)
            who = words(f"{win} wins", 22, PEACH if win == "HH" else LAVENDER).next_to(chance, DOWN, 0.2)
            leaves[a + b] = VGroup(label, chance, who)
    return lines, leaves


def round_bar(bob_dice: int, left_edge: np.ndarray) -> VGroup:
    """One round of the duel as a bar: per part (Alice wins, Bob wins, restart) its cell, tag and name."""
    parts, edge = VGroup(), left_edge
    for part, c, name in zip(
        duel_split(bob_dice), (MINT, LAVENDER, PEACH), ("Alice", "Bob", "restart"), strict=True
    ):
        wide = BAR * float(part)
        cell = Rectangle(width=wide, height=BAR * 0.1, color=c, stroke_width=3).set_fill(c, 0.35)
        cell.move_to(edge + RIGHT * wide / 2)
        tag, label = (
            tex(frac(part), 34, c).next_to(cell, UP, 0.2),
            words(name, 24, c).next_to(cell, DOWN, 0.2),
        )
        parts.add(VGroup(cell, tag, label))
        edge = edge + RIGHT * wide
    return parts


class InterviewMethod(LessonScene):
    def construct(self) -> None:
        self.add(words("How to tackle an interview question", 30, GHOST).to_corner(UL))
        self.work = VGroup()
        self.rows = VGroup(*(words(f"{i + 1}  {m}", 24, GHOST) for i, m in enumerate(MOVES)))
        self.rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(LEFT * 5.0 + DOWN * 0.3)
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.stick_puzzle()
        self.duel()
        self.recap()

    def clear(self) -> FadeOut:
        gone, self.work = FadeOut(*self.work), VGroup()
        return gone

    def focus(self, index: int) -> list:
        return [r.animate.set_color(PEACH if j == index else GHOST) for j, r in enumerate(self.rows)]

    def question(self) -> None:
        text = words("Flip a fair coin until HH or TH appears.\nWhat is the chance HH comes first?", 38)
        source = words("Akuna Capital trader rounds · reported on Glassdoor", 24, GHOST)
        self.say(Write(text.move_to(UP * 0.6)), run_time=2)
        self.say(FadeIn(source.next_to(text, DOWN, 0.6)))
        steps = (Wait(2.4), *(Indicate(r, color=PEACH) for r in self.rows))
        self.say(Succession(FadeOut(text, source), FadeIn(self.rows), *steps), run_time=12)

    def intuition(self) -> None:
        row, say = flips("HTTH", 2, LAVENDER), self.say
        say(*self.focus(0), FadeIn(row))
        guess = tex(r"\text{guess: } P(HH) \approx \tfrac12", 44, PEACH).move_to(CENTRE)
        say(*self.focus(1), FadeIn(guess))
        start, only = flips("HH", 2, PEACH), words("HH wins only if it starts the game", 30, PEACH)
        say(*self.focus(2), FadeOut(row, guess), FadeIn(start, at(only, 0, -0.6)))
        late, gone = flips("TTH", 2, LAVENDER), words("a T has appeared: HH can no longer win", 30)
        say(FadeOut(start, only), FadeIn(late, at(gone, 0, -0.6)))
        self.work.add(late, gone)

    def derivation(self) -> None:
        lines, leaves = tree()
        heads = leaves["HH"]
        names = FadeIn(*(v[0] for v in leaves.values()))
        self.say(*self.focus(3), self.clear(), Create(lines), names, run_time=2)
        self.work.add(lines, *leaves.values())
        self.say(heads[0].animate.set_color(PEACH), FadeIn(heads[1], heads[2]))
        rest = [leaves[k] for k in ("HT", "TH", "TT")]
        self.say(*(v[0].animate.set_color(LAVENDER) for v in rest), FadeIn(*(p for v in rest for p in v[1:])))
        win = hh_first_chance()
        both = tex(rf"P(HH) = {frac(win)},\quad P(TH) = {frac(1 - win)}", 44, PEACH)
        self.work.add(both)
        self.say(Write(at(both, 0, -2.5)))

    def demonstration(self) -> None:
        winners = simulated_races()
        pos = (spot(((i % 50) - 24.5) * 0.11, 1.5 - (i // 50) * 0.11) for i in range(RACES))
        dots = VGroup(*(Dot(p, radius=0.04, color=GHOST) for p in pos))
        wins = VGroup(*(d for d, who in zip(dots, winners, strict=True) if who == "HH"))
        self.say(*self.focus(6), self.clear(), FadeIn(dots), run_time=2)
        share = at(words(f"HH won {len(wins)} of {RACES}: {len(wins) / RACES:.3f}", 28, PEACH), 0, -0.7)
        wrong = at(tex(r"\text{guess } \tfrac12 \times", 40, INCORRECT), 0, -1.5)
        advice = at(words("be methodical · communicate\ncorrect mistakes · ask why", 24), 0, -2.4)
        self.work.add(dots, share, wrong, advice)
        self.say(wins.animate.set_color(PEACH), FadeIn(share, wrong))
        self.say(FadeIn(advice), Indicate(wrong, color=INK))

    def stick_puzzle(self) -> None:
        ask = at(words("Break a stick at two random points.\nDo the pieces make a triangle?", 34), 0, -0.3)
        self.stick = stick(0.35, 0.8)
        self.say(self.clear(), Write(ask), FadeIn(self.stick), run_time=3)
        half = at(tex(RULE, 36, MINT), 0, -0.3)
        self.say(*self.focus(0), FadeOut(ask), FadeIn(half))
        square = Square(SIDE, color=GHOST, stroke_width=3).set_fill(PLATE, 0.6).move_to(CENTRE)
        labels = words("x: first break →   y: second break ↑", 22, GHOST).next_to(square, DOWN, 0.15)
        dot = Dot(square_point(0.35, 0.8), color=INK)
        self.say(*self.focus(3), FadeOut(half), Create(square), FadeIn(labels, dot))
        edges = VGroup()
        for (a, b), text, side in EDGES:
            edge = DashedLine(square_point(*a), square_point(*b), color=MINT)
            edges.add(edge, tex(text, 26, MINT).next_to(edge, side, 0.1))
        mine = corner([(0, 0.5), (0.5, 0.5), (0.5, 1)], PEACH)
        mirror = corner([(0.5, 0), (0.5, 0.5), (1, 0.5)], LAVENDER)
        eighth = frac(triangle_chance() / 2)
        total = at(tex(rf"2 \times {eighth} = {frac(triangle_chance())}", 44, PEACH), -4.0, -0.8)
        self.work.add(ask, self.stick, half, square, labels, dot, edges, mine, mirror, total)
        self.say(*self.focus(4), Succession(*(FadeIn(edges[k : k + 2]) for k in (0, 2, 4))), run_time=6)
        self.say(Succession(FadeIn(mine), FadeIn(mirror), Write(total)), run_time=4)

    def duel_view(self, bob_dice: int) -> tuple[VGroup, MathTex, MathTex]:
        now, _, restart = duel_split(bob_dice)
        equation = MathTex("a =", frac(now), "+", frac(restart), r"\,a", font_size=46, color=INK)
        chance = alice_chance(bob_dice)
        solved = tex(rf"a = {frac(chance)} \approx {float(chance):.3f}", 46, PEACH)
        bar = round_bar(bob_dice, LEFT * 0.8 + UP * 0.4)
        return bar, equation.move_to(spot(0, -1.4)), solved.move_to(spot(0, -2.5))

    def duel(self) -> None:
        turns = tex(r"A \to B \to A \to B \cdots", 48).move_to(spot(0, 3.1))
        ask = tex(r"P(\text{Alice wins}) = a", 44).move_to(spot(0, 2.3))
        self.say(self.clear(), FadeIn(turns), Write(ask), *self.focus(-1))
        bar, equation, solved = view = self.duel_view(1)
        self.work.add(turns, ask)
        self.say(*self.focus(2), FadeIn(bar[0], bar[1]), run_time=4)
        self.say(FadeIn(bar[2]), run_time=2)
        self.say(Succession(Indicate(bar[2], color=INK), Write(equation), Write(solved)), run_time=5)
        rule = words("Bob rolls two dice: a six on either wins", 28, LAVENDER).move_to(spot(0, -0.7))
        bar, equation, solved = new = self.duel_view(2)
        self.work.add(*new, rule)
        show = Succession(FadeIn(bar, equation, rule), Indicate(equation[3], color=INK))
        self.say(FadeOut(*view), show, run_time=3, hold=0.4)
        self.say(Write(solved))
        answer = tex(rf"P(HH\ \text{{first}}) = {frac(hh_first_chance())}", 54, PEACH).move_to(spot(0, 0.6))
        self.say(self.clear(), *(r.animate.set_color(INK) for r in self.rows), Write(answer))
        self.work.add(answer)

    def recap(self) -> None:
        points = (
            "Say it out loud.",
            "Look past the first flips.",
            "A restart: one equation.",
            "Change one rule.",
        )
        rows = at(VGroup(*(words(p, 32) for p in points)).arrange(DOWN, aligned_edge=LEFT), -0.8, 0.8)
        more = words("Page: the broken stick demo · Drill: the exercises", 26, PEACH).next_to(rows, DOWN, 0.8)
        lit = Succession(*(Indicate(r, color=PEACH) for r in self.rows))
        self.say(self.clear(), lit, FadeIn(rows[0]), run_time=5)
        for line in (*rows[1:], more):
            self.say(FadeIn(line))
        self.wait(0.5)
