"""Step 8, Bayes' rule, odds and the base rate: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from itertools import accumulate

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UP,
    FadeIn,
    FadeOut,
    Indicate,
    MathTex,
    Rectangle,
    ReplacementTransform,
    Square,
    Text,
    VGroup,
)
from video_style import GHOST, INK, MINT, PEACH, PLATE, LessonScene

BUY_UP, BUY_DOWN = Fraction(6, 10), Fraction(4, 10)  # chance of a buy on an up day, on a down day
HALF, PEOPLE, SICK_RATE = Fraction(1, 2), 10_000, Fraction(1, 100)


def beliefs(tape: str) -> list[Fraction]:
    return list(accumulate(tape, posterior, initial=HALF))[1:]


def to_odds(p: Fraction) -> Fraction:
    return p / (1 - p)


def to_prob(odds: Fraction) -> Fraction:
    return odds / (1 + odds)


def posterior(prior: Fraction, trade: str) -> Fraction:
    """Belief in an up day after one more trade, "B" for a buy and "S" for a sell (the odds form)."""
    return to_prob(to_odds(prior) * ratio(trade))


def ratio(trade: str) -> Fraction:
    return BUY_UP / BUY_DOWN if trade == "B" else (1 - BUY_UP) / (1 - BUY_DOWN)


def counts(sens: Fraction, spec: Fraction) -> tuple[int, int, int, int]:
    """Out of 10,000 people: sick, healthy, sick who test positive, healthy who test positive."""
    sick = int(PEOPLE * SICK_RATE)
    return sick, PEOPLE - sick, int(sick * sens), int((PEOPLE - sick) * (1 - spec))


def rare_odds(sens: Fraction, spec: Fraction, positives: int = 1) -> Fraction:
    """Posterior odds of being sick after `positives` positive tests, independent given sick or not."""
    return to_odds(SICK_RATE) * (sens / (1 - spec)) ** positives


def m(tex: str, size: int = 40, colour: object = INK) -> MathTex:
    return MathTex(tex, color=colour, font_size=size)


def t(text: str, size: int = 30, colour: object = INK) -> Text:
    return Text(text, font_size=size, color=colour)


def frac(f: Fraction) -> str:
    return f"{f.numerator}/{f.denominator}"


def fr(f: Fraction) -> str:
    return rf"\tfrac{{{f.numerator}}}{{{f.denominator}}}"


RB, RS = fr(ratio("B")), fr(ratio("S"))  # the likelihood ratios of a buy and a sell, as TeX


def bar(p: Fraction, width: float = 9.0, y: float = 1.0) -> VGroup:
    shares = ((p, PEACH), (1 - p, MINT))
    rects = [
        Rectangle(width=width * float(s), height=0.9, stroke_color=c).set_fill(c, 0.35) for s, c in shares
    ]
    return VGroup(*rects).arrange(RIGHT, buff=0).move_to(UP * y)


def tag(b: VGroup, up: str, down: str) -> VGroup:
    return VGroup(t(up, 26, PEACH).next_to(b[0], DOWN, 0.2), t(down, 26, MINT).next_to(b[1], DOWN, 0.2))


def buy_parts(b: VGroup) -> VGroup:
    """The part of each bar that is a buy: 60% of the up part, 40% of the down part."""
    out = VGroup()
    for rect, rate, colour in ((b[0], BUY_UP, PEACH), (b[1], BUY_DOWN, MINT)):
        part = Rectangle(width=rect.width * float(rate), height=0.9, stroke_color=colour)
        out.add(part.set_fill(colour, 0.9).align_to(rect, LEFT).align_to(rect, UP))
    return out


def tape(trades: str) -> VGroup:
    cells = VGroup(*(VGroup(Square(0.7, stroke_color=PLATE), t(c, 30)) for c in trades))
    return cells.arrange(RIGHT, buff=0.15).move_to(UP * 2.8)


def pos_view(sick: int, healthy: int, scale: float) -> VGroup:
    """Positive tests: one bar of sick people (peach) and one of healthy people (mint), each counted."""
    rows = VGroup()
    for n, name, c in ((sick, "sick", PEACH), (healthy, "healthy", MINT)):
        rect = Rectangle(width=max(n * scale, 0.05), height=0.6, stroke_color=c).set_fill(c, 0.6)
        rows.add(VGroup(rect, t(f"{n} {name} positive", 26, c).next_to(rect, RIGHT, 0.3)))
    return rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(DOWN * 2.2).to_edge(LEFT, buff=0.6)


def odds_tex(sens: Fraction, spec: Fraction) -> str:
    prior, out = to_odds(SICK_RATE), rare_odds(sens, spec)
    lhs = rf"{prior.numerator} : {prior.denominator} \times {sens / (1 - spec)}"
    return rf"{lhs} = {out.numerator} : {out.denominator} \Rightarrow {fr(to_prob(out))}"


def ratio_tex(p: Fraction, n: int) -> str:
    odds = to_odds(p) * ratio("B") ** n
    return rf"{to_odds(p).numerator} \times \left({RB}\right)^{n} = {odds.numerator} : {odds.denominator}"


class Bayes(LessonScene):
    def construct(self) -> None:
        self.add(t("Bayes' rule, odds and the base rate", 30, GHOST).to_corner(UL))
        self.work, self.bar, self.tags, self.tape, self.extra = VGroup(), VGroup(), VGroup(), VGroup(), []
        parts = (self.question, self.intuition, self.formula, self.odds_form)
        for part in (*parts, self.rare_counts, self.rare_odds, self.answer, self.recap):
            part()

    def swap(self, *new: object, at: object = DOWN * 2.0) -> list:
        old, self.work = (self.work, *self.extra), VGroup(*new).arrange(DOWN, buff=0.3).move_to(at)
        self.extra = []
        return [FadeOut(*old), FadeIn(self.work)]

    def renew(self, name: str, new: VGroup) -> list:
        old = getattr(self, name)
        setattr(self, name, new)
        return [FadeOut(old), FadeIn(new)]

    def retag(self, up: str, down: str) -> list:
        return self.renew("tags", tag(self.bar, up, down))

    def belief(self, p: Fraction, width: float = 6.0, y: float = 2.3) -> list:
        old, self.bar = self.bar, bar(p, width, y)
        return [ReplacementTransform(old, self.bar), *self.retag(f"{frac(p)} up", f"{frac(1 - p)} down")]

    def question(self) -> None:
        self.bar, self.tape = bar(HALF), tape("BBB")
        self.tags = tag(self.bar, "up day 1/2", "down day 1/2")
        self.say(FadeIn(self.bar, self.tags))
        self.ask = t("up day?", 34, PEACH).next_to(self.tape, RIGHT, 0.6)
        self.say(FadeIn(self.tape, self.ask))
        up, down = t("up day: a trade is a buy 60%", 32, PEACH), t("down day: a trade is a buy 40%", 32, MINT)
        self.say(*self.swap(up, down))
        indep = t("given the day, each trade is a fresh 60/40 draw: chances multiply", 28, GHOST)
        self.work.add(indep.next_to(self.work, DOWN, 0.3))
        self.say(FadeIn(indep))
        known = m(r"\text{known: } P(\text{buy} \mid \text{up}) = 0.6", 36, MINT)
        wanted = m(r"\text{wanted: } P(\text{up} \mid \text{BBB}) = \;?", 36, PEACH)
        self.say(*self.swap(known, wanted), Indicate(self.tape, color=INK))
        self.say(*self.swap(t("Bayes' rule", 44, PEACH), t("odds: the fast way to say it", 36, MINT)))

    def intuition(self) -> None:
        shown = (*self.renew("tape", tape("B")), *self.retag("500 up", "500 down"))
        self.say(*shown, *self.swap(t("1,000 days", 32, GHOST)), hold=0.4)
        buys = buy_parts(self.bar)
        up_row, down_row = (
            t("up days: 0.6 × 500 = 300 buys", 30, PEACH),
            t("down days: 0.4 × 500 = 200 buys", 30, MINT),
        )
        self.say(FadeIn(buys), *self.swap(up_row, down_row), hold=0.4)
        after = beliefs("B")[0]
        old, old_tags, self.bar, self.tags = self.bar, self.tags, bar(after), VGroup()
        keep = t("keep only the days with a buy: 500 days", 30, GHOST)
        move, fade = ReplacementTransform(buys, self.bar), FadeOut(old, old_tags)
        self.say(move, fade, *self.retag("300 up", "200 down"), *self.swap(keep))
        three_fifths = t("300 of the 500 buy days are up days: 3/5", 30)
        even = t("= 60% only because the prior is even", 28, GHOST)
        self.say(Indicate(self.bar[0], color=INK), *self.swap(three_fifths, even), hold=0.9)
        prior = m(rf"\text{{prior }} {fr(HALF)} \;\to\; \text{{posterior }} {fr(after)}", 40, PEACH)
        self.say(*self.swap(prior))
        up, down = after * BUY_UP, (1 - after) * BUY_DOWN
        row_up = m(rf"{fr(after)} \times 0.6 = {up:g}", 38, PEACH)
        row_down = m(rf"{fr(1 - after)} \times 0.4 = {down:g}", 38, MINT)
        shown = (*self.renew("tape", tape("BB")), *self.retag(f"{frac(after)} up", f"{frac(1 - after)} down"))
        self.say(*shown, *self.swap(row_up, row_down), hold=0.4)
        second = beliefs("BB")[1]
        keep = m(rf"\frac{{{up:g}}}{{{up:g} + {down:g}}} = {fr(second)}", 40, PEACH)
        again = t("each trade: the old posterior is the new prior", 28, GHOST)
        self.say(*self.belief(second, 9.0, 1.0), *self.swap(keep, again), hold=0.4)

    def formula(self) -> None:
        low, gone, self.work = DOWN * 1.1, FadeOut(self.work, self.ask), VGroup()
        bayes = m(r"P(\text{up}\mid\text{B}) = \frac{P(\text{B}\mid\text{up})P(\text{up})}{P(\text{B})}", 46)
        shown = (*self.belief(HALF), *self.renew("tape", VGroup()), gone)
        self.say(*shown, FadeIn(bayes.move_to(UP * 0.6)), hold=0.4)
        known = m(r"\text{known: } P(\text{B}\mid\text{up}) = 0.6", 34, MINT)
        wanted = m(r"\text{wanted: } P(\text{up}\mid\text{B})", 34, PEACH)
        self.say(*self.swap(known, wanted, at=low), Indicate(bayes, color=PEACH), hold=0.4)
        total = t("total probability: add the ways a buy can happen", 30, MINT)
        general = m(r"P(B) = P(B\mid\text{up})P(\text{up}) + P(B\mid\text{down})P(\text{down})", 36)
        self.say(*self.swap(total, general, at=low), hold=0.4)
        buy, first = BUY_UP * HALF + BUY_DOWN * (1 - HALF), posterior(HALF, "B")
        numbers = m(rf"P(\text{{B}}) = 0.6 \cdot 0.5 + 0.4 \cdot 0.5 = {fr(buy)}", 40, PEACH)
        self.say(*self.swap(numbers, at=low))
        result = rf"P(\text{{up}}\mid\text{{B}}) = \frac{{{BUY_UP * HALF:g}}}{{{buy:g}}} = {fr(first)}"
        self.say(*self.belief(first), *self.swap(m(result, 40, PEACH), at=low))
        self.extra = [bayes]

    def odds_form(self) -> None:
        mid, after, trio = DOWN * 0.3, posterior(HALF, "B"), beliefs("BBB")[2]
        odds0 = m(r"\text{odds, up : down} \quad 1 : 1", 44)
        self.say(*self.belief(HALF), *self.swap(odds0, at=mid), hold=0.4)
        count = m(r"1 : 1 \;\to\; 300 : 200 = 3 : 2", 40)
        times = m(rf"1 \times \frac{{0.6}}{{0.4}} = {fr(to_odds(after))}", 40, PEACH)
        self.say(*self.belief(after), *self.swap(count, times, at=mid), hold=0.4)
        rule = t("posterior odds = prior odds × likelihood ratio", 38, PEACH)
        ratio_line = m(rf"\text{{likelihood ratio}} = \frac{{0.6}}{{0.4}} = {RB}", 38)
        self.say(*self.swap(rule, ratio_line, at=mid), hold=0.4)
        buy_sell = m(rf"\text{{buy: }} \times {RB} \qquad \text{{sell: }} \times {RS}", 44, PEACH)
        self.say(*self.swap(buy_sell, at=mid))
        line = m(rf"{ratio_tex(HALF, 3)} \;\Rightarrow\; {fr(trio)}", 40, PEACH)
        fourth = m(rf"\text{{a fourth buy: }} {fr(beliefs('BBBB')[3])}", 36, GHOST)
        self.say(*self.belief(trio), *self.swap(line, fourth, at=mid), hold=0.9)
        up, down = BUY_UP**3, BUY_DOWN**3
        cubes = m(rf"0.6^3 = {up:g} \qquad 0.4^3 = {down:g}", 38)
        direct = m(rf"\frac{{{up:g}}}{{{up:g} + {down:g}}} \approx {float(trio):.4f}", 40, PEACH)
        self.say(*self.swap(cubes, direct, at=mid), hold=0.9)
        u = r"\text{up}"
        keep = m(rf"P({u} \mid B, E) = \frac{{P(B \mid {u}, E)\,P({u} \mid E)}}{{P(B \mid E)}}", 38)
        earlier = t("E = the earlier trades, kept right of every bar", 28, GHOST)
        self.say(*self.swap(keep, earlier, at=mid), hold=0.4)
        same = m(rf"\text{{BBS, BSB, SBB: }} {fr(beliefs('BBS')[-1])} \text{{ each}}", 42, PEACH)
        rule = m(rf"{RB} \cdot {RB} \cdot {RS} = {RB}", 40)
        self.say(*self.belief(beliefs("BBS")[-1]), *self.swap(same, rule, at=mid), hold=0.4)

    def rare_counts(self) -> None:
        one = Fraction(99, 100)
        sick, healthy, tp, fp = counts(one, one)
        title = t("a rare condition, a good test", 40, PEACH).move_to(UP * 2.5)
        self.say(FadeOut(self.bar, self.tags), FadeIn(title), *self.swap(), hold=0.4)
        facts = t("catches 99% of the sick\nclears 99% of the healthy\n1 person in 100 is sick", 34)
        self.say(*self.swap(facts, at=UP * 1.3), hold=0.4)
        pop = bar(SICK_RATE, 10.0, 1.2)
        names = t(f"{sick} sick · {healthy:,} healthy", 26, PEACH).next_to(pop, DOWN, 0.2)
        people = t(f"{PEOPLE:,} people", 30, GHOST).next_to(pop, UP, 0.2)
        self.say(*self.swap(pop, names, people, at=UP * 0.8), hold=0.4)
        self.pos = pos_view(tp, fp, 0.04)
        self.say(FadeIn(self.pos), hold=0.4)
        half = t(f"{tp} / ({tp} + {fp}) = {Fraction(tp, tp + fp)}", 34, PEACH)
        self.say(FadeIn(half.move_to(RIGHT * 4 + DOWN * 2.2)), Indicate(self.pos, color=INK), hold=0.4)
        self.title, self.half = title, half

    def rare_odds(self) -> None:
        one, nine, top = Fraction(99, 100), Fraction(9, 10), UP * 1.2
        self.say(*self.swap(m(odds_tex(one, one), 40, MINT), at=top))
        _, _, tp, fp = counts(nine, nine)
        result = t(f"{tp} / ({tp} + {fp}) = {Fraction(tp, tp + fp)}", 34, PEACH)
        result.move_to(RIGHT * 4 + DOWN * 3.4)
        view = pos_view(tp, fp, 0.006)
        self.say(ReplacementTransform(self.pos, view), FadeOut(self.half), FadeIn(result), hold=0.9)
        self.say(*self.swap(m(odds_tex(nine, nine), 38, MINT), at=top), hold=0.4)
        two = rare_odds(one, one, 2)
        second = m(rf"1 : 1 \times 99 = {two} : 1 \Rightarrow {fr(to_prob(two))}", 40, PEACH)
        end = bar(to_prob(two), 8.0, -1.0)
        names = tag(end, f"{frac(to_prob(two))} sick", f"{frac(1 - to_prob(two))} healthy")
        self.say(FadeOut(view, result), FadeIn(end, names), *self.swap(second, at=UP * 0.5), hold=0.9)
        demo = t("page demo: sliders. rarer condition, more false positives", 30, GHOST)
        self.say(FadeIn(demo.move_to(DOWN * 2.8)))
        self.extra = [end, names, demo]

    def answer(self) -> None:
        final = beliefs("BBB")[2]
        n, d = to_odds(final).numerator, to_odds(final).denominator
        tex = rf"{ratio_tex(HALF, 3)} \Rightarrow \tfrac{{{n}}}{{{n} + {d}}} = {fr(final)}"
        line = m(rf"{tex} \approx {final * 100:.0f}\%", 40, PEACH)
        self.say(FadeOut(self.title), *self.swap(line, at=UP * 1.5), hold=0.4)
        wrong = m(r"P(\text{buy}\mid\text{up}) = 0.6 \;\neq\; P(\text{up}\mid\text{BBB})", 38, GHOST)
        self.say(FadeIn(wrong.move_to(DOWN * 0.8)))
        self.extra = [wrong]

    def recap(self) -> None:
        notes = (
            "Bayes' rule reverses a conditional; total probability is the denominator",
            "Odds: posterior = prior × likelihood ratio; 27 : 8 gives 27/35",
            "Rare condition, good test: 99 against 99, a coin flip",
            "Count the people out of 10,000",
            "Page: next trade, marbles in a bag, a coin from a bag",
            "Chapter drill: this lesson in code, then timed problems",
        )
        rows = VGroup(*(t(n, 28, c) for n, c in zip(notes, (INK, INK, INK, INK, GHOST, GHOST), strict=True)))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(UP * 0.4)
        self.say(*self.swap(), FadeIn(rows[0]))
        self.say(FadeIn(rows[1]), hold=0.4)
        self.say(FadeIn(rows[2]))
        for row in rows[3:]:
            self.say(FadeIn(row))
