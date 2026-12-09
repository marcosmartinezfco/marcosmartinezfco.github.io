"""Step 1, How to tackle an interview question: the video for the page here (see `script.md`)."""

from fractions import Fraction

import manim as mn
import numpy as np
from video_style import GHOST, INCORRECT, INK, LAVENDER, MINT, PEACH, LessonScene

SEED, RACES = 1, 800
MOVES = ("Restate", "Guess", "Small case", "Draw it", "Symmetry", "Work backwards", "Check")
USED = (0, 1, 2, 3, 6)  # the moves the coin race needs
CHAPTERS = ("The coin race", "Small case", "Check", "The routine")
LEAVES = ("HH", "HT", "TH", "TT")
COLUMN_X, TOP_Y, SLOT_DY = -5.2, 2.2, 0.62
WORK = mn.RIGHT * 1.4
USES = ("probability puzzles", "games you are asked to price", "brainteasers")
SOURCE = "Akuna Capital trader rounds · reported on Glassdoor"


def first_pattern(flips: str) -> str | None:
    """The pattern, HH or TH, that appears first in `flips`; None if neither has appeared yet."""
    for i in range(1, len(flips)):
        if flips[i] == "H":
            return "HH" if flips[i - 1] == "H" else "TH"
    return None


def leaf_winner(leaf: str) -> str:
    """Who wins a race that starts with these two flips: any tails hands it to TH."""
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


def tx(text: str, size: int = 28, colour: object = INK) -> mn.Text:
    return mn.Text(text, font_size=size, color=colour)


def mx(tex: str, size: int = 40, colour: object = INK) -> mn.MathTex:
    return mn.MathTex(tex, font_size=size, color=colour)


def side(who: str) -> object:
    return PEACH if who == "HH" else LAVENDER


def slot(i: int) -> mn.Text:
    return tx(f"{i + 1}  {MOVES[i]}", 26, GHOST).move_to(
        [COLUMN_X, TOP_Y - SLOT_DY * i, 0], aligned_edge=mn.LEFT
    )


def flip_row(seq: str, pair: int | None = None) -> tuple[mn.VGroup, mn.SurroundingRectangle | None]:
    """A row of flips; `pair` boxes the two flips from that index, coloured by who they complete."""
    row = mn.VGroup(*(tx(f, 48) for f in seq)).arrange(mn.RIGHT, buff=0.45).move_to(WORK + mn.UP * 1.2)
    if pair is None:
        return row, None
    who = first_pattern(seq[pair : pair + 2]) or "TH"
    return row, mn.SurroundingRectangle(row[pair : pair + 2], color=side(who), buff=0.15)


def tree() -> tuple[mn.VGroup, dict[str, mn.VGroup]]:
    """The four two-flip outcomes: per leaf its name, its chance and who wins from there."""
    top, lines, leaves = WORK + mn.UP * 2.4, mn.VGroup(), {}
    for a, dx in (("H", -2.2), ("T", 2.2)):
        mid = WORK + mn.RIGHT * dx + mn.UP * 1.2
        lines.add(mn.Line(top, mid, color=GHOST))
        for b, ddx in (("H", -0.9), ("T", 0.9)):
            end = mid + mn.RIGHT * ddx + mn.DOWN * 1.2
            lines.add(mn.Line(mid, end, color=GHOST))
            name = tx(a + b, 32).next_to(end, mn.DOWN, 0.15)
            chance = mx(r"\tfrac12 \cdot \tfrac12 = \tfrac14", 28).next_to(name, mn.DOWN, 0.2)
            who = leaf_winner(a + b)
            leaves[a + b] = mn.VGroup(
                name, chance, tx(f"{who} wins", 22, side(who)).next_to(chance, mn.DOWN, 0.2)
            )
    return lines, leaves


