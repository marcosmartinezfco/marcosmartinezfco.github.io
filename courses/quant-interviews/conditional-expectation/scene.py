"""Step 31, Condition on what you've seen: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from itertools import permutations, product

import manim as mn
from video_style import GHOST, INK, MINT, PEACH, PLATE, LessonScene

TITLE = "Condition on what you've seen: E[X | Y] and Adam's law"
RANKS, FACES = range(1, 14), range(1, 7)
XS = (-2.7, -0.9, 0.9, 2.7)
TAG_Y, ROW1, ROW2, ROW3, LINE_Y = 0.8, -0.25, -1.05, -2.0, -3.5
DICE_X = (-2.4, 0.0, 2.4)
FACE_MEAN = Fraction(sum(FACES), len(FACES))


def card_mean() -> Fraction:
    return Fraction(sum(RANKS), len(RANKS))


PRICE = 4 * card_mean()


def rest_mean(x: int) -> Fraction:
    return Fraction(sum(RANKS) - x, 12)


def quote(x: int) -> Fraction:
    return x + 3 * rest_mean(x)


def mean_quote() -> Fraction:
    return sum(quote(x) for x in RANKS) / len(RANKS)


def deal_averages() -> dict[int, Fraction]:
    """Brute force: the average sum over every ordered deal, grouped by the first card."""
    totals, counts = dict.fromkeys(RANKS, 0), dict.fromkeys(RANKS, 0)
    for deal in permutations(RANKS, 4):
        totals[deal[0]] += sum(deal)
        counts[deal[0]] += 1
    return {x: Fraction(totals[x], counts[x]) for x in RANKS}


def heads_mean() -> Fraction:
    return sum(Fraction(n, 2) for n in FACES) / 6


def three_dice_mean(total: int = 14) -> Fraction:
    rolls = [r for r in product(FACES, repeat=3) if sum(r) == total]
    return Fraction(sum(r[0] for r in rolls), len(rolls))


def wait_given(k: int) -> Fraction:
    return Fraction(6, 7 - k)


def wait_mean() -> Fraction:
    return sum(wait_given(k) for k in FACES) / 6


def duel_terms() -> tuple[Fraction, Fraction, Fraction]:
    """Step one's dice game: Alice wins now, Bob wins now, nobody wins (restart)."""
    now = Fraction(1, 6)
    return now, (1 - now) * now, (1 - now) ** 2


def num(v: Fraction) -> str:
    return str(v.numerator) if v.denominator == 1 else rf"\frac{{{v.numerator}}}{{{v.denominator}}}"


def words(s: str, size: int = 30, colour: object = INK) -> mn.Text:
    return mn.Text(s, font_size=size, color=colour)


def tex(s: str, size: int = 42, colour: object = INK) -> mn.MathTex:
    return mn.MathTex(s, font_size=size, color=colour)


def at(mob: mn.Mobject, y: float, x: float = 0.0) -> mn.Mobject:
    return mob.move_to(mn.RIGHT * x + mn.UP * y)


def height(value: Fraction | float) -> float:
    return -2.0 + (float(value) - 22) * 0.38


def card(label: str, colour: object = GHOST, side: float = 1.2) -> mn.VGroup:
    box = mn.RoundedRectangle(
        width=side, height=side * 4 / 3, corner_radius=0.12, color=colour, stroke_width=4
    )
    return mn.VGroup(box.set_fill(PLATE, 0.8), words(label, 40, colour).move_to(box))


def table(top: list[str], bottom: list[str], names: tuple[str, str], y: float) -> mn.VGroup:
    """Two rows of maths cells in aligned columns, with a name for each row on the left."""
    xs = [1.2 + 1.3 * (i - (len(top) - 1) / 2) for i in range(len(top))]
    cells = [at(tex(a, 40), y + 0.5, x) for a, x in zip(top, xs, strict=True)]
    cells += [at(tex(b, 40, MINT), y - 0.5, x) for b, x in zip(bottom, xs, strict=True)]
    labels = [at(words(s, 26, GHOST), y + dy, xs[0] - 2.4) for s, dy in zip(names, (0.5, -0.5), strict=True)]
    return mn.VGroup(*cells, *labels)


