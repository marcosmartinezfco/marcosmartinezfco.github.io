"""Step 11, Binomial: counting successes: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from itertools import combinations
from math import comb

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UP,
    AnimationGroup,
    Brace,
    FadeIn,
    FadeOut,
    LaggedStart,
    MathTex,
    Rectangle,
    Square,
    Succession,
    Text,
    Transform,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, LessonScene

CARDS = 18
DRAWS = 6
PRIMES = [n for n in range(2, CARDS + 1) if all(n % d for d in range(2, n))]
P_PRIME = Fraction(len(PRIMES), CARDS)
SERIES_P = Fraction(3, 5)
SERIES_GAMES = 7
WINS_NEEDED = 4
GRID_AT = LEFT * 4.3 + UP * 1.7
SIDE = RIGHT * 3.4
HEAD = RIGHT * 1.5 + UP * 3.0


def pmf(n: int, k: int, p: Fraction) -> Fraction:
    """P(X = k) for X ~ Bin(n, p): choose which trials succeed, then multiply the chances."""
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def counts_add(n: int, m: int, k: int, p: Fraction) -> Fraction:
    """P(X + Y = k) for independent X ~ Bin(n, p) and Y ~ Bin(m, p), summed over the value of X."""
    return sum((pmf(n, j, p) * pmf(m, k - j, p) for j in range(k + 1) if k - j <= m), Fraction(0))


def patterns(n: int, k: int) -> list[tuple[int, ...]]:
    return list(combinations(range(n), k))


def series_terms(p: Fraction, games: int, needed: int) -> list[Fraction]:
    """The chances of needed, needed + 1, ..., games wins out of all the games played."""
    return [pmf(games, k, p) for k in range(needed, games + 1)]


def places(value: Fraction, digits: int = 4) -> str:
    return f"{float(value):.{digits}f}"


def row(labels: list[str], colours: list[object], size: float = 0.62, fill: float = 0.0) -> VGroup:
    squares = (Square(side_length=size, color=c, stroke_width=3).set_fill(c, fill) for c in colours)
    texts = (Text(t, font_size=int(size * 40), color=INK) for t in labels if t)
    cells = [VGroup(sq, *([next(texts)] if t else [])) for sq, t in zip(squares, labels, strict=True)]
    return VGroup(*cells).arrange(RIGHT, buff=size * 0.15)


def pattern_row(successes: tuple[int, ...], size: float = 0.62) -> VGroup:
    """One pattern of six draws: the draws in `successes` are prime (peach P), the others not (lavender N)."""
    hit = [i in successes for i in range(DRAWS)]
    return row(["P" if h else "N" for h in hit], [PEACH if h else LAVENDER for h in hit], size, 0.35)


def under(source: str, colour: object, cells: VGroup) -> VGroup:
    return VGroup(*(MathTex(source, color=colour, font_size=30).next_to(c, DOWN, 0.15) for c in cells))


def card_grid(lit: bool) -> VGroup:
    shaded = [lit and n in PRIMES for n in range(1, CARDS + 1)]
    tiles = row([str(n) for n in range(1, CARDS + 1)], [PEACH if s else GHOST for s in shaded])
    for tile, s in zip(tiles, shaded, strict=True):
        tile[0].set_fill(PEACH, 0.35 if s else 0)
    return tiles.arrange_in_grid(rows=3, cols=6, buff=0.1).move_to(GRID_AT)


def bar_chart(values: list[Fraction]) -> VGroup:
    bars = VGroup()
    for k, v in enumerate(values):
        bar = Rectangle(
            width=0.7, height=max(float(3 * v / max(values)), 0.04), color=LAVENDER, stroke_width=2
        )
        bar.set_fill(LAVENDER, 0.8)
        label = Text(places(v, 3), font_size=22, color=INK).next_to(bar, UP, 0.1)
        base = Text(str(k), font_size=28, color=GHOST).next_to(bar, DOWN, 0.15)
        bars.add(VGroup(bar, label, base))
    return bars.arrange(RIGHT, buff=0.25, aligned_edge=DOWN)


class Binomial(LessonScene):
    def construct(self) -> None:
        self.title = Text("Binomial: counting successes", font_size=30, color=GHOST).to_corner(UL)
        self.add(self.title)
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.back_to_question()
        self.recap()

    def fresh(self, *new: object, keep: tuple[object, ...] = (), run_time: float = 1.0) -> Succession:
        old = [m for m in self.mobjects if m is not self.title and m not in keep]
        return Succession(FadeOut(*old, run_time=0.3), AnimationGroup(*new, run_time=run_time))

    @staticmethod
    def tex(source: str, colour: object, size: int, at: object) -> MathTex:
        return MathTex(source, color=colour, font_size=size).move_to(at)

    @staticmethod
    def words(text: str, colour: object, size: int, at: object) -> Text:
        return Text(text, font_size=size, color=colour, line_spacing=1.1).move_to(at)

    def question(self) -> None:
        self.grid = card_grid(lit=False)
        self.slots = row([""] * DRAWS, [GHOST] * DRAWS).move_to(GRID_AT + DOWN * 2.6)
        self.tag = self.words("six draws, each put back", GHOST, 26, self.slots.get_center() + DOWN * 0.8)
        ask = self.tex(r"P(\text{exactly two are prime}) = \,?", PEACH, 44, SIDE + UP * 1.6)
        average = self.words("prep sites: the average\nnumber of primes", GHOST, 30, SIDE + DOWN * 0.1)
        whole = self.words("here: the whole distribution\n(averages: chapter 4)", INK, 30, SIDE + DOWN * 1.3)
        tool = self.words("the binomial", PEACH, 44, SIDE + DOWN * 2.7)
        self.say(FadeIn(self.grid), FadeIn(self.slots), FadeIn(self.tag), run_time=1.5)
        self.say(Write(ask), run_time=2)
        self.say(FadeIn(average))
        self.say(FadeIn(whole))
        self.say(FadeIn(tool))
        self.opening = (ask, average, whole, tool, self.tag)

    def intuition(self) -> None:
        self.say(FadeOut(*self.opening), Transform(self.grid, card_grid(lit=True)), run_time=1.5)
        p = self.tex(r"p = \frac{7}{18}", PEACH, 52, SIDE + UP * 2.0)
        success = self.words("success = a prime", GHOST, 28, SIDE + UP * 1.0)
        self.say(FadeIn(p), FadeIn(success))
        self.say(FadeIn(under("p", PEACH, self.slots)))
        self.say(Write(self.tex(r"X = \text{the number of primes}", INK, 38, SIDE)))
        story = "n independent trials,\nsame chance p,\ncount the successes"
        self.say(FadeIn(self.words(story, MINT, 34, SIDE + DOWN * 1.4)))
        bin_six = self.tex(r"X \sim \text{Bin}(n, p), \; n = 6", PEACH, 42, SIDE + DOWN * 2.9)
        self.say(Write(bin_six), hold=0.2)

    def derivation(self) -> None:
        first = pattern_row((0, 1), 0.8).move_to(LEFT * 3.5 + UP * 2.2)
        legend = Text("P prime    N not prime", font_size=26, color=GHOST).move_to(LEFT * 3.5 + DOWN * 3.0)
        self.say(self.fresh(FadeIn(first), FadeIn(legend)))
        fails, wins = under(r"1-p", LAVENDER, first[2:]), under("p", PEACH, first[:2])
        gain = self.tex(r"1 - p = \frac{11}{18}", LAVENDER, 40, SIDE + UP * 2.0)
        self.say(FadeIn(fails), FadeIn(gain))
        product = self.tex(r"p^2\,(1-p)^4", INK, 48, SIDE + UP * 0.8)
        self.say(FadeIn(wins), Write(product))
        second = pattern_row((1, 4), 0.8).move_to(LEFT * 3.5 + DOWN * 0.2)
        same = self.words("same numbers,\nother order", GHOST, 28, LEFT * 3.5 + DOWN * 1.5)
        self.say(FadeIn(second), FadeIn(same), hold=0.4)
        minis = VGroup(*(pattern_row(s, 0.28) for s in patterns(DRAWS, 2)))
        minis.arrange_in_grid(rows=5, cols=3, buff=0.2).move_to(LEFT * 3.6 + UP * 0.6)
        count = self.tex(r"\binom{6}{2} = 15", MINT, 46, SIDE + DOWN * 0.5)
        self.say(
            FadeOut(first, legend, fails, wins, second, same),
            FadeIn(minis),
            FadeIn(count),
        )
        self.say(Write(self.tex(r"15\,p^2\,(1-p)^4", PEACH, 50, SIDE + DOWN * 1.8)))
        self.pmf_formula()

    def pmf_formula(self) -> None:
        parts = MathTex(r"P(X=k) =", r"\binom{n}{k}", r"p^k", r"(1-p)^{n-k}", font_size=62, color=INK)
        for part, colour in zip(parts[1:], (MINT, PEACH, LAVENDER), strict=True):
            part.set_color(colour)
        parts.move_to(UP * 2.4)
        what = zip(
            ("which trials succeed", "k successes", "n - k failures"), (MINT, PEACH, LAVENDER), strict=True
        )
        notes = (
            VGroup(*(Text(t, font_size=28, color=c) for t, c in what))
            .arrange(RIGHT, buff=0.9)
            .move_to(UP * 1.2)
        )
        self.say(self.fresh(Write(parts), FadeIn(notes)), hold=0.4)
        self.say(FadeIn(self.words("the PMF: the chance of each count k", INK, 32, UP * 0.3)))
        question = self.tex(r"\sum_{k=0}^{n} P(X=k) = 1 \; ?", INK, 46, DOWN * 0.9)
        self.say(Write(question))
        expand = r"\bigl(p + (1-p)\bigr)^n = \sum_{k=0}^{n} \binom{n}{k}\,p^k (1-p)^{n-k}"
        self.say(FadeOut(question), Write(self.tex(expand, INK, 42, DOWN * 0.9)), hold=0.4)
        self.say(Write(self.tex(r"\bigl(p + (1-p)\bigr)^n = 1^n = 1", PEACH, 46, DOWN * 2.2)))

    def demonstration(self) -> None:
        values = [pmf(DRAWS, k, P_PRIME) for k in range(DRAWS + 1)]
        chart = bar_chart(values).move_to(LEFT * 3.4 + DOWN * 0.4)
        self.say(self.fresh(LaggedStart(*(FadeIn(g) for g in chart), lag_ratio=0.15), run_time=2))
        answer = self.tex(r"P(X=2) \approx " + places(values[2]), PEACH, 46, SIDE + UP * 1.2)
        self.say(chart[2][0].animate.set_color(PEACH).set_fill(PEACH, 0.8), FadeIn(answer))
        self.say(FadeIn(self.tex(r"\sum_k P(X=k) = 1", INK, 46, SIDE + DOWN * 0.4)))
        self.counts_add()
        self.failures()
        self.series()

    def counts_add(self) -> None:
        heading = self.words("two facts from the story", PEACH, 40, HEAD)
        self.say(self.fresh(FadeIn(heading)))
        first, second = (row([""] * 6, [c] * 6, 0.5, 0.15) for c in (PEACH, MINT))
        cells = VGroup(first, second).arrange(RIGHT, buff=0.15).move_to(UP * 1.0)
        braces = [Brace(first, UP, color=PEACH), Brace(second, UP, color=MINT)]
        names = [
            self.tex(t, c, 40, b.get_top() + UP * 0.3)
            for t, c, b in zip("XY", (PEACH, MINT), braces, strict=True)
        ]
        self.say(FadeIn(cells), FadeIn(*braces), FadeIn(*names))
        bottom = Brace(cells, DOWN, color=INK)
        both = self.tex(r"X + Y \sim \text{Bin}(12, p)", INK, 46, bottom.get_bottom() + DOWN * 0.4)
        self.say(FadeIn(bottom), Write(both))
        self.say(FadeIn(self.words("independent, same p: counts add", GHOST, 32, DOWN * 1.6)))
        vandermonde = self.tex(r"\binom{12}{k} = \sum_j \binom{6}{j}\binom{6}{k-j}", MINT, 44, DOWN * 2.6)
        self.say(Write(vandermonde), hold=0.9)

    def failures(self) -> None:
        shown = pattern_row((0, 1), 0.8).move_to(UP * 1.0)
        hit, miss = Brace(shown[:2], UP, color=PEACH), Brace(shown[2:], DOWN, color=LAVENDER)
        hit_tag = self.tex("X = 2", PEACH, 42, hit.get_top() + UP * 0.3)
        miss_tag = self.tex("6 - X = 4", LAVENDER, 42, miss.get_bottom() + DOWN * 0.3)
        rule = self.tex(r"n - X \sim \text{Bin}(n,\, 1-p)", INK, 50, DOWN * 1.8)
        self.say(self.fresh(FadeIn(shown, hit, miss, hit_tag, miss_tag), FadeIn(rule)), hold=0.4)
        self.say(FadeIn(self.tex(r"\binom{6}{4} = \binom{6}{2} = 15", MINT, 46, DOWN * 2.8)))

    def series(self) -> None:
        self.say(self.fresh(FadeIn(self.words("a second job: series", PEACH, 44, HEAD))))
        games = row([""] * SERIES_GAMES, [GHOST] * SERIES_GAMES, 0.7).move_to(UP * 1.6)
        rule = self.words("first to four wins,  p = 0.6 each game, independent", INK, 34, DOWN * 0.6)
        self.say(FadeIn(games), FadeIn(rule), hold=0.4)
        played = row(
            list("WWLWWLL"), [PEACH if g == "W" else LAVENDER for g in "WWLWWLL"], 0.7, 0.35
        ).move_to(games)
        played[5:].set_opacity(0.45)
        extra = Brace(played[5:], DOWN, color=GHOST)
        extra_tag = self.words("played anyway", GHOST, 28, extra.get_bottom() + DOWN * 0.3)
        over = self.words("series over", PEACH, 28, played[4].get_top() + UP * 0.3)
        self.say(Transform(games, played), FadeIn(extra, extra_tag, over), hold=0.4)
        wins = self.words("at least four of seven wins: the other has at most three", INK, 32, DOWN * 1.6)
        self.say(FadeIn(wins), hold=0.4)
        goal = self.tex(r"P(\text{series}) = P(\text{Bin}(7, 0.6) \ge 4)", PEACH, 46, DOWN * 2.6)
        self.say(Write(goal))
        self.series_answer(goal)

    def series_answer(self, goal: MathTex) -> None:
        terms = series_terms(SERIES_P, SERIES_GAMES, WINS_NEEDED)
        ks = range(WINS_NEEDED, SERIES_GAMES + 1)
        left = VGroup(*(MathTex(rf"P(X={k})", color=INK, font_size=42) for k in ks))
        right = VGroup(*(MathTex(rf"\approx {places(t)}", color=INK, font_size=42) for t in terms))
        left.arrange(DOWN, buff=0.35).move_to(LEFT * 1.0 + UP * 0.6)
        for lft, rgt in zip(left, right, strict=True):
            rgt.next_to(lft, RIGHT, 0.5)
        self.say(self.fresh(goal.animate.move_to(UP * 2.8), FadeIn(left), keep=(goal,)))
        self.say(FadeIn(right), hold=0.9)
        total = sum(terms, Fraction(0))
        fraction = (
            rf"\text{{total}} = \frac{{{total.numerator}}}{{{total.denominator}}} \approx {places(total)}"
        )
        self.say(Write(self.tex(fraction, PEACH, 46, DOWN * 1.9)), hold=0.4)
        recursion = self.words(
            "recursion over first to four: the same number, more work", GHOST, 30, DOWN * 3.1
        )
        self.say(FadeIn(recursion))

    def back_to_question(self) -> None:
        value = pmf(DRAWS, 2, P_PRIME)
        p = self.tex(r"p = \frac{7}{18}", PEACH, 52, SIDE + UP * 2.0)
        self.say(self.fresh(FadeIn(card_grid(lit=True)), FadeIn(p)))
        self.say(FadeIn(self.tex(r"\binom{6}{2} = 15", MINT, 46, SIDE + UP * 0.8)))
        body = self.tex(
            r"15\left(\tfrac{7}{18}\right)^2\left(\tfrac{11}{18}\right)^4", INK, 42, SIDE + DOWN * 0.4
        )
        result = rf"= \frac{{{value.numerator}}}{{{value.denominator}}} \approx {places(value)}"
        self.say(Write(body), Write(self.tex(result, PEACH, 42, SIDE + DOWN * 1.6)), hold=0.4)
        back = self.words("the card goes back:\nindependent, same p", MINT, 32, LEFT * 4.3 + DOWN * 1.2)
        self.say(FadeIn(back))
        nxt = self.words("no putting back: hypergeometric, next step", GHOST, 28, LEFT * 3.0 + DOWN * 2.6)
        self.say(FadeIn(nxt), hold=0.9)

    def recap(self) -> None:
        lines = [
            Text("n independent trials, same p: count the successes", font_size=34, color=INK),
            MathTex(r"P(X=k) = \binom{n}{k}\,p^k (1-p)^{n-k}", color=PEACH, font_size=46),
            Text("adds to 1  ·  counts add  ·  n - X counts failures", font_size=34, color=INK),
            Text("series: play all the games, win at least 4 of 7", font_size=34, color=INK),
            Text("page: six coins against five, payoff linear in the count", font_size=30, color=GHOST),
            Text("no page demo  ·  chapter drill after step 12", font_size=30, color=PEACH),
        ]
        rows = VGroup(*lines).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(UP * 0.3)
        self.say(self.fresh(FadeIn(rows[0])))
        for line in rows[1:]:
            self.say(FadeIn(line), hold=0.2 if line is rows[1] else 0.0)