class InterviewMethod(LessonScene):
    def construct(self) -> None:
        self.work = mn.VGroup()
        self.tag: mn.Mobject | None = None
        self.slots = [slot(i) for i in range(len(MOVES))]
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.routine()
        self.answers()
        self.recap()

    def chapter(self, n: int) -> mn.Animation:
        new = tx(f"{n} · {CHAPTERS[n - 1]}", 20, GHOST).to_corner(mn.UL, buff=0.35)
        anim = mn.FadeIn(new, shift=mn.DOWN * 0.2) if self.tag is None else mn.FadeTransform(self.tag, new)
        self.tag = new
        return anim

    def clear(self) -> mn.Animation:
        gone, self.work = mn.FadeOut(self.work), mn.VGroup()
        return gone

    def move(self, i: int) -> list[mn.Animation]:
        """Slot move i into the column, lit; the moves already used fade back to ink."""
        lit = [
            self.slots[j].animate.set_color(INK) for j in USED if j != i and self.slots[j] in self.mobjects
        ]
        return [mn.FadeIn(self.slots[i].set_color(PEACH), shift=mn.RIGHT * 0.3), *lit]

    def question(self) -> None:
        ask = tx("Flip a fair coin until HH or TH appears.\nWhat is the chance HH comes first?", 38)
        source = tx(SOURCE, 20, GHOST).next_to(ask.shift(mn.UP * 1.2), mn.DOWN, 0.5)
        self.say(mn.Write(ask), mn.FadeIn(source), run_time=3)
        chips = mn.VGroup(tx("HH", 60, PEACH), tx("vs", 30, GHOST), tx("TH", 60, LAVENDER)).arrange(buff=0.6)
        chance = mx(r"P(HH \text{ first}) = \,?", 44, PEACH).next_to(chips.shift(mn.DOWN * 1.4), mn.DOWN, 0.5)
        self.say(mn.FadeIn(chips, shift=mn.UP * 0.2), mn.Write(chance), run_time=2)
        items = [tx(f"{i}   {c}", 30) for i, c in enumerate(CHAPTERS, start=1)]
        index = mn.VGroup(*items).arrange(mn.DOWN, buff=0.35, aligned_edge=mn.LEFT).move_to(mn.RIGHT * 3.4)
        game = mn.VGroup(ask, source, chips, chance)
        shrink = game.animate.scale(0.55).move_to(mn.LEFT * 3.2)
        self.say(shrink, mn.LaggedStart(*(mn.FadeIn(i, shift=mn.RIGHT * 0.3) for i in items), lag_ratio=0.25))
        self.work = mn.VGroup(game, index)

    def intuition(self) -> None:
        row, box = flip_row("HTTH", 2)
        stop = tx("TH appeared: TH wins, the game stops", 26, LAVENDER).next_to(row, mn.DOWN, 0.6)
        reveal = mn.LaggedStart(*(mn.FadeIn(f, shift=mn.DOWN * 0.2) for f in row), lag_ratio=0.4)
        self.say(self.clear(), self.chapter(1), reveal, mn.Create(box), mn.FadeIn(stop), run_time=3)
        self.say(*self.move(0))
        guess = mx(r"\text{guess: } P(HH \text{ first}) \approx \tfrac12", 44, PEACH).move_to(
            WORK + mn.DOWN * 1.4
        )
        self.say(*self.move(1), mn.FadeIn(guess, shift=mn.UP * 0.2))
        self.say(mn.Indicate(guess, color=PEACH), hold=0.3)
        self.work = mn.VGroup(row, box, stop)
        self.guess = guess

    def derivation(self) -> None:
        ask = mx(r"\text{when can } HH \text{ win?}", 40).move_to(WORK + mn.UP * 2.4)
        self.say(
            self.clear(), self.chapter(2), *self.move(2), mn.Write(ask), self.guess.animate.set_opacity(0.4)
        )
        row, box = flip_row("TTH", 1)
        tails = mn.Indicate(row[0], color=LAVENDER)
        self.say(mn.Succession(mn.FadeIn(row), tails, mn.Create(box)), run_time=2.5)
        sure = tx("a tails appears  →  TH wins", 28, LAVENDER).next_to(row, mn.DOWN, 0.7)
        needs = tx("HH needs  H H  first", 28, PEACH).next_to(sure, mn.DOWN, 0.4)
        self.say(mn.FadeIn(sure), mn.FadeIn(needs), run_time=2)
        lines, leaves = tree()
        names = [leaf[0] for leaf in leaves.values()]
        self.say(
            mn.FadeOut(ask, row, box, sure, needs, self.guess),
            *self.move(3),
            mn.Create(lines),
            mn.FadeIn(*names),
            run_time=2,
        )
        chances = [leaf[1] for leaf in leaves.values()]
        self.say(mn.LaggedStart(*map(mn.Write, chances), lag_ratio=0.2), run_time=2)
        hh = leaves["HH"]
        self.say(hh[0].animate.set_color(PEACH), mn.FadeIn(hh[2]))
        rest = [leaves[k] for k in LEAVES[1:]]
        total = mx(r"P(TH \text{ first}) = 3 \cdot \tfrac14 = \tfrac34", 40, LAVENDER).move_to(
            WORK + mn.DOWN * 2.6
        )
        self.say(
            *(v[0].animate.set_color(LAVENDER) for v in rest),
            mn.FadeIn(*(v[2] for v in rest)),
            mn.Write(total),
        )
        self.work = mn.VGroup(lines, *leaves.values(), total)

    def demonstration(self) -> None:
        win = hh_first_chance()
        found = mx(rf"P(HH \text{{ first}}) = \tfrac{{{win.numerator}}}{{{win.denominator}}}", 44, PEACH)
        found.move_to(WORK + mn.UP * 2.6 + mn.LEFT * 2.2)
        beside = self.guess.set_opacity(1).move_to(WORK + mn.UP * 2.6 + mn.RIGHT * 2.4)
        self.say(self.clear(), self.chapter(3), *self.move(6), mn.FadeIn(found), mn.FadeIn(beside))
        winners = simulated_races()
        spots = (
            WORK + mn.RIGHT * ((i % 40) - 19.5) * 0.14 + mn.UP * (1.6 - (i // 40) * 0.14)
            for i in range(RACES)
        )
        dots = mn.VGroup(*(mn.Dot(p, radius=0.045, color=GHOST) for p in spots))
        hh = mn.VGroup(*(d for d, w in zip(dots, winners, strict=True) if w == "HH"))
        self.say(
            mn.FadeIn(dots, lag_ratio=0.002),
            mn.LaggedStart(*(d.animate.set_color(PEACH) for d in hh)),
            run_time=3,
        )
        wins = len(hh)
        share = mx(rf"\tfrac{{{wins}}}{{{RACES}}} = {wins / RACES:g} \approx \tfrac14", 44, PEACH)
        self.say(mn.Write(share.move_to(WORK + mn.DOWN * 1.9)), run_time=1.5)
        cross = mn.Cross(self.guess, stroke_color=INCORRECT, stroke_width=6)
        self.say(mn.Create(cross), run_time=1.5)
        self.work = mn.VGroup(found, dots, share, self.guess, cross)

    def routine(self) -> None:
        used = mn.VGroup(*(self.slots[i] for i in USED))
        used.set_color(INK)  # at once: Indicate restores the colour it started from
        self.say(self.clear(), self.chapter(4), mn.Indicate(used, color=MINT), run_time=2)
        for i, note in ((4, "solve half"), (5, "start at the end")):
            tag = tx(note, 20, GHOST).next_to(self.slots[i], mn.RIGHT, 0.4)
            self.say(mn.FadeIn(self.slots[i].set_color(PEACH), shift=mn.RIGHT * 0.3), mn.FadeIn(tag))
            self.work.add(tag)
        column = mn.VGroup(*self.slots)
        title = tx("the routine, out loud", 30, PEACH)
        self.say(self.clear(), column.animate.set_color(INK).scale(1.25).move_to(mn.LEFT * 2.6), run_time=2)
        title.next_to(column, mn.UP, 0.5)
        why = (
            mn.VGroup(
                tx("a puzzle you have never seen", 24, GHOST),
                mx(r"\downarrow", 36, MINT),
                tx("a smaller one you can see", 24, MINT),
                tx("guess ↔ check: catch mistakes", 24, MINT),
            )
            .arrange(mn.DOWN, buff=0.2)
            .move_to(mn.RIGHT * 3.4 + mn.UP * 1.4)
        )
        why[-1].shift(mn.DOWN * 0.3)  # the guess-and-check pair sits apart from the arrow
        self.say(mn.FadeIn(title), mn.FadeIn(why[:3], shift=mn.UP * 0.2))
        self.say(mn.FadeIn(why[3], shift=mn.UP * 0.2), mn.Indicate(title, color=PEACH))
        uses = mn.VGroup(*(tx(u, 22, GHOST) for u in USES)).arrange(mn.DOWN, buff=0.25)
        uses.next_to(why, mn.DOWN, 0.9)
        self.say(
            mn.LaggedStart(*(mn.FadeIn(u, shift=mn.UP * 0.2) for u in uses), lag_ratio=0.4), run_time=2.5
        )
        self.work = mn.VGroup(title, why, uses)
        self.column = column

    def answers(self) -> None:
        back = self.column.animate.scale(0.8).move_to([COLUMN_X + self.column.width * 0.4, 0.3, 0])
        both = (
            mn.VGroup(
                mx(r"P(HH \text{ first}) = \tfrac14", 54, PEACH),
                mx(r"P(TH \text{ first}) = \tfrac34", 54, LAVENDER),
            )
            .arrange(mn.DOWN, buff=0.5)
            .move_to(WORK + mn.UP * 0.8)
        )
        self.say(self.clear(), back, mn.FadeIn(both, shift=mn.UP * 0.2), run_time=2)
        reason = tx("any tails hands the race to TH", 30).next_to(both, mn.DOWN, 0.8)
        self.say(mn.Write(reason), run_time=1.5)
        self.work = mn.VGroup(both, reason)

    def recap(self) -> None:
        lit = mn.Succession(*(mn.Indicate(s, color=PEACH, scale_factor=1.1) for s in self.slots))
        self.say(self.clear(), lit, run_time=4)
        aloud = tx("say every move out loud,\nthe wrong guess included", 32, PEACH).move_to(
            WORK + mn.UP * 0.4
        )
        where = tx("probability puzzles · games to price · brainteasers", 22, GHOST).next_to(
            aloud, mn.DOWN, 0.5
        )
        self.say(mn.FadeIn(aloud, where, shift=mn.UP * 0.2))
        more = tx("on the page: a broken stick · a dice race", 24, GHOST).to_edge(mn.DOWN, buff=0.6)
        self.say(mn.FadeIn(more, shift=mn.UP * 0.2), hold=0.3)
