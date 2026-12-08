"""Step 13, Expected value: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from itertools import product
from pathlib import Path

from manim import (
    DOWN,
    LEFT,
    ORIGIN,
    PI,
    RIGHT,
    UL,
    UP,
    AnimationGroup,
    FadeIn,
    FadeOut,
    Group,
    LaggedStart,
    MathTex,
    Rectangle,
    Square,
    Succession,
    Text,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene
from voice_track import script_lines

D4, D6, DICE = 4, 6, 3
FOUR, SIX = range(1, D4 + 1), range(1, D6 + 1)
OUTCOMES = D4**DICE
CELL, GRID_AT, PANEL = 0.8, LEFT * 3.6 + UP * 0.3, RIGHT * 3.7


def e_die(m: int) -> Fraction:
    """The average of a fair m-sided die."""
    return Fraction(m + 1, 2)


def e_two_dice() -> Fraction:
    return Fraction(sum(a + b for a, b in product(FOUR, FOUR)), D4**2)


def tail_count(k: int) -> int:
    """Outcomes of three d4 whose highest is at least k: all but those with every die below k."""
    return OUTCOMES - (k - 1) ** DICE


def count_highest(k: int) -> int:
    """Outcomes of three d4 whose highest is exactly k, by listing all sixty-four."""
    return sum(1 for roll in product(FOUR, repeat=DICE) if max(roll) == k)


def e_highest_by_tail() -> Fraction:
    return Fraction(sum(tail_count(k) for k in FOUR), OUTCOMES)


def e_highest_by_listing() -> Fraction:
    return Fraction(sum(k * count_highest(k) for k in FOUR), OUTCOMES)


def e_die_by_tail() -> Fraction:
    return sum((Fraction(D6 + 1 - k, D6) for k in SIX), Fraction(0))


def e_reciprocal() -> Fraction:
    """LOTUS: a die paying one over the face."""
    return sum((Fraction(1, f * D6) for f in SIX), Fraction(0))


def frac(f: Fraction) -> str:
    return rf"\frac{{{f.numerator}}}{{{f.denominator}}}"


def over(n: int, d: int) -> str:
    """A fraction left unreduced, as it is said."""
    return rf"\frac{{{n}}}{{{d}}}"


def plus(parts: list[str]) -> str:
    return " + ".join(parts)


def texts() -> dict[str, str]:
    """Every formula that carries a computed number, as maths source."""
    half, inverse = frac(e_die(D6)), 1 / e_die(D6)
    cells = ",\\ ".join(str(2 * a) for a in FOUR)
    d6_terms = plus([over(D6 + 1 - k, D6) for k in SIX])
    pays = plus([over(1, f) for f in SIX])
    counts = ",\\ ".join(str(count_highest(k)) for k in FOUR)
    tails, tail_all = plus([str(tail_count(k)) for k in FOUR]), over(sum(map(tail_count, FOUR)), OUTCOMES)
    weighted = plus([str(k * count_highest(k)) for k in FOUR])
    listed = sum(k * count_highest(k) for k in FOUR)
    return {
        "d4": rf"\text{{d4: }} \frac{{1+2+3+4}}{{4}} = {frac(e_die(D4))}",
        "d6": rf"\text{{d6: }} {half} \qquad 2 \cdot {half} + 1 = {2 * e_die(D6) + 1}",
        "outcomes": rf"\text{{three d4: }} {D4}^3 = {OUTCOMES}\ \text{{outcomes}}",
        "x_part": rf"x\text{{ part: }} \frac14(1+2+3+4) = {frac(e_two_dice() / 2)}",
        "avg5": rf"{frac(e_two_dice() / 2)} + {frac(e_two_dice() / 2)} = {e_two_dice()}",
        "diag": rf"{cells}:\ \text{{average }} {2 * e_die(D4)}",
        "d6_tail": rf"{d6_terms} = {over(sum(D6 + 1 - k for k in SIX), D6)} = {frac(e_die_by_tail())}",
        "tails": rf"\frac{{{tails}}}{{64}} = {tail_all} = {frac(e_highest_by_tail())}",
        "counts": rf"\text{{exactly }} k:\ k^3-(k-1)^3 \to {counts}",
        "listing": rf"\frac{{{weighted}}}{{64}} = {over(listed, 64)}",
        "pays": rf"{pays}\quad \text{{each with chance }} \frac{{1}}{{6}}",
        "lotus": rf"\frac16\left({pays}\right) = {frac(sum(Fraction(1, f) for f in SIX))} \cdot \frac16"
        rf" = {frac(e_reciprocal())} \approx {float(e_reciprocal()):.3f}",
        "inverse": rf"g(E[X]) = \frac{{1}}{{7/2}} = {frac(inverse)} \approx {float(inverse):.3f}",
        "sum": rf"\text{{sum: }} 3 \cdot {frac(e_die(D4))} = {frac(DICE * e_die(D4))}",
        "highest": rf"\text{{highest: }} \frac{{{tails}}}{{64}} = {frac(e_highest_by_tail())}",
        "said": rf"{float(DICE * e_die(D4)):g} \qquad {float(e_highest_by_tail())}",
    }


def cell_at(a: int, b: int) -> object:
    return GRID_AT + RIGHT * (a - 2.5) * CELL + UP * (b - 2.5) * CELL


def highlight(which: str, colour: object) -> VGroup:
    keep = [p for p in product(FOUR, FOUR) if (p[0] == 1 if which == "column" else p[0] == p[1])]
    return VGroup(*(Square(CELL, stroke_width=0).set_fill(colour, 0.55).move_to(cell_at(*p)) for p in keep))


def build_grid() -> VGroup:
    """The sixteen outcomes of two d4, each cell showing the sum, with the dice named."""
    pairs = list(product(FOUR, FOUR))
    cells = [Square(CELL, color=GHOST, stroke_width=2).set_fill(PLATE, 1).move_to(cell_at(*p)) for p in pairs]
    sums = [Text(str(sum(p)), font_size=28, color=INK).move_to(cell_at(*p)) for p in pairs]
    ticks = [Text(str(i), font_size=22, color=GHOST).move_to(cell_at(i, 1) + DOWN * 0.6) for i in FOUR]
    ticks += [Text(str(i), font_size=22, color=GHOST).move_to(cell_at(1, i) + LEFT * 0.6) for i in FOUR]
    across = Text("first die", font_size=22, color=GHOST).move_to(GRID_AT + DOWN * 2.4)
    up = Text("second die", font_size=22, color=GHOST).rotate(PI / 2).move_to(GRID_AT + LEFT * 2.4)
    return VGroup(*cells, *sums, *ticks, across, up)


def tail_rows() -> VGroup:
    """One bar per k: the chance that the highest of three d4 is at least k."""
    rows = VGroup()
    for k in FOUR:
        bar = Rectangle(width=tail_count(k) / OUTCOMES * 5.2, height=0.6, stroke_width=0).set_fill(PEACH, 0.9)
        bar.move_to(LEFT * 6.3 + UP * (2.6 - k), aligned_edge=LEFT)
        name = MathTex(rf"\ge {k}", font_size=34, color=GHOST).next_to(bar, LEFT, 0.15)
        value = MathTex(over(tail_count(k), OUTCOMES), font_size=32, color=INK).next_to(bar, RIGHT, 0.15)
        rows.add(VGroup(name, bar, value))
    return rows


def threshold_boxes() -> tuple[VGroup, VGroup, VGroup]:
    """A payout of 3 reaches the thresholds 1, 2 and 3 but not 4."""
    fills = [(PEACH, 0.8) if k < D4 else (PLATE, 1) for k in FOUR]
    boxes = VGroup(*(Square(1.1, color=GHOST, stroke_width=2).set_fill(c, o) for c, o in fills))
    boxes.arrange(RIGHT, buff=0.3).move_to(UP * 0.8)
    pairs = list(zip(FOUR, boxes, strict=True))
    names = VGroup(*(MathTex(rf"\ge {k}", font_size=34, color=INK).move_to(b) for k, b in pairs))
    marks = VGroup(
        *(MathTex(str(int(k < D4)), font_size=40, color=PEACH).next_to(b, DOWN, 0.3) for k, b in pairs)
    )
    return boxes, names, marks


def tx(src: str, colour: object, y: float, size: int = 40, x: object = ORIGIN) -> MathTex:
    mob = MathTex(src, color=colour, font_size=size)
    return mob.scale_to_fit_width(min(mob.width, 12.5 if x is ORIGIN else 6.6)).move_to(x + UP * y)


def tt(src: str, colour: object, y: float, size: int = 32, x: object = ORIGIN) -> Text:
    return Text(src, font_size=size, color=colour).move_to(x + UP * y)


class ExpectedValue(LessonScene):
    def construct(self) -> None:
        self.script = script_lines(Path(__file__).parent)
        self.count = 0
        self.add(tt("Expected value", GHOST, 0, 30).to_corner(UL))
        self.work, self.grid = Group(), Group()
        self.t = texts()
        for step in (self.question, self.intuition, self.linearity, self.tail_sum):
            step()
        for step in (self.demonstration, self.recap):
            step()

    def say(self, *animations: object, run_time: float = 1.0, hold: float = 0.0) -> None:
        words = len(self.script[self.count].split())  # dense lines run past the estimate
        self.count += 1
        long = 0.9 if words > 25 else 0.4 if words > 22 else 0
        super().say(*animations, run_time=run_time, hold=hold + long)

    def put(self, *mobs: object, how: str = "", rt: float = 1.0, hold: float = 0.0) -> None:
        """Say the next line while `mobs` appear. how: f clears the old picture first (d: the grid
        too), w draws the maths instead of fading it in."""
        anims = [Write(m) if "w" in how else FadeIn(m) for m in mobs]
        if "f" in how:
            old = Group(self.work, self.grid) if "d" in how else self.work
            anims = [Succession(FadeOut(old, run_time=0.3), AnimationGroup(*anims))]
            self.work, self.grid = Group(), Group() if "d" in how else self.grid
        self.work.add(*mobs)
        self.say(*anims, run_time=rt, hold=hold)

    def question(self) -> None:
        asks = (("the sum", INK, 1.8), ("the highest", PEACH, 0.6))
        both = [tx(rf"\text{{fair value of {w}}} = \,?", c, y, 48) for w, c, y in asks]
        self.put(*both, how="w", rt=2)
        self.put(tt("Jane Street London intern report (prep sites)", GHOST, -0.7, 30))
        self.put(tt("our rule: you are paid the number on the dice", MINT, -1.5))
        self.put(tt("average payout: say that number first", PEACH, -2.3))
        tools = ("sum of the dice: linearity", "highest die: the tail sum", "a function of the payout")
        look = zip(tools, (MINT, PEACH, LAVENDER), (1.2, 0.0, -1.2), strict=True)
        rows = [tt(s, c, y, 38) for s, c, y in look]
        old, self.work = self.work, Group(*rows)
        fade_in = LaggedStart(*map(FadeIn, rows), lag_ratio=0.6)
        self.say(Succession(FadeOut(old, run_time=0.3), fade_in), run_time=3)

    def intuition(self) -> None:
        weighted = r"\text{fair value} = \sum \text{value} \times \text{chance}"
        self.put(tx(weighted, PEACH, 0.8, 46), how="fw", rt=2)
        self.put(tx(self.t["d4"], INK, -0.6, 46))
        self.put(tx(self.t["d6"], MINT, -1.9, 44))
        shortcut = tx(r"\text{or: do the averages simply add?}", PEACH, -0.4, 46)
        self.put(tx(self.t["outcomes"], INK, 1.0, 46), shortcut, how="f", rt=2)
        two = tt("two dice: sixteen cells,\neach showing the sum", GHOST, 3.2, 30, PANEL)
        self.grid = build_grid()
        self.put(self.grid, two, how="f", rt=2)
        self.work.remove(self.grid)

    def linearity(self) -> None:
        average = r"\text{average} = \sum_{\text{cells}} \text{payout} \cdot \frac{1}{16}"
        split = r"\sum \frac{x+y}{16} = \sum \frac{x}{16} + \sum \frac{y}{16}"
        self.put(tx(average, INK, 2.0, 36, PANEL), how="w", rt=2)
        self.put(tx(split, PEACH, 0.9, 34, PANEL), how="w", rt=2)
        self.put(tx(self.t["x_part"], MINT, -0.2, 38, PANEL), highlight("column", MINT), rt=2)
        self.put(tx(self.t["avg5"], PEACH, -1.3, 44, PANEL))
        self.put(tt("a column's chance: the die's own", GHOST, -2.4, 26, PANEL))
        self.put(tx(self.t["diag"], PEACH, 0.0, 40, PANEL), highlight("diagonal", PEACH), how="f", rt=2)
        note = tt("E[ ] is the average", GHOST, -0.2, 30)
        self.put(tx(r"E[X+Y] = E[X] + E[Y]", PEACH, 1.0, 50), note, how="fdw", rt=2)

    def tail_sum(self) -> None:
        note = tt("the highest die is not a sum", PEACH, -0.2, 36)
        not_sum = r"\text{highest} \ne \text{first} + \text{second} + \text{third}"
        self.put(tx(not_sum, INK, 1.2, 46), note, how="fw", rt=2)
        boxes, names, marks = threshold_boxes()
        self.put(tt("a payout of 3 reaches:", GHOST, 2.4, 34), boxes, names, how="f", rt=2)
        self.put(marks)
        named = tt("X is the payout, I is an indicator", GHOST, -1.2, 28)
        thresholds = r"X = I(X \ge 1) + I(X \ge 2) + I(X \ge 3) + I(X \ge 4)"
        self.put(tx(thresholds, INK, -2.2, 38), named, how="w", rt=2)
        self.put(tx(r"E[I(A)] = 1 \cdot P(A) + 0 \cdot (1 - P(A)) = P(A)", MINT, -3.2, 38), rt=2)
        whole = tt("X = 1, 2, …, m", GHOST, 0.9, 28)
        self.put(tx(r"E[X] = \sum_{k} P(X \ge k)", PEACH, 2.0, 56), whole, how="fw", rt=2)
        self.put(tx(self.t["d6_tail"], INK, 0.0, 40), rt=2)
        self.put(tx(r"P(\text{highest} \ge k) = \,?", PEACH, 1.5, 50), how="fw")
        self.put(tx(r"\text{fails: all three} < k:\ \left(\frac{k-1}{4}\right)^3", INK, 0.0, 46), rt=2)
        self.put(tx(r"P(\text{highest} \ge k) = 1 - \left(\frac{k-1}{4}\right)^3", PEACH, -1.5, 46))
        name = tt(
            "LOTUS: law of the unconscious statistician\ng is a function of the payout X", GHOST, 0.2, 26
        )
        self.put(tx(r"E[g(X)] = \,?", PEACH, 1.6, 56), name, how="fw", rt=2)
        self.put(tt("outcomes with value x: total chance P(X = x), each pays g(x)", MINT, -1.0))
        self.put(tx(r"E[g(X)] = \sum_x g(x)\,P(X = x)", PEACH, -2.3, 56))
        self.put(tt("no need for the distribution of g(X)", GHOST, -3.5, 30))

    def demonstration(self) -> None:
        rows = tail_rows()
        self.put(rows[0], tt("at least k, three d4", GHOST, 2.5, 30, LEFT * 3.6), how="f")
        self.put(*rows[1:], rt=2)
        self.put(tx(self.t["tails"], PEACH, 1.8, 36, PANEL), rt=2, hold=1.3)
        self.put(tx(self.t["counts"], INK, 0.2, 34, PANEL), rt=2)
        self.put(tx(self.t["listing"], MINT, -1.5, 32, PANEL), rt=2)
        later = tt("step 11's average number of primes: next step", LAVENDER, 1.0, 34)
        self.put(later, how="f", rt=2)
        self.put(tx(r"\text{a die pays } g(x) = \frac{1}{x}", PEACH, 1.8, 50), how="fw", rt=2)
        self.put(tx(self.t["pays"], INK, 0.4, 34), rt=2)
        self.put(tx(self.t["lotus"], MINT, -1.0, 34), rt=2)
        self.put(tx(self.t["inverse"], LAVENDER, -2.2, 44), rt=2)
        self.put(tx(r"E[g(X)] \ne g(E[X])", PEACH, 1.4, 60), how="fw", rt=2)
        self.put(tx(r"\text{chapter 0 stopping values: } g(x) = \max(x, v)", INK, -0.4, 40), rt=2)

    def recap(self) -> None:
        self.put(tx(self.t["sum"], INK, 1.6, 52), how="fw", rt=2)
        self.put(tx(self.t["highest"], PEACH, 0.0, 52), how="w", rt=2)
        self.put(tx(self.t["said"], MINT, -1.6, 60), rt=2)
        self.put(tx(r"E[X+Y] = E[X] + E[Y]", INK, 3.0), how="f")
        self.put(tx(r"\text{highest or lowest: the tail sum}", INK, 2.1))
        self.put(tx(r"E[X] = \sum_k P(X \ge k)", PEACH, 1.3), tt("X = 1, 2, …, m", GHOST, 0.6, 24))
        self.put(tx(r"E[g(X)] = \sum_x g(x) P(X = x) \ne g(E[X])", INK, -0.5))
        self.put(tt("repeated game: fair value first; ask: stake limit? may I stop?", MINT, -1.8))
        self.put(tt("page: no demo. higher of two dice, five coins, chips", PEACH, -2.6, 30))
        self.put(tt("chapter drill: the three dice, five coins, a timed set", PEACH, -3.3, 30))
