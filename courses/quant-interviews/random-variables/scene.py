"""Step 10, Random variables: PMF and CDF: the video for the page in this folder (see `script.md`)."""

from collections.abc import Callable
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
    MathTex,
    Rectangle,
    ShowPassingFlash,
    Square,
    Succession,
    SurroundingRectangle,
    Text,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene
from voice_track import script_lines

SIDES = 6
PAIRS = list(product(range(1, SIDES + 1), repeat=2))
EVEN_PAYOFF, ODD_PAYOFF = 3, -2
CELL = 0.6
GRID_AT = LEFT * 3.6 + UP * 0.4
PANEL, LEFTMOST, RIGHTMOST = RIGHT * 3.6, LEFT * 3.5, RIGHT * 3.5
BASE_Y, BAR_UNIT = -1.0, 0.24


def count_max(k: int) -> int:
    return sum(1 for a, b in PAIRS if max(a, b) == k)


def count_min(k: int) -> int:
    return sum(1 for a, b in PAIRS if min(a, b) == k)


def cdf_cells(k: int) -> int:
    """Pairs whose larger is at most k."""
    return sum(count_max(j) for j in range(1, k + 1))


def joint_cells() -> int:
    """Pairs whose larger is 6 and smaller is 1."""
    return sum(1 for a, b in PAIRS if max(a, b) == 6 and min(a, b) == 1)


def frac(f: Fraction) -> str:
    return over(f.numerator, f.denominator)


def chance(cells: int) -> Fraction:
    """The chance of an event that covers `cells` of the 36 equally likely pairs."""
    return Fraction(cells, len(PAIRS))


def cdf_max(k: int) -> Fraction:
    """P(larger <= k): both dice are at most k, and the dice are independent."""
    return Fraction(k, SIDES) ** 2


def payoff_pmf(rolls: int) -> dict[int, Fraction]:
    """The total payoff over `rolls` rolls: even pays +3, odd pays -2."""
    pays = [EVEN_PAYOFF if face % 2 == 0 else ODD_PAYOFF for face in range(1, SIDES + 1)]
    out: dict[int, Fraction] = {}
    for faces in product(pays, repeat=rolls):
        out[sum(faces)] = out.get(sum(faces), Fraction(0)) + Fraction(1, SIDES**rolls)
    return dict(sorted(out.items(), reverse=True))


def p_ahead(rolls: int) -> Fraction:
    return sum((p for total, p in payoff_pmf(rolls).items() if total > 0), Fraction(0))


def over(n: int, d: int = 36) -> str:
    """A fraction left unreduced, as it is said: n thirty-sixths."""
    return rf"\frac{{{n}}}{{{d}}}"


def cell_at(a: int, b: int) -> object:
    mid = (SIDES + 1) / 2
    return GRID_AT + RIGHT * (a - mid) * CELL + UP * (b - mid) * CELL


def cells_where(test: Callable[[int, int], bool], colour: object, opacity: float = 0.5) -> VGroup:
    """Coloured squares over the cells of the grid whose pair passes `test`."""
    return VGroup(
        *(
            Square(CELL, stroke_width=0).set_fill(colour, opacity).move_to(cell_at(a, b))
            for a, b in PAIRS
            if test(a, b)
        )
    )


def build_grid() -> VGroup:
    """The thirty-six pairs, each cell carrying the larger of its two dice."""
    cells = VGroup(
        *(Square(CELL, color=GHOST, stroke_width=2).set_fill(PLATE, 1).move_to(cell_at(*p)) for p in PAIRS)
    )
    numbers = VGroup(*(Text(str(max(p)), font_size=24, color=INK).move_to(cell_at(*p)) for p in PAIRS))
    ticks = VGroup()
    for i in range(1, SIDES + 1):
        for at in (cell_at(i, 1) + DOWN * 0.5, cell_at(1, i) + LEFT * 0.5):
            ticks.add(Text(str(i), font_size=20, color=GHOST).move_to(at))
    across = Text("first die", font_size=22, color=GHOST).move_to(GRID_AT + DOWN * 2.35)
    up = Text("second die", font_size=22, color=GHOST).rotate(PI / 2).move_to(GRID_AT + LEFT * 2.35)
    return VGroup(cells, numbers, ticks, across, up)


