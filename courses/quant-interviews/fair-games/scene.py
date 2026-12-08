"""Step 33, A fair game stays fair: the video for the page here (see `script.md`)."""

import random
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path

import manim as mn
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene
from voice_track import script_lines

type Pos = tuple[float, float]
TITLE = "A fair game stays fair"
NRED, NBLACK, FLIPS = 26, 26, 10
FIRST, PAIR = 12, (4, 9)


def fr(v: Fraction) -> str:
    return rf"\frac{{{v.numerator}}}{{{v.denominator}}}" if v.denominator > 1 else str(v.numerator)


def shuffled() -> list[int]:
    deck = [1] * NRED + [0] * NBLACK
    random.Random(7).shuffle(deck)  # noqa: S311 - a picture, not security
    return deck


def share(deck: list[int], turned: int) -> Fraction:
    return Fraction(NRED - sum(deck[:turned]), len(deck) - turned)


def next_share(red: int, cards: int, is_red: bool) -> Fraction:
    return Fraction(red - is_red, cards - 1)


def small_orders() -> list[str]:
    return sorted({"".join(p) for p in product("RB", repeat=4) if p.count("R") == 2})


def small_bet(order: str) -> int:
    return 1 if order[0] == "B" else 3


def small_wins() -> list[bool]:
    return [o[small_bet(o)] == "R" for o in small_orders()]


def ahead_game(flips: int = FLIPS) -> tuple[Fraction, Fraction, Fraction]:
    ends = []
    for path in product((1, -1), repeat=flips):
        walk = [sum(path[:k]) for k in range(1, flips + 1)]
        ends.append(1 if 1 in walk else walk[-1])
    behind = [e for e in ends if e != 1]
    n = len(ends)
    return Fraction(n - len(behind), n), Fraction(len(behind), n), Fraction(sum(behind), len(behind))


def doubling(bets: int = FLIPS) -> tuple[Fraction, int, Fraction]:
    wiped, loss = Fraction(1, 2**bets), 2**bets - 1
    return wiped, loss, (1 - wiped) - wiped * loss


def quote(seen: int, cards: int) -> Fraction:
    return seen + (4 - cards) * Fraction(91 - seen, 13 - cards)


def second_quotes() -> list[Fraction]:
    return [quote(FIRST + y, 2) for y in range(1, 14) if y != FIRST]


def third_quotes() -> list[tuple[int, Fraction]]:
    return [(y, quote(sum(PAIR) + y, 3)) for y in range(1, 14) if y not in PAIR]


def moves() -> tuple[int, Fraction, int, Fraction]:
    now = quote(sum(PAIR), 2)
    ups = [q - now for _, q in third_quotes() if q > now]
    downs = [now - q for _, q in third_quotes() if q < now]
    return len(ups), sum(ups) / len(ups), len(downs), sum(downs) / len(downs)


@cache
def value(r: int, b: int) -> Fraction:
    if r == 0 or b == 0:
        return Fraction(r)
    k = Fraction(r, r + b) * (1 + value(r - 1, b)) + Fraction(b, r + b) * (-1 + value(r, b - 1))
    return max(Fraction(0), k)


def rect(width: float, colour: mn.ManimColor) -> mn.Rectangle:
    return mn.Rectangle(width=width, height=0.6, stroke_width=0).set_fill(colour, 0.8)


def words(text: str, size: int = 30, colour: mn.ManimColor = INK, pos: Pos = (0, 0)) -> mn.Text:
    return mn.Text(text, font_size=size, color=colour).move_to([*pos, 0])


def maths(tex: str, size: int = 36, colour: mn.ManimColor = INK, pos: Pos = (0, 0)) -> mn.MathTex:
    return mn.MathTex(tex, color=colour, font_size=size).move_to([*pos, 0])


SECTIONS = "question intuition derivation small_deck ahead doubling quotes stopping_pays answer recap"


SLOW = {30: 0.89}  # extra seconds where the 4K voice ran past its slot


