"""Step 2, Work backwards from the end of the game: the video for the page here (see `script.md`)."""

from fractions import Fraction
from math import ceil, floor

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UP,
    Create,
    DashedLine,
    FadeIn,
    FadeOut,
    Indicate,
    MathTex,
    Rectangle,
    Succession,
    Text,
    Transform,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, LessonScene

COINS = 100
UNIT, BASE, BARX = 0.55, -2.2, -3.6
PANEL = RIGHT * 3.4 + UP * 0.6
LOW = DOWN * 1.4
RULES = ("each wants the most coins", "a tie passes", "same either way: votes no", "otherwise: overboard")
COLS = (-2.2, 0.6, 3.4, 6.0)


def value(rolls: int, faces: int) -> Fraction:
    """V_k: the game's worth with `rolls` left; keep a roll only if it beats a fresh try."""
    v = Fraction(faces + 1, 2)
    for _ in range(rolls - 1):
        v = sum(max(Fraction(x), v) for x in range(1, faces + 1)) / faces
    return v


def lowest_kept(rolls: int, faces: int) -> int:
    """With `rolls` >= 2 left, the smallest face worth keeping."""
    return floor(value(rolls - 1, faces)) + 1


def kept_sum(rolls: int, faces: int) -> int:
    return sum(range(lowest_kept(rolls, faces), faces + 1))


def pirate_split(pirates: int) -> list[int]:
    """Coins for each pirate, proposer first: buy the cheapest votes (payoff in the smaller game + 1)."""
    if pirates == 1:
        return [COINS]
    smaller = pirate_split(pirates - 1)
    votes = ceil(pirates / 2) - 1
    cheapest = sorted(range(len(smaller)), key=lambda i: (smaller[i], i))[:votes]
    rest = [smaller[i] + 1 if i in cheapest else 0 for i in range(len(smaller))]
    return [COINS - sum(rest), *rest]


def frac(v: Fraction) -> str:
    return rf"\tfrac{{{v.numerator}}}{{{v.denominator}}}" if v.denominator > 1 else str(v.numerator)


def mx(tex: str, size: int = 36, colour: object = INK) -> MathTex:
    return MathTex(tex, color=colour, font_size=size)


def tx(text: str, size: int = 30, colour: object = INK) -> Text:
    return Text(text, font_size=size, color=colour)


def numerator(rolls: int, faces: int) -> Fraction:
    """The top of the average: fresh tries at V_(k-1), plus the kept faces."""
    return (lowest_kept(rolls, faces) - 1) * value(rolls - 1, faces) + kept_sum(rolls, faces)


def average(rolls: int, faces: int, spell: bool = False) -> str:
    """The page's average, as said: the fresh tries, the kept faces (spelled out for d6), over the faces."""
    low, prev = lowest_kept(rolls, faces) - 1, value(rolls - 1, faces)
    kept = range(low + 1, faces + 1)
    top = " + ".join(map(str, kept)) if spell else str(kept_sum(rolls, faces))
    return rf"\frac{{{low} \cdot {frac(prev)} + {top}}}{{{faces}}}"


def equals(v: Fraction) -> str:
    """The value as a fraction and a decimal: `=` when the decimal is exact, `\\approx` when rounded."""
    exact = float(v) == float(f"{float(v):.4g}")
    return rf"{frac(v)} {'=' if exact else r'\approx'} {float(v):.4g}"


def worked(rolls: int, faces: int) -> str:
    """The result line: numerator over faces, then the value."""
    top, v = numerator(rolls, faces), value(rolls, faces)
    shown = float(v) if v.denominator == 1 else equals(v)
    return rf"= \frac{{{float(top):g}}}{{{faces}}} = {shown}"


