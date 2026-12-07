"""Step 9, Monty Hall, hidden rules and independence: the video for this folder (see `script.md`)."""

from fractions import Fraction
from itertools import product

from manim import DOWN, LEFT, RIGHT, UL, UP, FadeIn, FadeOut, Indicate, MathTex, Text, VGroup, Write
from manim.animation.composition import Succession
from manim.mobject.geometry.polygram import Rectangle, Square
from video_style import GHOST, INK, MINT, PEACH, PLATE, LessonScene

THIRD = Fraction(1, 3)
# Chance that the host opens door 3, given where the car is (cars behind doors 1, 2, 3; you hold door 1).
RULES = {
    "knowing": (Fraction(1, 2), Fraction(1), Fraction(0)),
    "always3": (Fraction(1), Fraction(1), Fraction(0)),
}
TRADES = {"A": ((9, 10), (30, 100)), "B": ((80, 100), (2, 10))}


def joint(rule: str) -> tuple[Fraction, ...]:
    """P(car behind k and the host opens door 3), for k = 1, 2, 3."""
    return tuple(THIRD * p for p in RULES[rule])


def opens_three(rule: str) -> Fraction:
    return sum(joint(rule), Fraction(0))


def posterior(rule: str) -> tuple[Fraction, ...]:
    """P(car behind k | the host opens door 3)."""
    total = opens_three(rule)
    return tuple(j / total for j in joint(rule))


def fall_split() -> tuple[Fraction, Fraction]:
    return THIRD * 1, (1 - THIRD) * Fraction(1, 2)


def fall_switch() -> Fraction:
    hold, other = fall_split()
    return other / (hold + other)


def many_doors(n: int) -> tuple[Fraction, Fraction]:
    return Fraction(1, n), 1 - Fraction(1, n)


def rate(strategy: str, regime: int | None = None) -> tuple[int, int, float]:
    """(wins, trades, win rate) in one regime (0 calm, 1 volatile), or pooled; TRADES are (wins, trades)."""
    parts = TRADES[strategy] if regime is None else (TRADES[strategy][regime],)
    wins, trades = sum(w for w, _ in parts), sum(n for _, n in parts)
    return wins, trades, wins / trades


OUTCOMES = ["HH", "HT", "TH", "TT"]
EVENTS = {"A": lambda o: o[0] == "H", "B": lambda o: o[1] == "H", "C": lambda o: o[0] == o[1]}


def chance(*names: str) -> Fraction:
    """Two fair coins: chance that all the named events (A first heads, B second heads, C same) occur."""
    return Fraction(sum(all(EVENTS[n](o) for n in names) for o in OUTCOMES), len(OUTCOMES))


def tex(value: Fraction) -> str:
    return (
        str(value.numerator)
        if value.denominator == 1
        else rf"\tfrac{{{value.numerator}}}{{{value.denominator}}}"
    )


def mx(text: str, size: int = 36, colour: object = INK) -> MathTex:
    return MathTex(text, color=colour, font_size=size)


def tx(text: str, size: int = 30, colour: object = INK) -> Text:
    return Text(text, font_size=size, color=colour)


def doors(opened: bool = False) -> VGroup:
    row = VGroup()
    for label in "123":
        box = Rectangle(width=1.4, height=2.0, stroke_color=INK, fill_color=PLATE, fill_opacity=0.15)
        row.add(VGroup(box, tx(label, 32).move_to(box.get_top() + DOWN * 0.4)))
    row.arrange(RIGHT, buff=0.8).move_to(UP * 1.0)
    if opened:
        row[2][0].set_fill(PLATE, 0.9)
    return row