class ConditionalExpectation(LessonScene):
    def construct(self) -> None:
        self.add(words(TITLE, 30, GHOST).to_corner(mn.UL))
        self.m: dict[str, mn.Mobject] = {}
        self.line = mn.NumberLine(
            x_range=[20, 36, 2], length=11, color=GHOST, include_numbers=True, font_size=24
        )
        self.line.move_to(mn.UP * LINE_Y)
        self.question()
        self.intuition()
        self.derivation()
        self.count()
        self.coins_and_dice()
        self.first_step()
        self.back()
        self.recap()

    def add_to(self, **new: mn.Mobject) -> mn.VGroup:
        self.m.update(new)
        return mn.VGroup(*new.values())

    def fi(self, key: str, mob: mn.Mobject) -> mn.FadeIn:
        return mn.FadeIn(self.add_to(**{key: mob}))

    def sf(self, key: str, s: str, y: float, size: int = 32, colour: object = INK) -> mn.FadeIn:
        return self.fi(key, at(words(s, size, colour), y))

    def tw(self, key: str, s: str, y: float, size: int = 42, colour: object = INK) -> mn.Write:
        return mn.Write(self.add_to(**{key: at(tex(s, size, colour), y)}))

    def out(self, *keys: str) -> mn.FadeOut:
        return mn.FadeOut(*(self.m.pop(k) for k in keys), run_time=0.4)

    def swap(self, **new: mn.Mobject) -> mn.Succession:
        return mn.Succession(self.out(*self.m), mn.FadeIn(self.add_to(**new)))

    def mark(self, key: str, value: Fraction, label: str, colour: object) -> mn.FadeIn:
        dot = mn.Dot(self.line.n2p(float(value)), color=colour, radius=0.12)
        return self.fi(key, mn.VGroup(dot, words(label, 24, colour).next_to(dot, mn.UP, 0.45)))

    def flip(self, i: int, label: str, colour: object = GHOST) -> mn.Transform:
        return mn.Transform(self.cards[i], card(label, colour).move_to(self.cards[i]))

    def under(self, key: str, items: list[str], colour: object, xs: tuple[float, ...] = XS) -> mn.FadeIn:
        return self.fi(
            key, mn.VGroup(*(at(tex(s, 34, colour), TAG_Y, x) for s, x in zip(items, xs, strict=True)))
        )

    def question(self) -> None:
        self.cards = mn.VGroup(*(at(card("?"), 2.1, x) for x in XS))
        note = "reported at DRW on prep sites (Glassdoor)\nrules: one card per rank, no replacement"
        paid = self.sf("paid", "you are paid S, the sum of the four", ROW1)
        self.say(mn.Succession(self.fi("cards", self.cards), mn.Wait(4), paid), run_time=6)
        self.say(self.flip(0, "12", PEACH), self.sf("ask", "Where do you quote?", ROW2, 36, PEACH))
        self.say(self.sf("source", note, -2.2, 24, GHOST))
        plan = "a price for a sum, once part of it is known"
        self.say(mn.Succession(self.out("ask", "source"), self.sf("plan", plan, ROW2, 34, PEACH)))

    def intuition(self) -> None:
        total = r"1 + 2 + \cdots + 13 = 91 \;\Rightarrow\; \frac{91}{13} = 7"
        first = mn.AnimationGroup(
            self.flip(0, "?"), self.under("avgs", ["7"] * 4, MINT), self.tw("total", total, ROW1)
        )
        self.say(mn.Succession(self.out("paid", "plan"), first), run_time=2)
        price = rf"4 \times {num(card_mean())} = {num(PRICE)}"
        shown = mn.Succession(self.out("total"), self.tw("price", price, ROW1))
        self.say(
            shown, self.fi("line", self.line), self.mark("before", PRICE, "before: 28", GHOST), run_time=3
        )
        pool = self.tw("pool", r"\text{left: } 1, \dots, 11, 13", ROW1)
        self.say(self.flip(0, "12", PEACH), self.out("avgs", "price"), pool)
        rest = rest_mean(12)
        rows = mn.Succession(self.out("pool"), self.tw("rest", rf"91 - 12 = {num(rest * 12)}", ROW1))
        self.say(rows, self.under("shares", [num(rest)] * 3, MINT, XS[1:]), run_time=3)
        sum12 = rf"12 + 3 \cdot {num(rest)} = {num(quote(12))} = {float(quote(12))}"
        after = self.mark("after", quote(12), f"after a 12: {float(quote(12))}", PEACH)
        self.say(self.tw("sum12", sum12, ROW2), after, run_time=3)

    def derivation(self) -> None:
        brace = mn.Brace(self.cards[1:], mn.DOWN, color=MINT)
        letter = tex("R", 36, MINT).next_to(brace, mn.DOWN, 0.1)
        marks = mn.VGroup(at(tex("X_1", 36, PEACH), TAG_Y, XS[0]), brace, letter)
        start = mn.AnimationGroup(
            self.flip(0, "x", PEACH), self.fi("marks", marks), self.tw("split", "S = X_1 + R", ROW1)
        )
        self.say(mn.Succession(self.out("rest", "shares", "sum12"), start), run_time=3)
        take = self.tw("take", r"\text{quote} = x + (\text{average of } R)", ROW2)
        self.say(take, mn.Indicate(marks[0], color=INK))
        avg_r = self.tw("avg_r", r"\text{average of } R = 3 \cdot (91 - x) / 12", ROW3, 38, MINT)
        self.say(avg_r, run_time=3)
        steps = r"\text{quote} = x + 3 \cdot \frac{91-x}{12} = x + \frac{91-x}{4} = \frac{3x + 91}{4}"
        self.say(mn.Succession(self.out("take", "avg_r"), self.tw("steps", steps, ROW2, 34)), run_time=4)
        check = rf"x = 12:\; (36 + 91) / 4 = {quote(12)}"
        self.say(self.tw("check", check, ROW3, 40, PEACH), mn.Indicate(self.m["after"][0], color=INK))
        self.name_it()

    def name_it(self) -> None:
        named = tex(r"E[S \mid X_1 = x] = \frac{3x + 91}{4}")
        named = mn.VGroup(named, words("a number", 28, MINT).next_to(named, mn.RIGHT, 0.6))
        rv = tex(r"E[S \mid X_1] = \frac{3X_1 + 91}{4}")
        rv = mn.VGroup(rv, words("a random variable: your next quote", 28, PEACH).next_to(rv, mn.RIGHT, 0.6))
        named = mn.Write(self.add_to(named=at(named, -0.2)))
        self.say(mn.Succession(self.out("split", "steps", "check"), named), run_time=4)
        self.say(mn.Write(self.add_to(rv=at(rv, -1.2))), run_time=3)
        dots = mn.VGroup(*(mn.Dot(self.line.n2p(float(quote(x))), color=MINT, radius=0.07) for x in RANKS))
        mean = rf"\text{{average}} = (3 \cdot 7 + 91) / 4 = {num(mean_quote())}"
        spread = mn.LaggedStart(*(mn.FadeIn(d) for d in self.add_to(dots=dots)[0]), lag_ratio=0.15)
        self.say(spread, self.tw("mean", mean, -2.15, 38, MINT), run_time=5)
        today = "average of your next fair values = today's fair value"
        gone, today = self.out("named", "rv", "mean"), self.sf("today", today, ROW1, 32, PEACH)
        adam = self.sf("adam", "Adam's law", ROW2, 40, PEACH)
        pulse = mn.Indicate(self.m["before"][0], color=INK)
        self.say(mn.Succession(gone, pulse, mn.Wait(2), today, mn.Wait(2.6), adam), run_time=8)
        self.say(self.tw("law", r"E\big[\,E[S \mid X_1]\,\big] = E[S]", ROW3, 48), run_time=3)

    def count(self) -> None:
        brute = deal_averages()
        px = {x: (x - 7) * 0.8 for x in RANKS}
        labels = mn.VGroup(
            *(at(tex(str(x), 30, GHOST), -2.55, px[x]) for x in RANKS),
            at(words("first card", 24, GHOST), -3.2),
        )
        header = at(words("17,160 ordered deals · 1,320 for each first card", 28), 2.7)
        axis = at(words("average sum", 24, GHOST), 2.0, -5.2)
        self.say(self.swap(labels=labels, header=header, axis=axis), run_time=2)
        dots = mn.VGroup(
            *(mn.Dot(mn.RIGHT * px[x] + mn.UP * height(brute[x]), color=PEACH, radius=0.09) for x in RANKS)
        )
        trend = mn.Line(dots[0].get_center(), dots[-1].get_center(), color=MINT, stroke_width=3)
        formula = at(tex(r"\frac{3x + 91}{4}", 44, MINT), -0.6, 3.4)
        slope = at(tex(r"+\frac{3}{4}\ \text{per step}", 36, MINT), -0.5, 0.2)
        self.add_to(dots=dots, trend=trend, formula=formula, slope=slope)
        grow = mn.LaggedStart(*(mn.FadeIn(d) for d in dots), lag_ratio=0.2)
        self.say(
            grow, mn.Succession(mn.Wait(2), mn.Create(trend), mn.Write(slope), mn.Write(formula)), run_time=6
        )
        edge = mn.UP * height(28)
        flat = mn.DashedLine(mn.LEFT * 5.4 + edge, mn.RIGHT * 5.4 + edge, color=PEACH)
        tag = at(words("average of the 13 averages = 28", 28, PEACH), height(28) + 0.45, -3.0)
        self.add_to(flat=flat, tag=tag)
        self.say(mn.Create(flat), mn.FadeIn(tag), run_time=2)

    def coins_and_dice(self) -> None:
        recipe = "1  pick Y: what makes the rest easy\n2  the average given each Y\n3  average over Y"
        self.say(self.swap(recipe=at(words(recipe, 34), 0.5)), run_time=3)
        ask = "a die decides how many fair coins you flip\nexpected number of heads?"
        self.say(self.swap(ask=at(words(ask, 34), 0.5)))
        grid = table(
            [str(n) for n in FACES], [num(Fraction(n, 2)) for n in FACES], ("die n", "average heads"), 0.6
        )
        self.say(mn.Succession(self.out("ask"), self.fi("grid", grid)), run_time=2)
        result = rf"\text{{average over }} n:\; {num(FACE_MEAN)} \cdot \frac{{1}}{{2}} = {num(heads_mean())}"
        self.say(self.tw("result", result, -1.8, 44, PEACH), run_time=3)
        dice = {f"d{i}": at(card("?", PEACH if i == 0 else GHOST, 1.0), 1.6, x) for i, x in enumerate(DICE_X)}
        self.say(self.swap(**dice, total=at(words("sum = 14", 36, PEACH), 2.9)))
        avgs = mn.VGroup(*(at(tex(r"\text{avg}", 34, MINT), 0.4, x) for x in DICE_X))
        eq = r"\text{avg} + \text{avg} + \text{avg} = 14"
        self.say(self.fi("avgs", avgs), self.tw("eq", eq, -0.8, 40), run_time=3)
        third = num(three_dice_mean())
        each = mn.VGroup(*(at(tex(third, 36, MINT), 0.4, x) for x in DICE_X))
        done = at(tex(rf"3 \cdot {third} = 14", 44, PEACH), -0.8)
        self.say(mn.Transform(avgs, each), mn.Transform(self.m["eq"], done))

    def first_step(self) -> None:
        ask = "roll a die once, then roll until a roll is\nat least the first: how many further rolls?"
        self.say(self.swap(ask=at(words(ask, 34), 0.5)))
        chance = r"\text{chance} = \frac{7 - k}{6} \;\Rightarrow\; \text{wait} = \frac{6}{7 - k}"
        shown = mn.Succession(
            self.out("ask"),
            self.sf("first", "first roll = k", 2.5, 32, PEACH),
            self.tw("chance", chance, 1.4, 40),
        )
        self.say(shown, run_time=4)
        grid = table(
            [str(k) for k in FACES], [num(wait_given(k)) for k in FACES], ("first roll k", "wait"), 0.0
        )
        total = f"{float(sum(wait_given(k) for k in FACES)):.1f}"
        result = rf"\text{{sum}} = {total},\quad \frac{{{total}}}{{6}} = {float(wait_mean()):.2f}"
        late = mn.Succession(
            mn.FadeIn(self.add_to(grid=grid)), mn.Wait(9.5), self.tw("result", result, -1.9, 42, PEACH)
        )
        self.say(late, run_time=11.5)
        h6 = r"1 + \frac12 + \frac13 + \frac14 + \frac15 + \frac16"
        cancel = self.tw("cancel", r"\frac{1}{6} \cdot \frac{6}{7 - k} = \frac{1}{7 - k}", 1.0, 42, MINT)
        shown = mn.Succession(
            self.out("result", "grid", "chance"), cancel, mn.Wait(5.5), self.tw("h6", h6, -0.6, 42, PEACH)
        )
        self.say(shown, run_time=7.9)
        value = rf"= {wait_mean()} = {float(wait_mean()):.2f}"
        self.say(self.tw("value", value, -2.0, 42, PEACH), run_time=2)
        now, bob, restart = duel_terms()
        formula = r"\sum_{\text{first steps}} \text{chance} \times \text{average given that step}"
        self.say(self.swap(general=at(tex(formula, 38), 1.6)), run_time=3)
        eq = tex(rf"a = {num(now)} \cdot 1 + {num(bob)} \cdot 0 + {num(restart)} \cdot a", 42, MINT)
        step_one = at(mn.VGroup(words("step 1:", 28, GHOST), eq).arrange(mn.RIGHT, buff=0.5), -0.5)
        alice = self.sf("alice", "a = Alice's chance of winning", 0.4, 28, GHOST)
        self.say(self.fi("step_one", step_one), alice, run_time=3)

    def back(self) -> None:
        self.cards = mn.VGroup(*(at(card("?"), 2.1, x) for x in XS))
        price = at(tex(rf"4 \times {num(card_mean())} = {num(PRICE)}"), ROW1)
        before = rf"before: {num(PRICE)}"
        self.say(
            self.swap(cards=self.cards, price=price, line=self.line),
            self.mark("before", PRICE, before, GHOST),
            run_time=2,
        )
        sum12 = rf"12 + 3 \cdot {num(rest_mean(12))} = {num(quote(12))}"
        after = self.mark("after", quote(12), f"after a 12: {float(quote(12))}", PEACH)
        self.say(self.flip(0, "12", PEACH), self.tw("sum12", sum12, ROW2), after, run_time=3)
        dots = mn.VGroup(*(mn.Dot(self.line.n2p(float(quote(x))), color=MINT, radius=0.07) for x in RANKS))
        mean = rf"\text{{average of the next quotes}} = {num(mean_quote())}"
        self.say(self.fi("dots", dots), self.tw("mean", mean, ROW3, 40, MINT), run_time=3)
        rho = mn.VGroup(
            tex(r"\rho x", 54, PEACH), words("step 26: mean of one normal stock given the other", 26, GHOST)
        )
        laplace = mn.VGroup(
            tex(num(Fraction(2, 3)), 54, PEACH), words("step 29: the next flip of Laplace's coin", 26, GHOST)
        )
        rho, laplace = at(rho.arrange(mn.DOWN, buff=0.3), 1.3), at(laplace.arrange(mn.DOWN, buff=0.3), -1.3)
        self.say(self.swap(rho=rho, laplace=laplace), run_time=3)
        best = mn.VGroup(
            words("the best guess of S from the first card:", 32),
            words("smallest average squared error", 32, PEACH),
        )
        self.say(self.swap(best=at(best.arrange(mn.DOWN, buff=0.3), 0.5)))

    def recap(self) -> None:
        def pair(math: str, note: str, colour: object, y: float) -> mn.Mobject:
            return at(mn.VGroup(tex(math, 40), words(note, 28, colour)).arrange(mn.RIGHT, buff=0.5), y)

        number, variable = "a number: the fair value once you know y", "a random variable: your next quote"
        page = "Page: variants and interview problems  ·  Drill: exercises"
        top, second = pair(r"E[X \mid Y = y]", number, MINT, 2.4), pair(r"E[X \mid Y]", variable, PEACH, 1.5)
        self.say(self.swap(a=top, b=second), run_time=3)
        self.say(self.fi("c", pair(r"E\big[E[X \mid Y]\big] = E[X]", "Adam's law", PEACH, 0.5)), run_time=2)
        self.say(self.sf("d", "pick Y  ·  average given each y  ·  average over y", -0.4, 30), run_time=2)
        first = self.sf("e", "first-step analysis: Y is the first step", -1.3, 30)
        self.say(first, self.sf("f", page, -2.2, 26, PEACH), run_time=2)
        self.say(self.sf("g", "Next, step 32: a random number of terms", -3.1, 30, PEACH), run_time=2)
        self.wait(0.5)