class FairGames(LessonScene):
    def construct(self) -> None:
        self.script, self.said = script_lines(Path(__file__).parent), 0
        self.add(words(TITLE, 30, GHOST).to_corner(mn.UL))
        self.deck_cards = shuffled()
        self.deck, self.stuff = self.row(0), mn.VGroup()
        for name in SECTIONS.split():
            getattr(self, name)()

    def say(self, *animations: mn.Animation, **kw: float) -> None:
        words = len(self.script[self.said].split())
        self.said += 1
        kw.setdefault("hold", 0.9 if words > 34 else 0.4 if words > 22 else 0.0)
        kw["hold"] += SLOW.get(self.said - 1, 0.0)
        super().say(*animations, **kw)

    def swap(self, *mobs: mn.Mobject, free: bool = False) -> list[mn.Animation]:
        """Replace the picture: stacked in the middle, or `free` where the mobjects already sit."""
        new = mn.VGroup(*mobs)
        old, self.stuff = self.stuff, new if free else new.arrange(mn.DOWN, buff=0.4)
        return [mn.Succession(mn.FadeOut(old, run_time=0.3), mn.FadeIn(new, run_time=0.7))]

    def more(self, *mobs: mn.Mobject, below: bool = False) -> mn.FadeIn:
        if below:
            mobs[0].next_to(self.stuff[-1], mn.DOWN, buff=0.35)
        self.stuff.add(*mobs)
        return mn.FadeIn(*mobs)

    def new(self, *mobs: mn.Mobject, free: bool = False) -> None:
        self.say(*self.swap(*mobs, free=free))

    def plus(self, *mobs: mn.Mobject, below: bool = False) -> None:
        self.say(self.more(*mobs, below=below))

    def row(self, turned: int) -> mn.VGroup:
        deck = mn.VGroup(*(mn.Square(0.2, stroke_width=1, color=INK) for _ in self.deck_cards))
        for i, (card, red) in enumerate(zip(deck.arrange(mn.RIGHT, buff=0.04), self.deck_cards, strict=True)):
            card.set_fill(PLATE if i >= turned else PEACH if red else GHOST, 1)
        return deck.move_to([0, 2.2, 0])

    def question(self) -> None:
        legend = mn.VGroup(words("26 red", 32, PEACH), words("26 black", 32, GHOST)).arrange(mn.RIGHT, buff=1)
        self.say(mn.FadeIn(self.deck), *self.swap(legend.move_to([0, 0.8, 0]), free=True))
        self.new(words("win if the next card is red", 38), words("better than a half?", 44, PEACH))
        src = "bets on a known deck: reported on prep sites (IMC)\nthe rules are the course's own"
        self.new(words(src, 28, GHOST))
        self.new(words("fair game  ·  stopping  ·  where it breaks", 36, PEACH))

    def intuition(self) -> None:
        half = Fraction(1, 2)
        self.new(maths(rf"\text{{red share}} = \frac{{26}}{{52}} = {fr(share(self.deck_cards, 0))}", 44))
        red, black = next_share(26, 52, True), next_share(26, 52, False)
        both = [
            maths(rf"\text{{red: }} {fr(red)}", 44, PEACH),
            maths(rf"\text{{black: }} {fr(black)}", 44, GHOST),
        ]
        self.new(mn.VGroup(*both).arrange(mn.RIGHT, buff=1.5))
        self.new(maths(rf"{fr(half)} \cdot {fr(red)} + {fr(half)} \cdot {fr(black)} = {fr(half)}", 40))
        self.new(words("fair game:\nthe next value averages\nto the value now", 38, PEACH))
        stop = 20
        pts = [[-5.5 + 0.13 * n, -1.2 + float(share(self.deck_cards, n)) * 2.4, 0] for n in range(52)]
        path = mn.VMobject(color=MINT).set_points_as_corners(pts)
        mid = mn.DashedLine([-5.5, 0, 0], [1.3, 0, 0], color=GHOST)
        label = words("stop here:\nchance of red\n= the share", 26, PEACH, (4.2, 1.0))
        self.say(
            *self.swap(path, mid, mn.Dot(pts[stop], color=PEACH), label, free=True),
            mn.Transform(self.deck, self.row(stop)),
        )
        self.plus(words("win chance =\nshare at the stop\n\nshare = a fair game", 28, INK, (4.2, -1.1)))

    def derivation(self) -> None:
        head = maths(r"M_n = \text{red share after } n \text{ cards} = \frac{r}{N}", 34, INK, (0, 2.5))
        red = maths(r"\text{red comes off: chance } \frac{r}{N}", 30, PEACH, (-3.3, 1.3))
        self.say(*self.swap(head, red, free=True), mn.FadeOut(self.deck))
        self.plus(maths(r"\text{share left: } \frac{r-1}{N-1}", 30, PEACH, (-3.3, 0.2)))
        black = r"\text{black: chance } \frac{N-r}{N}, \text{ share } \frac{r}{N-1}"
        self.plus(maths(black, 30, LAVENDER, (3.0, 1.3)))
        top = maths(
            r"\frac{r}{N} \cdot \frac{r-1}{N-1} + \frac{N-r}{N} \cdot \frac{r}{N-1}", 34, INK, (0, -0.9)
        )
        low = maths(
            r"= \frac{r(r-1) + (N-r)\,r}{N(N-1)} = \frac{r(N-1)}{N(N-1)} = \frac{r}{N}", 34, INK, (0, -2.1)
        )
        self.plus(top, low)
        self.new(
            maths(r"E[M_{n+1} \mid \text{past}] = M_n", 40, PEACH), maths(r"E[M_n] = M_0 = \frac{1}{2}", 40)
        )
        self.new(
            maths(r"T = \text{the card where you stop}", 36), maths(r"\text{win chance} = M_T", 40, PEACH)
        )
        self.new(
            words("stopping time:\nstop from the cards seen so far", 34),
            words("step 32: Wald's identity", 28, GHOST),
        )
        formula = maths(r"M_T = M_0 + \sum_{k \ge 1} I(T \ge k)\,(M_k - M_{k-1})", 36)
        rule = maths(r"I(T \ge k) = 1 \text{ if you have not stopped before card } k", 28, GHOST)
        self.new(formula, rule)
        known = words("T at least k is known before card k:\nit comes out of the average", 28)
        flash = mn.ShowPassingFlash(mn.SurroundingRectangle(formula, color=PEACH), run_time=1.5)
        self.say(self.more(known, below=True), flash)
        self.plus(maths(r"E[M_T] = M_0 = \frac{1}{2}", 44, PEACH), below=True)

    def small_deck(self) -> None:
        orders, wins = small_orders(), small_wins()
        cells, rings, tags = mn.VGroup(), mn.VGroup(), mn.VGroup()
        for i, o in enumerate(orders):  # sorted: the three black-first orders come first
            x, y = (-3.4 if o[0] == "B" else 3.4), 1.1 - i % 3
            squares = mn.VGroup(*(mn.Square(0.5, color=INK) for _ in o)).arrange(mn.RIGHT, buff=0.1)
            for sq, c in zip(squares, o, strict=True):
                sq.set_fill(PEACH if c == "R" else GHOST, 1)
            cells.add(squares.move_to([x, y, 0]))
            rings.add(mn.SurroundingRectangle(squares[small_bet(o)], color=INK, buff=0.06))
            tags.add(words("win" if wins[i] else "lose", 26, MINT if wins[i] else GHOST, (x + 2.2, y)))
        heads = mn.VGroup(
            words("first card black:\nstop, bet on card 2", 26, PEACH, (-3.4, 2.3)),
            words("first card red:\nnever stop, bet on the last", 26, PEACH, (3.4, 2.3)),
        )
        self.new(cells, heads, free=True)
        self.plus(rings, tags)
        tally = rf"{sum(wins)}\text{{ wins in }}6\text{{ orders}} = \frac{{1}}{{2}}"
        self.plus(maths(tally, 38, PEACH, (0, -2.2)))

    def ahead(self) -> None:
        pts = [[-5.4 + 0.9 * i, -0.4 + 0.8 * lv, 0] for i, lv in enumerate((0, -1, 0, 1))]
        walk = mn.VMobject(color=MINT).set_points_as_corners(pts)
        goal = mn.DashedLine([-5.6, 0.4, 0], [-2.2, 0.4, 0], color=PEACH)
        rule = words(
            "fair coin: heads +1, tails -1\nstop the first time\nyou are ahead by 1", 28, INK, (3.3, 1.4)
        )
        self.new(walk, goal, words("+1: stop", 24, PEACH).next_to(goal, mn.UP, buff=0.1), rule, free=True)
        sure = "ahead eventually: probability 1\n(chapter 11 proves it)\nso you win 1 for sure"
        self.plus(words(sure, 28, PEACH, (3.3, -0.6)))
        lines = (
            maths(r"\text{stopped game always ends at } +1", 34),
            maths(r"\text{finite expected time} \Rightarrow \text{mean } 0", 34),
            maths(r"\text{so the expected time is infinite}", 34, PEACH),
        )
        self.new(*lines)
        win, behind, avg = ahead_game()
        good, bad = (rect(10 * float(p), c) for p, c in ((win, MINT), (behind, GHOST)))
        good.move_to([-5 + good.width / 2, 0.6, 0])
        bad.next_to(good, mn.RIGHT, buff=0)
        cut = rf"\text{{cut at 10 flips: end at }} +1 \text{{ with chance }} {fr(win)}"
        stated = "deck: at most 52 changes\nno last card: needs finite expected time\n(stated, not proved)"
        self.new(words(stated, 32, PEACH))
        self.new(good, maths(cut, 32, MINT, (-0.4, 1.5)), free=True)
        never = maths(rf"\text{{never ahead (252 of 1024 paths): }} {fr(behind)}", 28, INK, (0, -0.3))
        self.plus(bad, never)
        self.plus(maths(rf"\text{{average finish }} {fr(avg)}", 30, GHOST, (0, -1.25)))
        self.plus(maths(rf"{fr(win)} - {fr(behind)} \cdot {fr(-avg)} = 0", 40, PEACH, (0, -2.3)))
        self.plus(words("the rare deep losses pay for the many small wins", 28, PEACH, (0, -3.1)))

    def doubling(self) -> None:
        wiped, loss, profit = doubling()
        boxes = mn.VGroup(*(mn.Rectangle(width=0.95, height=0.8, color=INK) for _ in range(FLIPS)))
        boxes.arrange(mn.RIGHT, buff=0.22).move_to([0, 1.0, 0])
        stakes = mn.VGroup(*(words(str(2**i), 24, PEACH).move_to(b) for i, b in enumerate(boxes)))
        head = words(
            "bet 1, double after each loss, stop at the first win:\neach win nets 1", 28, INK, (0, 2.4)
        )
        self.new(boxes, stakes, head, free=True)
        wipe = rf"{FLIPS}\text{{ losses: chance }} {fr(wiped)}\text{{, lose }} 1{{,}}023"
        self.plus(
            maths(wipe, 34, PEACH, (0, -0.5)), maths(r"1 + 2 + 4 + \dots + 512 = 1023", 32, INK, (0, -1.3))
        )
        self.plus(maths(rf"{fr(1 - wiped)} - {fr(wiped)} \cdot {loss} = {profit}", 38, INK, (0, -2.2)))
        self.plus(words("a fair bet stays fair however you size it", 28, PEACH, (0, -2.9)))
        self.new(maths(r"\text{no limit: win 1 for sure, after } \frac{1}{1/2} = 2 \text{ bets}", 34))
        why = "each extra bet: loss doubles, chance halves\n"
        why += "so about +1/2 dollar of average loss per level: infinite"
        self.plus(words(why, 28, PEACH), below=True)

    def bars(
        self, labels: list[int], values: list[Fraction], base: int, up: Fraction | None = None
    ) -> mn.VGroup:
        out = mn.VGroup()
        for i, (c, v) in enumerate(zip(labels, values, strict=True)):
            h, x = float(v - base) * 0.2, -5.4 + 0.9 * i
            colour = INK if up is None else MINT if v > up else GHOST
            bar = mn.Rectangle(width=0.6, height=h, stroke_width=2, color=colour).set_fill(colour, 0.35)
            out.add(bar.move_to([x, -2.0 + h / 2, 0]), words(str(c), 22, GHOST, (x, -2.3)))
        return out

    def level(self, mean: Fraction, base: int) -> mn.VGroup:
        y = -2.0 + float(mean - base) * 0.2
        line = mn.DashedLine([-5.8, y, 0], [5.0, y, 0], color=PEACH)
        return mn.VGroup(line, maths(fr(mean), 30, PEACH).next_to(line, mn.RIGHT, buff=0.15))

    def quotes(self) -> None:
        q1 = quote(FIRST, 1)
        self.new(
            maths(
                rf"\text{{first card }} {FIRST}: \quad q_1 = \frac{{3 \cdot {FIRST} + 91}}{{4}} = {fr(q1)}",
                38,
            )
        )
        unknown = "s = the two-card sum\n11 cards left, adding to 91 - s\neach unknown card: (91 - s)/11"
        self.new(words(unknown, 30))
        self.new(
            maths(
                r"q_2 = s + 2 \cdot \frac{91 - s}{11} = \frac{11s + 2(91 - s)}{11} = \frac{9s + 182}{11}", 34
            )
        )
        seconds = second_quotes()
        cards = [y for y in range(1, 14) if y != FIRST]
        self.new(self.bars(cards, seconds, 25), self.level(sum(seconds) / 12, 25), free=True)
        self.plus(words("the same place, on average", 36, PEACH, (0, 1.8)))
        now, labels, qs = quote(sum(PAIR), 2), [y for y, _ in third_quotes()], [q for _, q in third_quotes()]
        thirds = self.bars(labels, qs, 20)
        top = maths(rf"\text{{first two cards }} 4, 9: \quad q = {fr(now)}", 36, INK, (0, 1.8))
        self.new(thirds, self.level(now, 20), top, free=True)
        ups, rise, downs, fall = moves()
        up = maths(rf"{ups} \text{{ up: }} +{fr(rise)}", 32, MINT, (-3.2, 1.0))
        self.say(self.more(up), mn.Transform(thirds, self.bars(labels, qs, 20, up=now)))
        self.plus(maths(rf"{downs} \text{{ down: }} -{fr(fall)}", 32, GHOST, (3.2, 1.0)))

    def stopping_pays(self) -> None:
        self.new(words("red pays +1, black pays -1,\nstop whenever you like", 38))
        drift = r"\text{next card pays } \frac{r-b}{r+b}: \text{ it drifts with the deck}"
        self.new(maths(drift, 34))
        self.plus(maths(r"\text{not a fair game, so stopping pays}", 34, PEACH), below=True)
        self.new(
            maths(r"V(r, b) = \max(0,\, K)", 40, PEACH),
            words("K = the value of turning one more card", 28, GHOST),
        )
        self.plus(maths(r"V(0, b) = 0, \quad V(r, 0) = r", 30, GHOST), below=True)
        k = r"K = \frac{r}{r+b}\big(1 + V(r-1, b)\big) + \frac{b}{r+b}\big(-1 + V(r, b-1)\big)"
        self.plus(maths(k, 30), below=True)
        v = [fr(value(1, 1)), fr(value(2, 2)), f"{float(value(26, 26)):.4f}"]
        self.plus(
            maths(rf"V(1,1) = {v[0]},\ V(2,2) = {v[1]},\ V(26,26) \approx {v[2]}", 34, PEACH), below=True
        )

    def answer(self) -> None:
        self.new(maths(r"\text{red share} = \text{a fair game}", 42))
        self.plus(maths(r"\text{win chance} = M_T, \quad E[M_T] = \frac{1}{2}", 42, PEACH), below=True)
        fine = "a fair game  ·  stopping keeps the mean  ·  one half\nfine print: only the past,"
        self.plus(words(fine + " finite expected time, bounded steps", 28, GHOST), below=True)

    def recap(self) -> None:
        points = (
            ("a fair game keeps its mean;\nno stopping rule beats a half", INK),
            ("fine print: only the past,\nfinite expected time, bounded steps", MINT),
            ("it breaks: wait to be ahead,\ndoubling with no limit", LAVENDER),
            ("a quote is a fair game;\nnot fair, stopping pays", PEACH),
        )
        for i, (text, colour) in enumerate(points):
            card = words(text, 28, colour, (0, 1.8 - 1.2 * i))
            self.new(card, free=True) if i == 0 else self.plus(card)
        self.plus(words("Page: the stopped coin, the edge game · Drill: every number", 26, PEACH, (0, -2.7)))
        self.wait(1)
