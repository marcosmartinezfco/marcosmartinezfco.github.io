"""Step 4, Counting: the video for the page in this folder (see `script.md`)."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, prod

from manim import (
    DOWN,
    RIGHT,
    UL,
    UP,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    Line,
    MathTex,
    Rectangle,
    Square,
    Text,
    Transform,
    VGroup,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene

SIZE, STEP, ORIGIN = 4, 1.0, (-6.3, -2.0)
WORD, FIVE_R = "RRUURURU", "RURRURUR"
ITEMS, DRAWS = 3, 3
PANEL, BOTTOM, ROW_AT = RIGHT * 3.6 + DOWN * 0.3, DOWN * 2.5, RIGHT * 3.6 + UP * 2.0
COLS, ROWS = (-0.5, 3.5), (0.7, -0.7)


def grid_counts(size: int = SIZE) -> dict[tuple[int, int], int]:
    counts: dict[tuple[int, int], int] = {}
    for j in range(size + 1):
        for i in range(size + 1):
            counts[i, j] = 1 if i == 0 or j == 0 else counts[i - 1, j] + counts[i, j - 1]
    return counts


def routes(across: int, up: int) -> int:
    return comb(across + up, across)


def ordered_picks(n: int, k: int) -> int:
    return prod(n - i for i in range(k))


def sampling_counts(n: int, k: int) -> dict[str, int]:
    items = range(n)
    return {
        "ordered_with": len(list(product(items, repeat=k))),
        "ordered_without": len(list(permutations(items, k))),
        "unordered_without": len(list(combinations(items, k))),
        "unordered_with": len(list(combinations_with_replacement(items, k))),
    }


def sampling_formulas(n: int, k: int) -> dict[str, int]:
    return {
        "ordered_with": n**k,
        "ordered_without": ordered_picks(n, k),
        "unordered_without": comb(n, k),
        "unordered_with": comb(n + k - 1, k),
    }


def multiset_chances() -> dict[tuple[int, ...], Fraction]:
    seen = Counter(tuple(sorted(d)) for d in product(range(ITEMS), repeat=DRAWS))
    return {m: Fraction(c, ITEMS**DRAWS) for m, c in seen.items()}


def chance_classes() -> list[tuple[int, int]]:
    shapes: dict[int, list[Fraction]] = {}
    for multiset, chance in multiset_chances().items():
        shapes.setdefault(len(set(multiset)), []).append(chance * ITEMS**DRAWS)
    return [(len(v), int(v[0])) for _, v in sorted(shapes.items())]


def check_tex() -> str:
    parts = [rf"{c}\cdot {o}" if c > 1 else str(o) for c, o in chance_classes()]
    total = sum(c * o for c, o in chance_classes())
    return rf"\frac{{{' + '.join(parts)}}}{{{ITEMS**DRAWS}}} = \frac{{{total}}}{{{ITEMS**DRAWS}}} = 1"


def vandermonde_terms(men: int, women: int, size: int) -> list[int]:
    return [comb(men, k) * comb(women, size - k) for k in range(size + 1)]


def mx(tex: str, size: int = 36, colour: object = INK) -> MathTex:
    return MathTex(tex, color=colour, font_size=size)


def tx(text: str, size: int = 30, colour: object = INK) -> Text:
    return Text(text, font_size=size, color=colour)


def pt(i: float, j: float) -> list[float]:
    return [ORIGIN[0] + STEP * i, ORIGIN[1] + STEP * j, 0]


def boxes(mark: str | None, word: str = WORD) -> VGroup:
    cells = VGroup(*(VGroup(Square(0.55), tx(c, 26)).set_color(MINT if c == mark else GHOST) for c in word))
    return cells.arrange(RIGHT, buff=0.08).move_to(ROW_AT)


def route() -> VGroup:
    x = y = 0
    out = VGroup()
    for letter in WORD:
        nx, ny = (x + 1, y) if letter == "R" else (x, y + 1)
        out.add(Line(pt(x, y), pt(nx, ny), color=PEACH, stroke_width=8))
        x, y = nx, ny
    return out


def region(start: int, colour: object, pad: float) -> Rectangle:
    box = Rectangle(width=2 * STEP + 2 * pad, height=2 * STEP + 2 * pad, color=colour)
    return box.move_to(pt(start + 1, start + 1))


class Counting(LessonScene):
    def construct(self) -> None:
        self.add(tx("Counting without listing", 30, GHOST).to_corner(UL))
        self.panel, self.work, self.counts = VGroup(), VGroup(), grid_counts()
        lines = [Line(pt(0, k), pt(SIZE, k), color=PLATE) for k in range(SIZE + 1)]
        lines += [Line(pt(k, 0), pt(k, SIZE), color=PLATE) for k in range(SIZE + 1)]
        self.dots = {k: Dot(pt(*k), radius=0.07, color=GHOST) for k in self.counts}
        self.grid = VGroup(*lines, *self.dots.values())
        self.ends = VGroup(Dot(pt(0, 0), radius=0.14, color=MINT), Dot(pt(4, 4), radius=0.14, color=PEACH))
        self.ends.add(
            tx("(0, 0)", 22, GHOST).move_to(pt(0, 0) + DOWN * 0.6),
            tx("(4, 4)", 22, GHOST).move_to(pt(4, 4) + RIGHT * 0.95),
        )
        self.centre = Square(0.22, color=PEACH).move_to(pt(2, 2))
        shift = RIGHT * 0.22 + UP * 0.24
        self.nums = {k: mx(str(n), 26).move_to(pt(*k)).shift(shift) for k, n in self.counts.items()}
        for part in (self.question, self.intuition, self.derivation, self.fill_grid):
            part()
        for part in (self.table, self.trap, self.answers, self.recap):
            part()

    def swap(self, *new: object, at: object = PANEL) -> list:
        old, self.panel = self.panel, VGroup(*new).arrange(DOWN, buff=0.4).move_to(at)
        return [FadeOut(old), FadeIn(self.panel)]

    def clear(self) -> FadeOut:
        gone = FadeOut(self.panel, *self.work)
        self.panel, self.work = VGroup(), VGroup()
        return gone

    def question(self) -> None:
        self.work.add(self.grid, self.ends, self.centre)
        self.say(FadeIn(self.grid, self.ends), run_time=1.5)
        self.say(*self.swap(tx("each step:  → or ↑", 34), tx("how many routes?", 40, PEACH)))
        self.say(*self.swap(tx("avoid (2, 2)?", 44, PEACH)), Create(self.centre))
        self.say(*self.swap(tx("reported at SIG on prep sites", 28, GHOST), tx("the plain grid version", 30)))
        self.say(*self.swap(tx("counting   →   a trap", 40, PEACH)))

    def intuition(self) -> None:
        self.say(*self.swap(mx(r"a \times b", 60, PEACH), tx("independent choices multiply", 30)))
        self.say(*self.swap(tx("R = right      U = up", 32), tx("every route: 4 R and 4 U", 34, MINT)))
        self.row, self.path = boxes(None), route()
        self.say(FadeIn(self.row), Create(self.path))
        self.say(Transform(self.row, boxes("R")), *self.swap(tx("fix the 4 R positions", 34, MINT)))
        self.say(*self.swap(tx("choose 4 of 8 positions", 38, PEACH)))
        self.work.add(self.row, self.path)

    def derivation(self) -> None:
        ordered, orders = ordered_picks(8, 4), factorial(4)
        self.say(*self.swap(mx(rf"8 \cdot 7 \cdot 6 \cdot 5 = {ordered}", 40)), hold=0.4)
        self.say(*self.swap(tx("every set counted in every order", 30, GHOST)))
        self.say(*self.swap(mx(rf"4! = 4 \cdot 3 \cdot 2 \cdot 1 = {orders}", 40)))
        total = mx(rf"\binom{{8}}{{4}} = \frac{{{ordered}}}{{{orders}}} = {routes(4, 4)}", 44, PEACH)
        self.say(*self.swap(total), Indicate(self.ends[1], color=PEACH), hold=0.4)
        self.say(*self.swap(tx("story proofs:\ncount one thing two ways", 32, GHOST)))
        same = [mx(r"\binom{n}{k} = \binom{n}{n-k}", 44, PEACH), tx("5 R, 3 U", 26, GHOST)]
        same.insert(1, mx(rf"\binom{{8}}{{5}} = \binom{{8}}{{3}} = {comb(8, 5)}", 36))
        self.say(*self.swap(*same), Transform(self.row, boxes("U", FIVE_R)), FadeOut(self.path), hold=0.9)
        mark = [self.dots[k].animate.scale(2.2).set_color(MINT) for k in ((3, 4), (4, 3))]
        last = tx("last step into a point:\nfrom the left or from below", 30)
        self.say(*self.swap(last), FadeOut(self.row), *mark)
        self.say(*self.swap(tx("routes to a point =\nleft + below", 34, PEACH)))
        pascal = mx(r"\binom{n}{k} = \binom{n-1}{k} + \binom{n-1}{k-1}", 36, PEACH)
        self.say(*self.swap(pascal))
        self.say(*self.swap(pascal.copy(), tx("fix one person: out, or in", 28, GHOST)), hold=0.4)
        committee = tx("4 people from\n5 men and 7 women", 32)
        self.say(*self.swap(committee))
        self.say(*self.swap(committee.copy(), mx(r"\sum_k \binom{5}{k}\binom{7}{4-k}", 38)))
        terms = vandermonde_terms(5, 7, 4)
        added = mx(" + ".join(map(str, terms)) + rf" = {sum(terms)}", 34)
        self.say(*self.swap(added, mx(rf"\binom{{12}}{{4}} = {comb(12, 4)}", 44, PEACH)))

    def fill_grid(self) -> None:
        edge = [n for k, n in self.nums.items() if 0 in k]
        by_sum = [[n for k, n in self.nums.items() if 0 not in k and sum(k) == d] for d in range(2, 9)]
        self.work.add(*self.nums.values())
        back = [self.dots[k].animate.scale(1 / 2.2).set_color(GHOST) for k in ((3, 4), (4, 3))]
        self.say(*self.swap(tx("edges: one way each", 34)), FadeIn(*edge), *back, hold=0.4)
        rule = mx(r"\text{point} = \text{left} + \text{below}", 36, PEACH)
        self.say(
            *self.swap(rule), LaggedStart(*(FadeIn(*d) for d in by_sum), lag_ratio=0.8), run_time=4, hold=0.4
        )
        corner, mid = self.counts[4, 4], self.counts[2, 2]
        got = self.swap(
            mx(rf"\binom{{8}}{{4}} = {corner}", 44, PEACH), mx(rf"\text{{centre}} = {mid}", 40, MINT)
        )
        self.say(*got, Indicate(self.nums[4, 4], color=PEACH), Indicate(self.nums[2, 2], color=MINT))

    def cell(self, row: int, col: int, tex: str, colour: object = INK) -> FadeIn:
        cell = mx(tex, 40, colour).move_to([COLS[col], ROWS[row], 0])
        self.work.add(cell)
        return FadeIn(cell)

    def table(self) -> None:
        by = sampling_formulas(5, 3)
        labels = [("put back", COLS[0], 1.9), ("not put back", COLS[1], 1.9)]
        labels += [("order\nmatters", -4.3, ROWS[0]), ("order does\nnot matter", -4.3, ROWS[1])]
        heads = VGroup(*(tx(t, 28, GHOST).move_to([x, y, 0]) for t, x, y in labels))
        gone = FadeOut(self.panel, *self.work)
        self.work = VGroup(heads)
        self.say(gone, FadeIn(heads), *self.swap(tx("draw 3 from 5", 36, PEACH), at=BOTTOM)[1:])
        self.say(*self.swap(tx("order?  put back?", 34), at=BOTTOM))
        self.say(self.cell(0, 0, rf"5^3 = {by['ordered_with']}"), hold=0.4)
        self.say(self.cell(0, 1, rf"5 \cdot 4 \cdot 3 = {by['ordered_without']}"))
        top, ten, big = by["ordered_without"], by["unordered_without"], by["unordered_with"]
        divide = rf"\frac{{{top}}}{{{factorial(3)}}} = \binom{{5}}{{3}} = {ten}"
        self.say(self.cell(1, 1, divide), hold=0.4)
        self.say(*self.swap(tx("a draw ignoring order:\na multiset", 30, MINT), at=BOTTOM))
        stars = mx(r"\star \mid \star\star \mid \mid \mid", 44)
        self.say(
            *self.swap(stars, mx(r"k = 3 \text{ stars}, \quad n - 1 = 4 \text{ bars}", 30, GHOST), at=BOTTOM),
            hold=0.4,
        )
        self.say(self.cell(1, 0, rf"\binom{{7}}{{3}} = {big}", PEACH), Indicate(self.panel), hold=0.9)

    def trap(self) -> None:
        unequal = tx("35 multisets:\nnot equally likely", 36, PEACH)
        self.say(*self.swap(unequal, at=BOTTOM), Indicate(self.work[-1], color=PEACH))
        total, multisets = ITEMS**DRAWS, len(multiset_chances())
        top = [
            mx(rf"3^3 = {total}\ \text{{ordered outcomes}}", 36),
            mx(rf"{multisets}\ \text{{multisets}}", 36, PEACH),
        ]
        self.say(
            FadeOut(self.panel, *self.work),
            *self.swap(tx("a, b, c: three draws", 30, GHOST), *top, at=UP * 1.9)[1:],
        )
        names = ("a,a,a", "a,a,b", "a,b,c")
        rows = [
            mx(rf"\{{{n}\}}\ \ \tfrac{{{o}}}{{{total}}}\ \ \text{{each, {c} such}}")
            for n, (c, o) in zip(names, chance_classes(), strict=True)
        ]
        rows = VGroup(*rows).arrange(DOWN, buff=0.35).move_to(DOWN * 0.5)
        self.work = VGroup(rows)
        self.say(FadeIn(rows[0]))
        self.say(FadeIn(rows[1], rows[2]), hold=0.4)
        closing = VGroup(mx(check_tex(), 36, PEACH), tx("counting multisets is not probability", 28, GHOST))
        closing.arrange(DOWN, buff=0.2).move_to(DOWN * 2.75)
        self.work.add(closing)
        self.say(FadeIn(closing), hold=0.9)

    def answers(self) -> None:
        c = self.counts[2, 2]
        through = c * c
        shown = [self.grid, self.ends, self.centre, *self.nums.values()]
        gone = self.clear()
        self.work.add(*shown)
        first = self.swap(mx(rf"\binom{{8}}{{4}} = {routes(4, 4)}", 44, PEACH))
        self.say(gone, FadeIn(*shown), first[1])
        into, out = region(0, MINT, 0.4), region(2, PEACH, 0.4)
        self.work.add(into, out)
        self.say(
            *self.swap(mx(rf"\binom{{4}}{{2}} = {c}", 44, MINT)), Create(into), Indicate(self.nums[2, 2])
        )
        self.say(*self.swap(mx(rf"{c} \cdot {c} = {through}", 44, PEACH)), Create(out), hold=0.4)
        done = mx(rf"{routes(4, 4)} - {through} = {routes(4, 4) - through}", 50, PEACH)
        self.say(*self.swap(done, tx("avoid the centre", 30, GHOST)))

    def recap(self) -> None:
        points = [
            ("independent choices multiply;\nroute = 4 of 8 positions", INK),
            ("story proofs: count one thing two ways", MINT),
            ("sampling: four counts", LAVENDER),
            (mx(r"\text{no order, put back: } \binom{n+k-1}{k}", 28, LAVENDER), None),
            ("but multisets are not equally likely", PEACH),
            ("page: demo, sweets, pairings, problems · drill after step 6", GHOST),
        ]
        cards = (
            VGroup(*(t if c is None else tx(t, 28, c) for t, c in points))
            .arrange(DOWN, buff=0.3)
            .move_to(DOWN * 0.1)
        )
        self.say(self.clear(), FadeIn(cards[0]))
        for card in cards[1:]:
            self.say(FadeIn(card), hold=0.4 if card is cards[-1] else 0)
        self.wait(1)  # the 15 fps preview drifts a frame or two behind the subtitles
