"""Step 12, Hypergeometric: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from math import comb

from manim import DOWN, LEFT, RIGHT, UL, FadeIn, FadeOut, MathTex, Square, Text, VGroup
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PINK, LessonScene

HEARTS, OTHERS, HAND, ROWS, COLS = 13, 39, 5, 4, 13
CELL, PITCH, DECK_AT, PANEL_AT = 0.34, 0.42, (-4.0, 1.4), (3.6, 2.6)
HAND_CELLS = {2: PEACH, 7: PEACH, 14: MINT, 22: MINT, 40: MINT}  # a sample hand: 2 hearts, 3 others
ACES = [r * COLS for r in range(ROWS)]
TENTH_ACE, SECOND_ACE = Fraction(4, 52), Fraction(3, 51)


def hyper(white: int, black: int, draws: int, k: int) -> Fraction:
    return Fraction(comb(white, k) * comb(black, draws - k), comb(white + black, draws))


def binomial(n: int, p: Fraction, k: int) -> Fraction:
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def hand_counts() -> list[int]:
    return [comb(HEARTS, k) * comb(OTHERS, HAND - k) for k in range(HAND + 1)]


def desks_direct(p: Fraction) -> Fraction:
    """P(desk A has 5 of 8 hits), by conditioning two Bin(10, p) on the total 8."""
    both = binomial(10, p, 5) * binomial(10, p, 3)
    return both / binomial(20, p, 8)


def mx(tex: str, size: int = 34, colour: object = INK) -> MathTex:
    return MathTex(tex, color=colour, font_size=size)


def tx(text: str, size: int = 28, colour: object = INK) -> Text:
    return Text(text, font_size=size, color=colour)


def spot(i: int, per_row: int = COLS) -> list[float]:
    row, col = divmod(i, per_row)
    return [DECK_AT[0] + (col - (per_row - 1) / 2) * PITCH, DECK_AT[1] - (row - 1.5) * PITCH, 0]


def cells(count: int, per_row: int = COLS) -> list[Square]:
    return [Square(CELL, color=GHOST).move_to(spot(i, per_row)) for i in range(count)]


def big(n: int) -> str:
    return f"{n:,}".replace(",", "{,}")


def decimal(value: Fraction) -> str:
    return f"{float(value):.4f}"


class Hypergeometric(LessonScene):
    def construct(self) -> None:
        self.add(tx("Drawing without replacement", 28, GHOST).to_corner(UL))
        self.deck, self.panel, self.extra = cells(52), VGroup(), VGroup()
        for part in (self.question, self.intuition, self.derivation, self.compare):
            part()
        for part in (self.desks, self.tenth, self.red_black, self.bridge, self.answer, self.recap):
            part()

    def put(self, *items: object, keep: bool = False) -> list:
        new = VGroup(*items).arrange(DOWN, buff=0.3)
        if keep:
            new.next_to(self.panel, DOWN, buff=0.3).align_to(self.panel, LEFT)
            self.panel = VGroup(*self.panel, *new)
            return [FadeIn(new)]
        old, self.panel = self.panel, new.move_to([PANEL_AT[0], PANEL_AT[1] - new.height / 2, 0])
        return [FadeOut(old), FadeIn(self.panel)]

    def look(self, spec: dict[int, object], filled: bool = True) -> list:
        """Repaint the deck: cells in `spec` take their colour (filled), the rest go quiet."""
        paint = [(spec.get(i, GHOST), 0.9 if filled and i in spec else 0) for i in range(52)]
        return [c.animate.set_stroke(k).set_fill(k, o) for c, (k, o) in zip(self.deck, paint, strict=True)]

    def hearts_row(self) -> dict[int, object]:
        return dict.fromkeys(range(HEARTS), PEACH)

    def question(self) -> None:
        deck = VGroup(*self.deck)
        self.say(FadeIn(deck), *self.put(tx("exactly 2 hearts\nin 5 cards?", 38, PEACH)), run_time=1.5)
        self.say(*self.put(tx("each card put back,\ndeck reshuffled?", 34)))
        self.say(*self.put(tx("count the hands  →  hypergeometric", 30, PEACH)))

    def intuition(self) -> None:
        self.say(*self.look(HAND_CELLS), *self.put(tx("every 5-card hand\nis equally likely", 32)))
        total = comb(52, HAND)
        self.say(*self.put(mx(rf"\binom{{52}}{{5}} = {big(total)}", 40, PEACH)), hold=0.4)
        row = self.hearts_row()
        label = [tx("13 hearts", 28, PEACH), tx("39 others", 28, GHOST)]
        self.say(*self.look(row, False), *self.put(*label))
        pair = mx(rf"\binom{{{HEARTS}}}{{2}} = {comb(HEARTS, 2)}", 38, PEACH)
        self.say(*self.look({2: PEACH, 7: PEACH}), *self.put(tx("which 2 hearts?", 28), pair))
        triple = mx(rf"\binom{{{OTHERS}}}{{3}} = {big(comb(OTHERS, 3))}", 38, MINT)
        self.say(*self.look(HAND_CELLS), *self.put(tx("which 3 others?", 28), triple, keep=True), hold=0.4)
        both = comb(HEARTS, 2) * comb(OTHERS, 3)
        self.say(
            *self.put(mx(rf"{comb(HEARTS, 2)} \cdot {big(comb(OTHERS, 3))} = {big(both)}", 38)), hold=0.9
        )
        chance = hyper(HEARTS, OTHERS, HAND, 2)
        frac = mx(
            rf"\frac{{{big(both)}}}{{{big(total)}}} = \frac{{{chance.numerator}}}{{{chance.denominator}}}", 40
        )
        self.say(*self.put(frac), hold=0.9)
        self.say(*self.put(mx(rf"\approx {decimal(chance)}", 46, PEACH), tx("about 27 percent", 28, GHOST)))

    def derivation(self) -> None:
        urn = [mx(r"w \text{ white}, \ b \text{ black}, \ N = w + b", 32), tx("draw n, no putting back", 28)]
        self.say(*self.look(self.hearts_row(), False), *self.put(*urn), hold=0.4)
        known = [tx("k = number of white drawn", 28), mx(r"w = 13, \ b = 39, \ n = 5", 32, MINT)]
        self.say(*self.put(*known))
        self.say(
            *self.put(
                mx(r"k \text{ of } w \text{ white}", 32, PEACH),
                mx(r"n - k \text{ of } b \text{ black}", 32, MINT),
            )
        )
        pmf = mx(r"P(k \text{ white}) = \frac{\binom{w}{k}\binom{b}{n-k}}{\binom{N}{n}}", 38, PEACH)
        self.say(*self.put(pmf), hold=0.4)
        self.say(*self.put(pmf.copy(), tx("hypergeometric PMF:\nthe chance of each count k", 26, GHOST)))
        self.say(*self.put(mx(r"\sum_k P(k \text{ white}) = \;?", 40)), hold=0.4)
        self.say(
            *self.put(
                mx(r"\sum_k \binom{w}{k}\binom{b}{n-k} = \binom{w+b}{n}", 34, PEACH),
                tx("Vandermonde, step 4", 26, GHOST),
            ),
            hold=0.4,
        )
        counts = hand_counts()
        rows = [mx(" + ".join(big(c) for c in counts[i : i + 3]) + p, 30) for i, p in ((0, " +"), (3, ""))]
        self.say(*self.put(*rows, mx(rf"= {big(sum(counts))}", 38, PEACH)), hold=0.9)
        self.swap_roles()
        self.catch()

    def swap_roles(self) -> None:
        self.say(*self.put(tx("choose the white ones\namong all N", 30)), hold=0.4)
        swapped = mx(r"\frac{\binom{n}{k}\binom{N-n}{w-k}}{\binom{N}{w}}", 40, PEACH)
        self.say(*self.put(tx("k among the n drawn,\nw - k among the rest", 28), swapped), hold=0.4)
        self.say(*self.put(swapped.copy(), tx("same distribution", 28, MINT)))

    def catch(self) -> None:
        first = tx("2nd card looks like the 1st:\nany card, equally likely", 28)
        self.say(*self.look({0: MINT}), *self.put(first))
        self.say(
            *self.put(
                tx("independent: knowing one\ntells nothing about the next", 28),
                tx("here it does", 30, PEACH),
            )
        )
        aces = dict.fromkeys(ACES, PEACH) | {0: MINT}
        ratio = [mx(r"\frac{3}{51} \ \text{not} \ \frac{4}{52}", 44, PEACH), tx("after an ace", 26, GHOST)]
        self.say(*self.look(aces), *self.put(*ratio), hold=0.4)
        self.say(*self.look(HAND_CELLS), *self.put(tx("hypergeometric, not binomial", 32, PEACH)))

    def compare(self) -> None:
        chance = hyper(HEARTS, OTHERS, HAND, 2)
        without = mx(
            rf"\frac{{{chance.numerator}}}{{{chance.denominator}}} \approx {decimal(chance)}", 36, PEACH
        )
        top = [tx("without putting back", 28, GHOST), without]
        back = tx("put back: heart chance 1/4, independent", 26)
        self.say(*self.look({}), *self.put(*top, back), hold=0.4)
        slots = VGroup(*(Square(0.5, color=PEACH if i < 2 else GHOST) for i in range(HAND)))
        self.extra = slots.arrange(RIGHT, buff=0.15).move_to([DECK_AT[0], -0.4, 0])
        pattern = mx(r"\binom{5}{2} \ \left(\tfrac14\right)^2 \left(\tfrac34\right)^3", 36)
        self.say(FadeIn(self.extra), *self.put(pattern, keep=True), hold=0.4)
        value = binomial(HAND, Fraction(1, 4), 2)
        done = mx(rf"= \frac{{{value.numerator}}}{{{value.denominator}}} \approx {decimal(value)}", 36, PEACH)
        self.say(*self.put(done, tx("close, but not equal", 28, MINT), keep=True))

    def desks(self) -> None:
        hits = {0, 2, 3, 6, 8, 11, 14, 19}  # 5 on desk A, 3 on desk B
        squares = [Square(CELL, color=PEACH if i < 10 else MINT) for i in range(20)]
        for i, c in enumerate(squares):
            c.move_to(spot(i, 10)).set_fill(c.get_color(), 0.9 if i in hits else 0)
        tags = [
            tx(t, 24, k).next_to(squares[j], LEFT, buff=0.2) for t, k, j in (("A", PEACH, 0), ("B", MINT, 10))
        ]
        grid = VGroup(*squares, *tags)
        about = [tx("desk A: 10 trades, desk B: 10", 28), tx("each hits with chance 1/2", 28, GHOST)]
        ask = tx("8 hits in all: P(A has 5)?", 32, PEACH)
        gone = FadeOut(VGroup(*self.deck), self.panel, self.extra)
        self.extra = grid
        self.say(gone, FadeIn(grid), *self.put(*about, ask)[1:], run_time=0.4)
        self.say(
            *self.put(tx("hit chance p: each set of\n8 hits has chance", 28), mx(r"p^8 (1 - p)^{12}", 40))
        )
        self.say(*self.put(tx("draw 8 of 20:\nA white (10), B black (10)", 30)), hold=0.4)
        chance = hyper(10, 10, 8, 5)
        top = r"\frac{\binom{10}{5}\binom{10}{3}}{\binom{20}{8}}"
        out = mx(
            top + rf"= \frac{{{chance.numerator}}}{{{chance.denominator}}} \approx {decimal(chance)}",
            34,
            PEACH,
        )
        self.say(*self.put(out), hold=0.4)
        cancel = mx(r"p^8 (1 - p)^{12} \text{ in every set}", 34)
        self.say(*self.put(cancel, tx("p cancels: any hit chance", 28, MINT)))
        link = [
            tx("2 independent binomials,\nsame p, given their sum", 28),
            tx("= hypergeometric", 32, PEACH),
        ]
        self.say(*self.put(*link))
        large = mx(r"N \text{ large:} \ \text{hypergeometric} \to \text{Bin}(n, w/N)", 32, PEACH)
        self.say(*self.put(large, tx("the drill checks it", 26, GHOST)), hold=0.4)

    def back_to_deck(self, spec: dict[int, object]) -> list:
        """Bring the deck back (after the desks), painted as `spec`, clearing the panel."""
        for c in self.deck:
            c.set_stroke(GHOST).set_fill(GHOST, 0)
        for i, colour in spec.items():
            self.deck[i].set_stroke(colour).set_fill(colour, 0.9)
        gone = FadeOut(self.extra, self.panel)
        self.panel, self.extra = VGroup(), VGroup()
        return [gone, FadeIn(VGroup(*self.deck))]

    def tenth(self) -> None:
        self.say(
            *self.back_to_deck({}), *self.put(tx("10th card of a shuffled deck:\nan ace?", 32, PEACH))[1:]
        )
        self.say(
            *self.look({0: MINT, 9: PEACH}),
            *self.put(tx("each position is equally likely\nto hold any card", 28)),
        )
        line = mx(rf"\frac{{4}}{{52}} = \frac{{{TENTH_ACE.numerator}}}{{{TENTH_ACE.denominator}}}", 44, PEACH)
        self.say(*self.put(line, tx("same as the top card", 28, GHOST)))

    def red_black(self) -> None:
        colours = {i: PINK if i < 2 * COLS else MINT for i in range(52)}
        ask = [tx("26 red", 30, PINK), tx("26 black", 30, MINT), tx("draw 10: exactly 5 red?", 32)]
        self.say(*self.look(colours, False), *self.put(*ask), hold=0.4)
        chance = hyper(26, 26, 10, 5)
        top = r"\frac{\binom{26}{5}^2}{\binom{52}{10}}"
        picked = {i: colours[i] for i in (0, 3, 5, 8, 11, 26, 30, 33, 40, 49)}
        frac = mx(top + rf"= \frac{{{chance.numerator}}}{{{chance.denominator}}}", 34, PEACH)
        self.say(*self.look(picked), *self.put(frac), hold=0.9)
        replaced = Fraction(comb(10, 5), 2**10)
        both = [
            mx(rf"\approx {decimal(chance)}", 40, PEACH),
            mx(rf"\text{{put back: }} \frac{{{replaced.numerator}}}{{{replaced.denominator}}}", 34),
            mx(rf"\approx {decimal(replaced)}", 34),
        ]
        self.say(*self.put(*both), hold=0.9)
        self.say(
            *self.put(
                tx("without putting back is higher:\nafter a red, a black is more likely", 28, PINK),
                tx("pulls the count to the middle", 26, GHOST),
            )
        )

    def bridge(self) -> None:
        aces = dict.fromkeys(ACES, PEACH)
        ask = [tx("13-card hand, no ace", 32), tx("all 13 from the 48 non-aces", 28, GHOST)]
        self.say(*self.look(aces), *self.put(*ask), hold=0.8)
        chance = hyper(4, 48, 13, 0)
        top = r"\frac{\binom{48}{13}}{\binom{52}{13}}"
        frac = mx(
            top + rf"= \frac{{{chance.numerator}}}{{{chance.denominator}}} \approx {decimal(chance)}",
            34,
            PEACH,
        )
        self.say(*self.put(frac, tx("about 30 percent", 28, GHOST)), hold=1.7)

    def answer(self) -> None:
        self.say(
            *self.look(HAND_CELLS),
            *self.put(
                tx("two of 13 hearts, three of 39 others,\nover 5 of 52", 28),
                tx("about 27 percent", 36, PEACH),
            ),
            hold=0.4,
        )
        binom = mx(r"\binom{5}{2}\left(\tfrac14\right)^2\left(\tfrac34\right)^3", 34)
        self.say(*self.put(binom, tx("about 26 percent", 36, PEACH)), hold=0.4)
        self.say(*self.put(tx("not independent draws:\neach card out changes the next", 30, MINT)))

    def recap(self) -> None:
        points = [
            (mx(r"\frac{\binom{w}{k}\binom{b}{n-k}}{\binom{N}{n}}", 34, PEACH), None),
            ("adds to 1 (Vandermonde); drawn and white swap", INK),
            ("draws not independent: not binomial", MINT),
            ("binomials given their sum; large urn ~ binomial", LAVENDER),
            ("a single position: ignore the order, 1/13", INK),
            ("page: variants, problems · drill: bigger decks", GHOST),
        ]
        cards = VGroup(*(t if c is None else tx(t, 26, c) for t, c in points)).arrange(DOWN, buff=0.3)
        cards.move_to([0, 0.2, 0])
        self.say(FadeOut(self.panel, VGroup(*self.deck)), FadeIn(cards[0]), hold=0.4)
        for card in cards[1:]:
            self.say(FadeIn(card), hold=0.4 if card is cards[-1] else 0)
        self.wait(1)