def bars(counts: list[int], colour: object) -> VGroup:
    """One bar per value 1..6, `counts` cells out of 36 high, each with its fraction above it."""
    out = VGroup()
    for i, count in enumerate(counts):
        x = PANEL + RIGHT * (i - 2.5) * 0.95
        rect = Rectangle(width=0.65, height=count * BAR_UNIT, stroke_width=0).set_fill(colour, 1)
        rect.move_to(x + UP * BASE_Y, aligned_edge=DOWN)
        label = MathTex(over(count), font_size=26, color=INK).next_to(rect, UP, 0.08)
        tick = Text(str(i + 1), font_size=24, color=GHOST).move_to(x + UP * (BASE_Y - 0.3))
        out.add(VGroup(rect, label, tick))
    return out


class RandomVariables(LessonScene):
    def construct(self) -> None:
        self.script = script_lines(Path(__file__).parent)
        self.count = 0
        self.add(Text("Random variables: PMF and CDF", font_size=30, color=GHOST).to_corner(UL))
        self.old = self.work = Group()
        self.grid = build_grid()
        for name in ("question", "intuition", "derivation", "demonstration", "answer", "recap"):
            getattr(self, name)()

    def say(self, *animations: object, run_time: float = 1.0, hold: float = 0.0) -> None:
        words = len(self.script[self.count].split())  # dense lines run past the estimate
        self.count += 1
        super().say(
            *animations, run_time=run_time, hold=hold + (0.9 if words > 25 else 0.4 if words > 22 else 0)
        )

    def begin(self) -> None:
        self.old, self.work = self.work, Group()

    def swap(self, *animations: object, extra: tuple[object, ...] = ()) -> Succession:
        """Clear the old picture quickly, then bring in the new one."""
        return Succession(FadeOut(*self.old, *extra, run_time=0.3), AnimationGroup(*animations))

    def put(self, mob: object) -> object:
        self.work.add(mob)
        return mob

    def note(self, text: str, colour: object, y: float, size: int = 32, x: object = PANEL) -> Text:
        return self.put(Text(text, font_size=size, color=colour).move_to(x + UP * y))

    def tex(self, source: str, colour: object, y: float, size: int = 40, x: object = PANEL) -> MathTex:
        return self.put(MathTex(source, color=colour, font_size=size).move_to(x + UP * y))

    def layer(self, test: Callable[[int, int], bool], colour: object, opacity: float = 0.5) -> VGroup:
        return self.put(cells_where(test, colour, opacity))

    def question(self) -> None:
        self.begin()
        pick = self.tex(r"P(\text{larger} = k) \text{ for each } k", INK, 1.8, 46, ORIGIN)
        least = self.tex(r"P(\text{larger} \ge 5) = \,?", PEACH, 0.4, 50, ORIGIN)
        screens = self.note("prop-trading screens: say the whole distribution", GHOST, -0.7, 30, ORIGIN)
        wants = ("a name for the larger", "a list of its chances", "a fast way to get it")
        colours, ys = (MINT, LAVENDER, PEACH), (-1.6, -2.2, -2.8)
        needs = [self.note(t, c, y, 34, ORIGIN) for t, c, y in zip(wants, colours, ys, strict=True)]
        self.say(Write(pick), FadeIn(least), run_time=2)
        self.say(FadeIn(screens))
        self.say(FadeIn(*needs), run_time=2)

    def intuition(self) -> None:
        self.begin()
        cells, numbers, ticks, across, up = self.grid
        pair = cells_where(lambda a, b: (a, b) in {(3, 5), (5, 3)}, PEACH, 0.6)
        layers = [
            self.layer(lambda a, b, k=k: max(a, b) == k, PEACH, 0.5 - 0.2 * (k % 2 == 0))
            for k in range(1, SIDES + 1)
        ]
        x_is = self.note("X = the larger", MINT, 3.2, 34)
        one = self.note(f"X = 1: {count_max(1)} cell, {count_max(1)}/36", PEACH, 2.5, 34)
        two = self.note(f"X = 2: {count_max(2)} cells, {count_max(2)}/36", PEACH, 1.8, 34)
        chart = self.put(bars([count_max(k) for k in range(1, SIDES + 1)], PEACH))
        total = self.tex(
            rf"\text{{PMF: }} \sum = {over(sum(count_max(k) for k in range(1, 7)))} = 1", INK, -2.3
        )
        self.say(self.swap(FadeIn(cells), FadeIn(ticks), FadeIn(across), FadeIn(up)), run_time=2)
        self.say(FadeIn(numbers), FadeIn(x_is), run_time=2)
        self.say(FadeIn(pair))
        self.say(FadeOut(pair), FadeIn(layers[0]), FadeIn(one))
        self.say(FadeIn(layers[1]), FadeIn(two))
        rest = (FadeIn(layer) for layer in layers[2:])
        self.say(FadeOut(one), FadeOut(two), FadeOut(x_is), *rest, FadeIn(chart), run_time=2)
        self.say(FadeIn(total))

    def derivation(self) -> None:
        self.begin()
        corner = self.layer(lambda a, b: a <= 4 and b <= 4, MINT)
        cdf = self.tex(r"P(X \le k)", INK, 2.5, 44)
        self.say(self.swap(Write(cdf)))
        name = self.note("CDF: a running total", GHOST, 3.3, 30)
        k_is = self.tex(r"k = 4", PEACH, 1.5, 44)
        self.say(FadeIn(name), FadeIn(k_is))
        both = self.note("both dice at most 4", MINT, 0.5)
        self.say(FadeIn(corner), FadeIn(both), run_time=2)
        times = self.tex(rf"{over(4, 6)} \cdot {over(4, 6)} = {over(cdf_cells(4))}", INK, -0.6)
        self.say(FadeIn(times), run_time=2)
        general = self.tex(r"P(X \le k) = \frac{k^2}{36}", PEACH, -1.8, 44)
        self.say(Write(general))
        self.begin()
        step = self.tex(r"P(X = k) = \frac{k^2 - (k-1)^2}{36} = \frac{2k - 1}{36}", PEACH, -2.9, 36)
        again = self.tex(r"P(X \le k) = \frac{k^2}{36}", INK, 1.2, 44)
        self.say(self.swap(Write(step), FadeIn(again)))

    def demonstration(self) -> None:
        self.begin()
        mins = self.layer(lambda a, b: min(a, b) >= 4, LAVENDER)
        y_tex = self.tex(r"P(Y \ge k) = \left(\frac{7-k}{6}\right)^2", LAVENDER, 2.4)
        k4 = self.tex(rf"k = 4:\ \left({over(3, 6)}\right)^2 = {over(9)}", INK, 0.8)
        self.say(self.swap(Write(y_tex), FadeIn(mins), FadeIn(k4)), run_time=2)
        self.begin()
        reversed_list = self.put(bars([count_min(k) for k in range(1, SIDES + 1)], LAVENDER))
        rev = self.note("the larger's list, reversed", GHOST, 3.2, 30)
        self.say(self.swap(FadeIn(reversed_list), FadeIn(rev)), run_time=2)
        self.payoff()
        self.independence()

    def payoff_rows(self, rolls: int, colour: object, x: object, y: float) -> VGroup:
        rows = (
            MathTex(rf"{t:+d}:\ {frac(p)}", color=colour, font_size=42) for t, p in payoff_pmf(rolls).items()
        )
        return self.put(VGroup(*rows).arrange(DOWN, buff=0.3).move_to(x + UP * y))

    def payoff(self) -> None:
        self.begin()
        even = self.note("even roll: +3", MINT, 1.8, 36, LEFTMOST)
        odd = self.note("odd roll: -2", LAVENDER, 1.2, 36, LEFTMOST)
        self.say(self.swap(FadeIn(even), FadeIn(odd), extra=(self.grid,)))
        self.say(FadeIn(self.payoff_rows(1, INK, LEFTMOST, -0.7)))
        head = self.note("two rolls", GHOST, 3.3, 30, RIGHTMOST)
        self.say(FadeIn(head), FadeIn(self.payoff_rows(2, PEACH, RIGHTMOST, 1.0)), run_time=2)
        self.say(FadeIn(self.tex(rf"P(\text{{ahead}}) = {frac(p_ahead(2))}", PEACH, -1.4, 44, RIGHTMOST)))

    def independence(self) -> None:
        self.begin()
        words = "chance of both = product of the chances,\nfor every pair of values"
        rule = self.note(words, GHOST, 2.6, 28)
        self.say(self.swap(FadeIn(self.grid), FadeIn(rule)), run_time=2)
        top = self.layer(lambda a, b: max(a, b) == 6, MINT)
        low = self.layer(lambda a, b: min(a, b) == 1, LAVENDER)
        both = self.layer(lambda a, b: max(a, b) == 6 and min(a, b) == 1, PEACH, 0.7)
        both.add(*(Text("6", font_size=24, color=INK).move_to(cell_at(*p)) for p in ((6, 1), (1, 6))))
        joint, both_p = chance(joint_cells()), chance(count_max(6)) * chance(count_min(1))
        shown = self.tex(rf"P(X=6,\ Y=1) = {over(joint_cells())} = {frac(joint)}", PEACH, 0.8)
        self.say(FadeIn(top), FadeIn(low), FadeIn(both), FadeIn(shown), run_time=2)
        times = rf"{over(count_max(6))} \cdot {over(count_min(1))} = {frac(both_p)} \neq {frac(joint)}"
        self.say(FadeIn(self.tex(times, INK, -0.7)), run_time=2, hold=0.5)
        self.say(FadeIn(self.note("X and Y: dependent\nthe two dice: independent", PEACH, -2.0)))

    def answer(self) -> None:
        self.begin()
        chart = self.put(bars([count_max(k) for k in range(1, SIDES + 1)], PEACH))
        title = self.tex(r"P(X = k) = \frac{2k-1}{36}", INK, 3.0)
        corner = self.layer(lambda a, b: a <= 4 and b <= 4, MINT)
        calc = self.tex(
            rf"1 - {over(cdf_cells(4))} = {over(36 - cdf_cells(4))} = {frac(1 - cdf_max(4))}", PEACH, -2.0
        )
        said = self.tex(r"P(X \le k) = \frac{k^2}{36}", INK, -3.1, 36)
        flash = ShowPassingFlash(SurroundingRectangle(VGroup(chart[4], chart[5]), color=PEACH), time_width=1)
        self.say(self.swap(FadeIn(chart), Write(title)), run_time=2)
        self.say(FadeIn(corner), FadeIn(calc), flash, run_time=2)
        self.say(FadeIn(said))

    def recap(self) -> None:
        self.begin()
        points = (
            "Random variable: a number per outcome. PMF: the chances, adding to 1.",
            "Maximum: go through the CDF. At most k means all at most k: k squared over 36.",
            "Function of X: add the PMF over equal results. One failing cell: dependent.",
        )
        rows = [self.note(p, INK, y, 28, ORIGIN) for p, y in zip(points, (1.6, 0.8, 0.0), strict=True)]
        pointer = "Page: the difference of two dice\nChapter drill: code and a timed set"
        more = self.note(pointer, PEACH, -1.5, 30, ORIGIN)
        self.say(self.swap(FadeIn(rows[0]), extra=(self.grid,)))
        self.say(FadeIn(rows[1]))
        self.say(FadeIn(rows[2]))
        self.say(FadeIn(more))
