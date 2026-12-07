"""Ch. 0, Mental maths and how to drill: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction

from manim import (
    DL,
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    UL,
    UP,
    Axes,
    Circle,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    Line,
    MathTex,
    Rectangle,
    Succession,
    Text,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, MONO, PEACH, PLATE, LessonScene

PASS_MARK, TARGETS, DAILY = 54, (30, 50, 65, 75), 25
FLOW_RUN, PREP, COLD = "75 questions in 8 to 10 minutes", "8 to 10 weeks", "15 to 30 minutes"
ROWS = ["around a middle", "round and adjust", "powers of two", "shift the decimal", "one over 13"]
ROWS += ["when to guess", "drill and logs"]
MID = RIGHT * 1.9
CELL, SIDE = 0.24, 18
LOG_HEAD = ["date", "test", "score", "wrong", "target", "note"]
LOG_ROW = ["2026-12-07", "Zetamac, 2 minutes", "32", "1", "50", "slow on two-digit times tables"]
MISS_HEAD = ["date", "problem", "source", "what went wrong", "re-solve date", "solved cold?"]
MISS_ROW = ["2026-12-07", "17 × 19", "Flow sample", "tool", "2026-12-08", "no"]


def seconds_each(questions: int = 80, minutes: int = 8) -> float:
    return minutes * 60 / questions


def around_middle(low: int, high: int) -> tuple[int, int, int]:
    middle, gap = (low + high) // 2, (high - low) // 2
    return middle, gap, middle * middle - gap * gap


def square_strips(side: int = SIDE) -> tuple[int, int, int]:
    return side, side - 1, side - (side - 1)


def round_adjust(number: int, factor: int, rounded: int) -> tuple[int, int, int]:
    return rounded * factor, (rounded - number) * factor, number * factor


def power_of_two_square(exponent: int = 8) -> tuple[int, int, int]:
    return 2**exponent, 2 * exponent, (2**exponent) ** 2


def shift_decimal() -> tuple[Fraction, Fraction, Fraction]:
    """365 = 36.5 times 10 and 3.65 = 36.5 over 10, so the product is 36.5 squared, which is 36 * 37 + 1/4."""
    middle = Fraction(365, 10)
    return middle, middle * middle, int(middle) * (int(middle) + 1) + Fraction(1, 4)


def one_over(number: int = 13, near: int = 8) -> tuple[int, float, float, float, float]:
    return number * near, 1 / number, round(1 / number, 2), round(1 / number, 3), (number * near - 100) / 100


def guess_value(chance: float, penalty: float) -> float:
    return chance - penalty * (1 - chance)


def break_even(penalty: int) -> Fraction:
    return Fraction(penalty, penalty + 1)


def num(value: float | Fraction) -> str:
    """A number as typed in LaTeX: whole numbers with thousands set apart."""
    return f"{int(value):,}".replace(",", "{,}") if value == int(value) else f"{float(value):g}"


def frac(value: Fraction) -> str:
    return rf"\tfrac{{{value.numerator}}}{{{value.denominator}}}"


def tex(code: str, size: int = 44, colour: object = INK) -> MathTex:
    return MathTex(code, font_size=size, color=colour)


def words(text: str, size: int = 34, colour: object = INK) -> Text:
    return Text(text, font_size=size, color=colour)


def stack(*mobs: object, buff: float = 0.6, edge: object = ORIGIN, y: float = 0.3) -> VGroup:
    return VGroup(*mobs).arrange(DOWN, buff=buff, aligned_edge=edge).move_to(MID + UP * y)


def log_card(title: str, head: list[str], row: list[str]) -> VGroup:
    names = Text("\n".join(head), font=MONO, font_size=22, color=GHOST, t2c={"what went wrong": PEACH})
    values = Text("\n".join(row), font=MONO, font_size=22, color=INK, t2c={"tool": PEACH})
    table = VGroup(names, values.next_to(names, RIGHT, 0.6, aligned_edge=UP)).move_to(MID + DOWN * 0.1)
    return VGroup(words(title, 32, PEACH).next_to(table, UP, 0.5), table)


def block(size: tuple[float, float], at: tuple[float, float], colour: object, fill: float = 0.7) -> VGroup:
    box = Rectangle(width=size[0], height=size[1], color=colour, stroke_width=4)
    box.set_fill(PLATE if colour is GHOST else colour, fill).move_to([*at, 0])
    low = box.get_corner(DL)
    lines = [
        Line(low + RIGHT * i * CELL, low + RIGHT * i * CELL + UP * size[1])
        for i in range(1, round(size[0] / CELL))
    ]
    lines += [
        Line(low + UP * j * CELL, low + UP * j * CELL + RIGHT * size[0])
        for j in range(1, round(size[1] / CELL))
    ]
    return VGroup(box, *(line.set_stroke(GHOST, 1, 0.5) for line in lines))


def clock() -> VGroup:
    hand = Line(ORIGIN, UP * 0.45, color=PEACH, stroke_width=5)
    ring = Circle(radius=0.6, color=GHOST).set_fill(PLATE, 1)
    label = words("6 s", 30, PEACH).next_to(ring, RIGHT, 0.2)
    return VGroup(ring, hand, label).move_to(LEFT * 5.6 + UP * 2.3)


class MentalMaths(LessonScene):
    def construct(self) -> None:
        self.add(words("Mental maths and how to drill", 30, GHOST).to_corner(UL))
        self.clock, self.cur = clock(), VGroup()
        self.rows = VGroup(*(words(f"{i + 1}  {r}", 22, GHOST) for i, r in enumerate(ROWS)))
        self.rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(LEFT * 4.9 + DOWN * 0.6)
        for section in (self.question, self.intuition, self.derivation, self.tricks, self.guessing):
            section()
        self.back()
        self.recap()

    def put(
        self, *mobs: object, row: int | None = None, keep: bool = False, also: tuple = (), hold: float = 0
    ) -> None:
        old = self.cur
        self.cur = VGroup(*self.cur, *mobs) if keep else VGroup(*mobs)
        anims = [FadeIn(*mobs)] if keep or not len(old) else [FadeOut(old), FadeIn(*mobs)]
        lit = [r.animate.set_color(PEACH if j == row else GHOST) for j, r in enumerate(self.rows)]
        self.say(*anims, *(lit if row is not None else []), *also, hold=hold)

    def question(self) -> None:
        count = tex(r"80 \text{ questions} \div 8 \text{ minutes} = 6 \text{ s each}", 40)
        count.move_to(MID + UP * 1.4)
        ask = tex(r"17 \times 19 = \,?", 76, PEACH).move_to(MID + DOWN * 0.6)
        self.say(FadeIn(self.clock), Succession(Write(count), Write(ask)), run_time=4)
        self.cur = VGroup(count, ask)
        gates = ("Optiver: 80 questions in 8 minutes", f"Flow Traders: {FLOW_RUN}")
        note = words("both reported on Glassdoor", 24, GHOST)
        self.put(stack(*(words(g, 30) for g in gates), note, buff=0.6, edge=LEFT, y=0.6))
        fail = Text("Candidates fail on speed,\nnot on knowledge.", font_size=44, t2c={"speed": PEACH})
        self.put(stack(fail), also=(Indicate(self.clock, color=PEACH),))
        plan = words("1 trick for 17 × 19\n4 more tricks\n1 rule for guessing", 36, PEACH)
        self.put(stack(plan), also=(FadeIn(self.rows),))

    def intuition(self) -> None:
        optiver = words(f"Optiver: pass mark about {PASS_MARK} of 80", 32)
        self.put(stack(optiver, tex(r"\text{Flow: } +1 \text{ right}, \; -3 \text{ wrong}", 40), edge=LEFT))
        slow = (tex(r"17 \times 19", 80), words("digit by digit: far too slow", 34, PEACH))
        self.put(stack(*slow), also=(Indicate(self.clock, color=PEACH),), hold=0.4)
        middle, gap, _ = around_middle(17, 19)
        left, step = MID + LEFT * 2.2 + UP * 0.2, 2.2
        shapes = [Line(left + LEFT * 0.8, left + RIGHT * (2 * step + 0.8), color=GHOST)]
        for i, n in enumerate((middle - gap, middle, middle + gap)):
            colour, spot = (PEACH if n == middle else INK), left + RIGHT * step * i
            shapes += [Dot(spot, color=colour), tex(str(n), 48, colour).move_to(spot + DOWN * 0.7)]
        shapes.append(words("the easy middle", 28, PEACH).move_to(left + RIGHT * step + UP * 0.7))
        self.put(*shapes, row=0)
        asks = (
            tex(rf"{middle}^2 = {middle**2}", 60),
            tex(rf"17 \times 19 = {middle**2} - \text{{?}}", 60, PEACH),
        )
        self.put(stack(*asks, buff=0.7))

    def derivation(self) -> None:
        lost, gained, net = square_strips()
        middle, gap, answer = around_middle(17, 19)
        u, bottom = CELL, -SIDE * CELL / 2
        top, left = -bottom, -0.5 - SIDE * CELL / 2
        right, tall = left + SIDE * u, (SIDE - 1) * u
        body = block((SIDE * u, tall), (left + SIDE * u / 2, bottom + tall / 2), GHOST)
        strip = block((SIDE * u, u), (left + SIDE * u / 2, top - u / 2), GHOST)
        area = tex(rf"{SIDE}^2 = {middle**2}", 44).move_to(RIGHT * 4.6 + UP * 1.0)
        self.put(body, strip, area, row=0)
        off = tex(rf"-{lost}", 36, LAVENDER).move_to([right + 0.9, top + 0.5 - u / 2, 0])
        lift = strip.animate.set_fill(LAVENDER, 0.6).set_stroke(LAVENDER).shift(UP * 0.5)
        self.put(off, keep=True, also=(lift,))
        column = block((u, tall), (right + u / 2, bottom + tall / 2), MINT, 0.6)
        on = tex(rf"+{gained}", 40, MINT).next_to(column, DOWN, 0.15)
        self.put(column, on, keep=True)
        miss = block((u, u), (right + u / 2, top - u / 2), PEACH, 0)
        short = tex(rf"{net} \text{{ cell short}}", 34, PEACH).next_to(miss, RIGHT, 0.25)
        self.put(miss, short, keep=True, also=(FadeOut(strip, off),))
        result = tex(rf"17 \times 19 = {SIDE}^2 - {gap**2} = {answer}", 36, PEACH)
        self.put(result.move_to(RIGHT * 4.6), keep=True)
        general = tex(r"(m-g)(m+g) = m^2 - g^2", 40).move_to(RIGHT * 4.6 + DOWN * 1.2)
        self.put(general, keep=True)

    def tricks(self) -> None:
        adj = round_adjust(47, 8, 50)
        self.put(tex(r"47 \times 8", 64).move_to(MID + UP * 2.2), row=1)
        steps = (
            tex(rf"47 \to 50,\quad 50 \times 8 = {adj[0]}", 42),
            tex(rf"3 \times 8 = {adj[1]},\quad {adj[0]} - {adj[1]} = {adj[2]}", 42, PEACH),
        )
        self.put(stack(*steps, buff=0.5, y=0.6), keep=True, hold=1.2)
        _, expo, square = power_of_two_square()
        power = tex(rf"256^2 = (2^8)^2 = 2^{{{expo}}} = {num(square)}", 44, PEACH)
        self.put(stack(power), row=2, hold=0.8)
        half, product, _ = shift_decimal()
        head = tex(r"365 \times 3.65", 64).move_to(MID + UP * 2.2)
        parts = (tex(rf"365 = {num(half)} \times 10", 42), tex(rf"3.65 = {num(half)} \div 10", 42))
        self.put(head, stack(*parts, buff=0.5, y=0.7), row=3)
        step = rf"{int(half)} \cdot {int(half) + 1} + 0.25"
        both = tex(rf"365 \times 3.65 = {num(half)}^2 = {step} = {num(product)}", 36, PEACH)
        self.put(both.move_to(MID + DOWN * 0.9), keep=True, hold=1.0)
        hundred, exact, rounded, *_ = one_over()
        self.put(tex(rf"13 \times 8 = {hundred} > 100", 52).move_to(MID + UP * 0.8), row=4)
        final = tex(rf"\tfrac{{1}}{{13}} \approx {exact:.4f} \to {rounded}", 52, PEACH)
        self.put(final.move_to(MID + DOWN * 0.8), keep=True)

    def guessing(self) -> None:
        rule = tex(r"\text{right: } +1 \quad \text{wrong: } -k \quad \text{skip: } 0", 40)
        self.put(rule.move_to(MID + UP * 2.4), row=5)
        average = tex(r"\text{average} = p - k\,(1-p)", 44, PEACH)
        self.put(average.move_to(MID + UP * 1.2), keep=True)
        line = tex(r"p - k(1-p) > 0 \iff p(1+k) > k \iff p > \tfrac{k}{k+1}", 33, PEACH)
        self.put(line.move_to(MID), keep=True)
        self.axes = Axes(
            x_range=[0, 1, 0.25],
            y_range=[-3, 1, 1],
            x_length=6,
            y_length=3.4,
            axis_config={"color": GHOST, "include_tip": False, "include_ticks": False},
        ).move_to(MID + DOWN * 0.8)
        label = words("average score of a guess, against your chance p of being right", 22, GHOST)
        self.put(
            self.axes,
            label.next_to(self.axes, UP, 0.15),
            *self.line_for(3, PEACH, 2),
            also=(FadeOut(rule, average, line),),
        )
        self.put(*self.line_for(0, MINT, 0), *self.line_for(1, LAVENDER, 1), keep=True)

    def line_for(self, penalty: int, colour: object, slot: int) -> list:
        """The score of a guess against p for one penalty, with its break-even point on the axis."""
        mark = break_even(penalty)
        curve = self.axes.plot(
            lambda p: guess_value(p, penalty), x_range=[0, 1], color=colour, stroke_width=6
        )
        dot = Dot(self.axes.c2p(float(mark), 0), color=colour, radius=0.1)
        tag = tex(rf"k={penalty}:\ {frac(mark) if penalty else 0}", 32, colour)
        return [curve, dot, tag.move_to(self.axes.get_corner(UL) + UP * 0.75 + RIGHT * (0.9 + 1.9 * slot))]

    def back(self) -> None:
        _, _, answer = around_middle(17, 19)
        done = tex(rf"17 \times 19 = {SIDE}^2 - 1 = {answer}", 64, PEACH)
        self.put(stack(done), row=0, also=(Indicate(self.clock, color=PEACH),), hold=0.9)
        targets = tex(r" \to ".join(map(str, TARGETS)), 64, PEACH)
        self.put(
            stack(words("Zetamac, 2 minutes", 36), targets, words("techinterview.org plan", 24, GHOST)), row=6
        )
        self.put(
            stack(words(f"{PREP} of daily practice", 36), words(f"about {DAILY} minutes a day", 36, PEACH))
        )
        steps = (
            f"1  puzzles: cold, {COLD}",
            "2  re-derive it the next day",
            "3  re-solve misses, never re-read",
        )
        self.put(stack(*(words(t, 34, PEACH if t[0] == "3" else INK) for t in steps), buff=0.5, edge=LEFT))
        self.put(log_card("Mental-maths log, one row", LOG_HEAD, LOG_ROW))
        self.put(log_card("Misses log, one row", MISS_HEAD, MISS_ROW))
        kinds = words("tool · arithmetic · misread · no idea", 30, PEACH).move_to(MID + DOWN * 2.2)
        self.put(kinds, keep=True)
        line = tex(rf"+1,\ -3: \quad p > \tfrac{{3}}{{3+1}} = {frac(break_even(3))}", 56, PEACH)
        self.put(stack(line), row=5)

    def recap(self) -> None:
        points = [
            "Speed gates: 80 in 8, +1 / −3.",
            "Five tricks, one reason each.",
            "Guess only above k / (k + 1).",
            "Drill cold, re-solve, keep both logs.",
        ]
        rows = VGroup(*(words(p, 34, INK) for p in points)).arrange(DOWN, aligned_edge=LEFT)
        rows.move_to(MID + UP * 0.8)
        more = words("Page: the logs to copy · Notebook: code cells", 26, PEACH)
        self.say(FadeOut(self.cur), *(r.animate.set_color(INK) for r in self.rows), FadeIn(rows[0]))
        for row in rows[1:3]:
            self.say(FadeIn(row))
        self.say(FadeIn(rows[3]), FadeIn(more.next_to(rows, DOWN, 0.8)))