class BackwardInduction(LessonScene):
    def construct(self) -> None:
        self.add(tx("Work backwards from the end", 30, GHOST).to_corner(UL))
        self.panel = VGroup()
        self.work = VGroup()
        self.question()
        self.intuition()
        self.derivation()
        self.table()
        self.pirates()
        self.answers()
        self.recap()

    def swap(self, *new: object, at: object = PANEL) -> list:
        old, self.panel = self.panel, VGroup(*new).arrange(DOWN, buff=0.4).move_to(at)
        return [FadeOut(old), FadeIn(self.panel)]

    def clear(self) -> FadeOut:
        gone = FadeOut(self.panel, *self.work)
        self.panel, self.work = VGroup(), VGroup()
        return gone

    def bars(self, keep_above: Fraction | None, lift: Fraction | None = None) -> VGroup:
        out = VGroup()
        for f in range(1, 7):
            x, h = BARX + (f - 3.5) * 0.8, f * UNIT
            colour = INK if keep_above is None else MINT if f > keep_above else GHOST
            rect = Rectangle(width=0.55, height=h, color=colour, stroke_width=3).set_fill(colour, 0.3)
            rect.move_to([x, BASE + h / 2, 0])
            gap = max(float(lift or 0) - f, 0) * UNIT + 0.001
            raise_ = Rectangle(width=0.55, height=gap, stroke_width=0).set_fill(PEACH, 0.4)
            out.add(VGroup(rect, raise_.move_to([x, BASE + h + gap / 2, 0])))
        return out

    def level(self, v: Fraction) -> VGroup:
        y = BASE + float(v) * UNIT
        line = DashedLine([BARX - 2.6, y, 0], [BARX + 2.6, y, 0], color=PEACH)
        return VGroup(line, mx(frac(v), 30, PEACH).next_to(line, RIGHT, 0.15))

    def question(self) -> None:
        ask = tx("Roll a die.\nMay roll once more.\nWhat is the game worth?", 42).move_to(UP * 0.3)
        self.say(Write(ask), hold=0.5)
        more = tx("three rolls?   twenty sides?", 38, PEACH).move_to(DOWN * 1.8)
        self.say(FadeIn(more))
        arrow = mx(r"\text{end} \;\longrightarrow\; \text{start}", 44, PEACH).move_to(UP * 0.3)
        self.say(FadeOut(ask, more), Write(arrow))
        plan = tx("six sides  ·  twenty sides  ·  pirates", 34).move_to(DOWN * 1.5)
        self.say(FadeIn(plan))
        self.work.add(arrow, plan)

    def intuition(self) -> None:
        self.start = self.bars(None)
        self.nums = VGroup(
            *(tx(str(f), 24, GHOST).move_to([BARX + (f - 3.5) * 0.8, BASE - 0.3, 0]) for f in range(1, 7))
        )
        self.mean = self.level(Fraction(7, 2))
        self.say(self.clear(), FadeIn(self.start, self.nums), Create(self.mean), run_time=1.5, hold=0.5)
        self.say(
            *self.swap(tx("see a face: keep it, or roll again", 30)), Indicate(self.start[4], color=PEACH)
        )
        again = mx(r"\text{roll again} = \tfrac72", 36, PEACH)
        self.say(*self.swap(again), Indicate(self.mean, color=PEACH))
        rule = VGroup(tx("keep 4, 5, 6", 30, MINT), tx("roll again on 1, 2, 3", 30, GHOST))
        self.say(*self.swap(*rule), Transform(self.start, self.bars(Fraction(7, 2))))
        idea = tx("a fresh try =\nthe game that is left", 32, PEACH)
        self.say(*self.swap(idea), Indicate(self.mean, color=PEACH))

    def derivation(self) -> None:
        lifted = self.bars(Fraction(7, 2), lift=Fraction(7, 2))
        self.say(
            *self.swap(mx(r"1, 2, 3 \to \tfrac72", 40, PEACH), tx("4, 5, 6 stay", 30)),
            Transform(self.start, lifted),
        )
        v2 = mx(rf"\text{{2 rolls}} = {average(2, 6, spell=True)}", 36)
        done = mx(worked(2, 6), 36, PEACH)
        self.say(*self.swap(v2))
        self.say(*self.swap(v2.copy(), done), Indicate(self.start, color=PEACH))
        rule = VGroup(
            mx(r"V_k = E[\max(X,\, V_{k-1})]", 40, PEACH),
            tx("average of the larger of\nthe roll and a fresh try", 26, GHOST),
        )
        self.say(*self.swap(*rule))
        t3 = value(2, 6)
        self.say(
            *self.swap(tx("3 rolls: first roll,\nkeep 5 or 6", 32, MINT)),
            Transform(self.start, self.bars(t3, lift=t3)),
            Transform(self.mean, self.level(t3)),
        )
        self.say(
            *self.swap(mx(rf"V_3 = {average(3, 6, spell=True)}", 36), mx(worked(3, 6), 36, PEACH)), hold=0.5
        )
        back = self.bars(Fraction(7, 2), lift=Fraction(7, 2))
        second = VGroup(tx("first roll: keep 5, 6", 30, MINT), tx("second roll: keep 4 or more", 30, PEACH))
        self.say(
            *self.swap(*second),
            Succession(Transform(self.start, back), Indicate(self.start[3], color=PEACH)),
            Transform(self.mean, self.level(Fraction(7, 2))),
        )

    def cell(self, row: int, col: int, v: Fraction) -> MathTex:
        label = mx(equals(v) if v.denominator > 1 else str(v), 30, INK if row else MINT)
        return label.move_to([COLS[col], 1.2 - row * 1.1, 0])

    def table(self) -> None:
        heads = VGroup(*(mx(rf"V_{k + 1}", 32, GHOST).move_to([COLS[k], 2.3, 0]) for k in range(4)))
        names = VGroup(
            tx("d6", 32, MINT).move_to([-5.2, 1.2, 0]), tx("d20", 32, PEACH).move_to([-5.2, 0.1, 0])
        )
        six = VGroup(*(self.cell(0, k, value(k + 1, 6)) for k in range(3)))
        gone = self.clear()
        self.work.add(heads, names, six)
        self.say(gone, FadeOut(self.start, self.nums, self.mean), FadeIn(heads, names, six), hold=0.5)
        self.say(self.fill(1), hold=0.5)
        for rolls in (2, 3):
            keep = tx(f"keep {lowest_kept(rolls, 20)} to 20: they add up to {kept_sum(rolls, 20)}", 30)
            self.say(*self.swap(keep, at=LOW), hold=0.5)
            self.say(
                *self.swap(mx(rf"V_{rolls} = {average(rolls, 20)}", 36), at=LOW), self.fill(rolls), hold=1.0
            )
        gaps = [float(value(k + 1, 20) - value(k, 20)) for k in (1, 2, 3)]
        more = tx("gains:  " + "   ".join(f"+{g:.2f}" for g in gaps), 30, GHOST)
        self.say(*self.swap(more, at=LOW), self.fill(4), hold=0.5)

    def fill(self, rolls: int) -> FadeIn:
        cell = self.cell(1, rolls - 1, value(rolls, 20)).set_color(PEACH)
        self.work.add(cell)
        return FadeIn(cell)

    def board_row(self, pirates: int) -> VGroup:
        y = 1.3 - 0.7 * (pirates - 1)
        split = pirate_split(pirates)
        cells = [
            tx(f"{c}", 30, PEACH if i == 0 else MINT if c else GHOST).move_to([-3.2 + i * 1.1, y, 0])
            for i, c in enumerate(split)
        ]
        return VGroup(tx(f"{pirates}", 26, GHOST).move_to([-5.2, y, 0]), *cells)

    def pirates(self) -> None:
        title = tx("5 pirates, 100 coins:\nthe senior one proposes, all vote", 30, INK).move_to(
            UP * 2.65 + RIGHT * 1.6
        )
        rows = [self.board_row(n) for n in range(1, 6)]
        heads = VGroup(
            tx("pirates", 22, GHOST).move_to([-5.2, 1.95, 0]),
            tx("proposer first →", 22, GHOST).move_to([-2.1, 1.95, 0]),
        )
        self.say(self.clear(), FadeOut(self.panel), FadeIn(title, heads), hold=0.5)
        rules = VGroup(*(tx(t, 26, GHOST) for t in RULES)).arrange(DOWN, aligned_edge=LEFT)
        rules.move_to(RIGHT * 4.2 + UP * 0.6)
        self.say(FadeIn(rules), hold=0.5)
        self.say(FadeIn(rows[0]), FadeIn(rows[1]), hold=0.5)
        self.say(FadeIn(rows[2]), hold=0.5)
        self.say(FadeIn(rows[3]), hold=0.5)
        ones = VGroup(rows[4][3], rows[4][5])
        self.say(Succession(FadeIn(rows[4]), Indicate(ones, color=INK)), hold=1.0)
        price = tx("price of a vote =\nsmaller-game payoff + 1", 28, PEACH).move_to(RIGHT * 4.2 + DOWN * 1.2)
        self.say(FadeIn(price), Indicate(rows[4], color=INK), hold=0.5)
        self.work.add(title, rules, price, heads, *rows)

    def answers(self) -> None:
        v3 = value(3, 6)
        rows = (
            VGroup(
                mx(rf"\text{{d6, 2 rolls: keep 4 or more}} \;\Rightarrow\; {frac(value(2, 6))}", 38),
                mx(
                    rf"\text{{d6, 3 rolls: 5+, then 4+}} \;\Rightarrow\; {frac(v3)} \approx {float(v3):.3f}",
                    34,
                ),
                mx(
                    rf"\text{{d20, 3 rolls}} \;\Rightarrow\; {frac(value(3, 20))} = {float(value(3, 20))}",
                    38,
                    PEACH,
                ),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.6)
            .move_to(UP * 0.3)
        )
        self.say(self.clear(), FadeIn(rows[0]))
        self.say(FadeIn(rows[1]), hold=0.5)
        self.say(FadeIn(rows[2]))
        self.work.add(rows)

    def recap(self) -> None:
        points = [
            "last decision first,\nthen work back",
            "keep a roll that beats\nthe game that is left",
            "players: price =\nsmaller-game payoff + 1",
        ]
        cards = (
            VGroup(*(tx(p, 30, c) for p, c in zip(points, (INK, MINT, LAVENDER), strict=True)))
            .arrange(DOWN, buff=0.5)
            .move_to(UP * 0.4)
        )
        self.say(self.clear(), FadeIn(cards[0]))
        self.say(FadeIn(cards[1]))
        self.say(FadeIn(cards[2]))
        more = tx("Page: two more variants and the problems · Drill: every number", 26, PEACH)
        self.say(FadeIn(more.move_to(DOWN * 2.4)))
        self.wait(1)  # the 15 fps preview drifts a frame or two behind the subtitles