class ConditioningTraps(LessonScene):
    def construct(self) -> None:
        self.add(tx("Monty Hall, hidden rules and independence", 30, GHOST).to_corner(UL))
        self.panel, self.work = VGroup(), VGroup()
        steps = "question intuition derivation hidden_rule simpson independence answer recap"
        for step in steps.split():
            getattr(self, step)()

    def put(self, *new: object, at: object = RIGHT * 3.4) -> list:
        old, self.panel = self.panel, VGroup(*new).arrange(DOWN, buff=0.45).move_to(at)
        return [FadeOut(old), FadeIn(self.panel)]

    def clear(self) -> FadeOut:
        gone = FadeOut(self.panel, *self.work)
        self.panel, self.work = VGroup(), VGroup()
        return gone

    def question(self) -> None:
        row = doors()
        pick = tx("your pick", 26, PEACH).next_to(row[0], DOWN, 0.2)
        self.say(FadeIn(row, pick), hold=0.4)
        goat = tx("goat", 28, GHOST).move_to(row[2])
        self.say(row[2][0].animate.set_fill(PLATE, 0.9), FadeIn(goat))
        rule = tx(
            "the host knows; he opens an unpicked goat door,\nat random if two, and always offers the switch",
            28,
        )
        self.say(*self.put(rule, at=DOWN * 1.7), hold=0.4)
        ask = tx("switch?", 40, PEACH), tx("tempting: fifty-fifty", 28, GHOST)
        self.say(*self.put(*ask, at=DOWN * 1.7), hold=0.4)
        self.say(*self.put(tx("condition on what the host did", 34, PEACH), at=DOWN * 1.7))
        self.work.add(row, pick, goat)

    def intuition(self) -> None:
        grid = VGroup(*(Square(0.28, stroke_color=INK, stroke_width=2) for _ in range(100)))  # 100 doors
        grid.arrange_in_grid(10, 10, buff=0.06).move_to(LEFT * 3.3 + DOWN * 0.1)
        mine = tx("1/100", 36, PEACH).move_to(RIGHT * 3.4 + UP * 1.0)
        grid[0].set_fill(PEACH, 0.8)
        self.say(self.clear(), FadeIn(grid, mine), hold=0.3)
        self.work.add(grid, mine)
        other = grid[99]
        self.say(
            VGroup(*grid[1:99]).animate.set_stroke(opacity=0.15), other.animate.set_fill(MINT, 0.8), hold=0.4
        )
        win = tx("99/100", 36, MINT).move_to(RIGHT * 3.4 + DOWN * 0.4)
        self.say(FadeIn(win), Indicate(other, color=MINT))
        self.work.add(win)
        stay, switch = many_doors(3)
        row = doors(opened=True)
        one = mx(tex(stay), 44, PEACH).next_to(row[0], DOWN, 0.4)
        goat = tx("goat", 28, GHOST).move_to(row[2])
        two = mx(tex(switch), 44, MINT).next_to(row[1], DOWN, 0.4)
        self.say(self.clear(), FadeIn(row, one, two, goat), hold=0.5)
        check = tx("the host's rule: prove it by conditioning", 30, GHOST).move_to(DOWN * 2.2)
        self.say(FadeIn(check))
        self.work.add(row, one, two, goat, check)

    def table(self, rule: str) -> list[list[MathTex]]:
        rows = []
        for k, (p, j, q) in enumerate(zip(RULES[rule], joint(rule), posterior(rule), strict=True)):
            cols = [
                (rf"\text{{car behind }}{k + 1}", 32, INK, -4.6),
                (tex(THIRD), 36, MINT, -2.4),
                (rf"\times {tex(p)}", 36, INK, -0.9),
                (rf"= {tex(j)}", 36, PEACH, 0.9),
                (rf"\to {tex(q)}", 36, PEACH, 3.4),
            ]
            rows.append([mx(t, size, c).move_to([x, 1.4 - 0.9 * k, 0]) for t, size, c, x in cols])
        return rows

    def total_row(self, rule: str) -> MathTex:
        parts = " + ".join(tex(j) for j in joint(rule) if j)
        return mx(rf"P(\text{{opens 3}}) = {parts} = {tex(opens_three(rule))}", 36).move_to(DOWN * 1.4)

    def derivation(self) -> None:
        rows = self.table("knowing")
        head = tx("you hold door 1; we watch for the host opening door 3", 28, PEACH)
        self.say(self.clear(), *self.put(head, at=UP * 2.5), *(FadeIn(*r[:2]) for r in rows), hold=0.4)
        self.say(Write(rows[0][2]), hold=0.4)
        self.say(Write(rows[0][3]))
        self.say(Write(rows[1][2]), Write(rows[1][3]), hold=0.4)
        self.say(Write(rows[2][2]), Write(rows[2][3]))
        total = self.total_row("knowing")
        self.say(Write(total), hold=0.4)
        div = mx(rf"\div\, {tex(opens_three('knowing'))}", 36, GHOST).move_to([3.4, 1.95, 0])
        self.say(Write(div), hold=0.4)
        self.say(Write(rows[0][4]), hold=0.4)
        verdict = tx("switch 2/3 · stay 1/3", 34, MINT).move_to(DOWN * 2.4)
        self.say(Write(rows[1][4]), FadeIn(verdict), hold=0.4)
        self.work.add(*(m for r in rows for m in r[:4]), rows[0][4], rows[1][4], total, div, verdict)
        self.same_sight()

    def same_sight(self) -> None:
        rows = self.table("always3")
        rule = tx("rule: door 3 whenever he can", 28, PEACH)
        self.say(self.clear(), *self.put(rule, at=UP * 2.5), *(FadeIn(*r[:2]) for r in rows), hold=0.4)
        self.say(*(Write(m) for r in rows for m in r[2:4]), hold=0.9)
        total = self.total_row("always3")
        self.say(Write(total), Write(rows[0][4]), hold=0.9)
        info = tx("the rule is the information", 34, PEACH).move_to(DOWN * 2.4)
        self.say(FadeIn(info))
        self.work.add(*(m for r in rows for m in r[:4]), rows[0][4], total, info)

    def hidden_rule(self) -> None:
        hold, other = fall_split()
        half = tex(Fraction(1, 2))
        title = tx("Monty Fall: a random host who shows a goat", 32, PEACH).move_to(UP * 2.3)
        a = mx(rf"\text{{I hold the car: }} {tex(THIRD)} \times 1", 38).move_to(UP * 0.8)
        b = mx(rf"\text{{I do not: }} {tex(1 - THIRD)} \times {half}", 38).move_to(DOWN * 0.2)
        win = rf"\Rightarrow \text{{switch wins }} {tex(fall_switch())}"
        eq = mx(rf"{tex(hold)} = {tex(other)} {win}", 38, PEACH).move_to(DOWN * 1.3)
        self.say(self.clear(), FadeIn(title), hold=0.4)
        self.say(Write(a))
        self.say(Write(b), hold=0.4)
        self.say(Write(eq), hold=0.3)
        self.work.add(title, a, b, eq)
        process = tx("conditional probability: a statement\nabout a process", 36).move_to(UP * 0.4)
        ask = tx("how was the evidence generated?", 34, PEACH).next_to(process, DOWN, 0.5)
        self.say(self.clear(), FadeIn(process, ask), hold=0.3)
        self.work.add(process, ask)

    def simpson(self) -> None:
        xs, ys, strategies = (-1.6, 1.6, 4.8), (1.4, 0.2), "AB"
        columns = zip(("calm", "volatile", "all trades"), xs, strict=True)
        heads = VGroup(*(tx(t, 28, GHOST).move_to([x, 2.3, 0]) for t, x in columns))
        names = VGroup(
            *(tx(f"strategy {n}", 28).move_to([-4.8, y, 0]) for n, y in zip(strategies, ys, strict=True))
        )
        self.say(self.clear(), FadeIn(heads, names), hold=0.3)
        cells = {}
        for (n, y), regime in product(zip(strategies, ys, strict=True), range(3)):
            wins, trades, share = rate(n, None if regime == 2 else regime)
            note = f"≈ {share * 100:.1f}%" if regime == 2 else f"{share * 100:.0f}%"
            cells[n, regime] = tx(f"{wins} of {trades}\n{note}", 28).move_to([xs[regime], y, 0])
        self.say(FadeIn(cells["A", 0], cells["B", 0]), hold=0.4)
        self.say(FadeIn(cells["A", 1], cells["B", 1]), hold=0.4)
        better = tx("A is better in each regime", 32, MINT).move_to(DOWN * 1.6)
        self.say(*(cells["A", r].animate.set_color(MINT) for r in range(2)), FadeIn(better))
        self.say(FadeIn(cells["A", 2]), hold=0.9)
        self.say(FadeIn(cells["B", 2]), hold=0.9)
        self.work.add(heads, names, better, *cells.values())
        notes = [
            ("A traded mostly in the bad regime", INK),
            ("Simpson's paradox: the mix is the hidden rule", PEACH),
        ]
        notes.append(("compare within a regime, or know why the mixes differ", MINT))
        for k, (text, colour) in enumerate(notes):
            extra = [Indicate(cells["A", 2], color=PEACH)] if k == 0 else []
            self.say(*extra, *self.put(tx(text, 30, colour), at=DOWN * 2.4))

    def independence(self) -> None:
        formula = mx(r"P(\text{both}) = P(\text{one})\,P(\text{other})", 44, PEACH).move_to(UP * 0.5)
        self.say(Succession(self.clear(), Write(formula)))
        cells = VGroup(*(VGroup(Square(1.3, stroke_color=INK), tx(o, 28)) for o in ("HH", "HT", "TH", "TT")))
        for cell in cells:
            cell[1].move_to(cell[0])
        cells.arrange_in_grid(2, 2, buff=0.1).move_to(LEFT * 3.6 + DOWN * 0.5)
        events = ("A: the first is heads", "B: the second is heads", "C: both the same")
        legend = VGroup(*(tx(t, 28) for t in events)).arrange(DOWN, aligned_edge=LEFT)
        self.say(
            formula.animate.move_to(UP * 2.4).scale(0.8),
            FadeIn(cells, legend.move_to(RIGHT * 3.4 + UP * 1.0)),
            hold=0.4,
        )
        self.work.add(formula, cells, legend)
        half, pair = chance("A"), chance("A", "B")
        triple, cube = chance("A", "B", "C"), half**3
        side = DOWN * 1.2 + RIGHT * 3.0
        each = mx(rf"P(A) = P(B) = P(C) = {tex(chance('C'))}", 34)
        pairs = mx(rf"P(A,B) = P(A,C) = P(B,C) = {tex(pair)} = {tex(half)} \times {tex(half)}", 34)
        self.say(*self.put(each, pairs, at=side), hold=0.4)
        three = mx(rf"P(A,B,C) = {tex(triple)} \neq {tex(cube)}", 38, PEACH)
        self.say(cells[0].animate.set_fill(PEACH, 0.5), *self.put(three, at=side), hold=0.9)
        last = tx("pairwise independent is not\nmutually independent", 32, MINT)
        self.say(*self.put(last, at=side), hold=0.3)

    def answer(self) -> None:
        stay, switch = many_doors(3)
        ans = tx("switch", 60, PEACH).move_to(UP * 1.9)
        odds = mx(rf"\text{{switch }} {tex(switch)} \qquad \text{{stay }} {tex(stay)}", 40).next_to(
            ans, DOWN, 0.5
        )
        self.say(self.clear(), FadeIn(ans, odds), hold=0.3)
        quotes = ['"my first pick is right a third of the time;\nthe reveal does not change that"']
        quotes.append('"so the other door has two thirds;\nthe host knew, so he never shows the car"')
        group = VGroup(*(tx(q, 30, GHOST) for q in quotes)).arrange(DOWN, buff=0.4).move_to(DOWN * 1.2)
        self.say(FadeIn(group[0]), hold=0.3)
        self.say(FadeIn(group[1]), hold=0.3)
        caveat = tx(f"a random host, or door 3 whenever he can: {fall_switch()}", 30, MINT).move_to(
            DOWN * 2.8
        )
        self.say(FadeIn(caveat))
        self.work = VGroup(ans, odds, group, caveat)

    def recap(self) -> None:
        _, switch = many_doors(100)
        points = [
            f"The host's rule is evidence: knowing host {many_doors(3)[1]}",
            f"A random host: {fall_switch()}; a hundred doors: {switch}",
            "Conditional probability: a statement about a process",
            "Simpson: win in each regime, lose overall; pairwise is not mutual",
        ]
        rows = VGroup(*(tx(p, 30) for p in points)).arrange(DOWN, aligned_edge=LEFT).shift(UP * 0.6)
        self.say(self.clear(), FadeIn(rows[0]))
        for row in rows[1:]:
            self.say(FadeIn(row))
        page = tx("Page: the four-door rule change, the random child", 28, PEACH).next_to(rows, DOWN, 0.6)
        self.say(FadeIn(page))
        drill = tx("Chapter drill: Monty Hall by enumeration and simulation, exercises", 28, PEACH)
        self.say(FadeIn(drill.next_to(page, DOWN, 0.3)))
