"""Step 14, Indicators and linearity: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from math import comb

from manim import (
    DOWN,
    LEFT,
    UL,
    UP,
    Circle,
    Create,
    FadeIn,
    FadeOut,
    MathTex,
    Rectangle,
    ShowPassingFlash,
    SurroundingRectangle,
    Text,
    Triangle,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, LessonScene

CARDS, DRAWS = 18, 6
PRIMES = (2, 3, 5, 7, 11, 13, 17)
HAND = (11, 4, 2, 15, 7, 8)  # the example hand: three primes
GUESTS = 100
ROLLS = 6
PEOPLE, DAYS = 23, 365
BIRTHDAY_AT_LEAST_ONE = 0.5073  # step 5: the chance of a shared birthday among 23
PANEL = 3.6  # centre of the right-hand panel
BASE = -1.0  # histogram baseline


def chance_prime() -> Fraction:
    return Fraction(len(PRIMES), CARDS)


def expected_primes(draws: int = DRAWS) -> Fraction:
    """Sum of `draws` indicators, each on with chance 7/18: the same with or without putting back."""
    return sum((chance_prime() for _ in range(draws)), Fraction(0))


def hands() -> int:
    return comb(CARDS, DRAWS)


def hypergeometric_pmf() -> list[Fraction]:
    """Share of the equally likely hands (no putting back) holding k primes, k = 0..6."""
    others = CARDS - len(PRIMES)
    return [Fraction(comb(len(PRIMES), k) * comb(others, DRAWS - k), hands()) for k in range(DRAWS + 1)]


def binomial_pmf() -> list[Fraction]:
    """Chance of k primes in six draws with putting back."""
    p = chance_prime()
    return [comb(DRAWS, k) * p**k * (1 - p) ** (DRAWS - k) for k in range(DRAWS + 1)]


def mean(pmf: list[Fraction]) -> Fraction:
    return sum((k * p for k, p in enumerate(pmf)), Fraction(0))


def expected_matches(guests: int = GUESTS) -> Fraction:
    return sum((Fraction(1, guests) for _ in range(guests)), Fraction(0))


def face_shows(rolls: int = ROLLS) -> Fraction:
    """Chance a given face shows at least once in `rolls` rolls: 1 - (5/6)^rolls."""
    return 1 - Fraction(5, 6) ** rolls


def expected_faces(rolls: int = ROLLS) -> Fraction:
    return 6 * face_shows(rolls)


def pairs(people: int = PEOPLE) -> int:
    return comb(people, 2)


def expected_pairs(people: int = PEOPLE) -> Fraction:
    return Fraction(pairs(people), DAYS)


def tex_int(n: int) -> str:
    return f"{n:,}".replace(",", "{,}")


def card_grid() -> VGroup:
    cells = VGroup()
    for n in range(1, CARDS + 1):
        box = Rectangle(width=0.8, height=0.8, stroke_color=GHOST, stroke_width=2)
        label = Text(str(n), font_size=26, color=INK).move_to(box)
        cells.add(VGroup(box, label))
    return cells.arrange_in_grid(3, 6, buff=0.1).move_to([-3.4, 1.0, 0])


def lights(hand: tuple[int, ...]) -> VGroup:
    """Six circles, each with the card drawn under it."""
    row = VGroup()
    for card in hand:
        dot = Circle(radius=0.3, stroke_color=GHOST, stroke_width=3)
        label = Text(str(card), font_size=24, color=GHOST).next_to(dot, DOWN, 0.1)
        row.add(VGroup(dot, label))
    return row.arrange(buff=0.45).move_to([-3.4, -1.9, 0])


def histogram(pmf: list[Fraction], title: str, centre: float) -> VGroup:
    """Bars for the share of outcomes with k primes, k = 0..6, standing on the baseline."""
    bars, nums = VGroup(), VGroup()
    for k, p in enumerate(pmf):
        bar = Rectangle(width=0.5, height=max(float(p), 0.004) * 5, stroke_width=0).set_fill(PEACH, 0.85)
        bar.move_to([centre + (k - 3) * 0.7, BASE, 0], aligned_edge=DOWN)
        bars.add(bar)
        nums.add(Text(str(k), font_size=24, color=GHOST).next_to(bar, DOWN, 0.15))
    name = Text(title, font_size=26, color=INK).move_to([centre, 1.65, 0])
    return VGroup(bars, nums, name)


def pointer(centre: float, value: Fraction) -> Triangle:
    x = centre + (float(value) - 3) * 0.7
    return Triangle(stroke_width=0).scale(0.2).set_fill(MINT, 1).move_to([x, BASE - 0.55, 0], aligned_edge=UP)


def title() -> Text:
    return Text("Indicators and linearity", font_size=30, color=GHOST).to_corner(UL)


def formula(src: str, color, y: float, size: int = 48) -> MathTex:
    return MathTex(src, color=color, font_size=size).move_to([PANEL, y, 0])


def on_panel(item, y: float):
    return item.move_to([PANEL, y, 0])


class Indicators(LessonScene):
    def construct(self) -> None:
        self.add(title())
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.back_to_the_question()
        self.recap()

    def question(self) -> None:
        self.cards = card_grid()
        ask = Text("Expected primes in 6 draws?", font_size=34, color=INK)
        on_panel(ask, 1.8)
        self.say(Create(self.cards), Write(ask), run_time=2)
        rule = VGroup(
            Text("1. card put back", font_size=30, color=MINT),
            Text("2. card not put back", font_size=30, color=LAVENDER),
        ).arrange(DOWN, aligned_edge=LEFT)
        on_panel(rule, 0.3)
        self.say(FadeIn(rule))
        slow = on_panel(Text("every hand: too slow", font_size=30, color=GHOST), -1.2)
        self.say(FadeIn(slow))
        pieces = on_panel(Text("yes / no pieces", font_size=34, color=PEACH), -1.2)
        self.say(FadeOut(slow), FadeIn(pieces))
        self.asked = VGroup(ask, rule, pieces)

    def intuition(self) -> None:
        marks = [self.cards[n - 1][0].animate.set_fill(MINT, 0.35) for n in PRIMES]
        self.say(FadeOut(self.asked), *marks)
        self.row = lights(HAND)
        key = on_panel(Text("light on = prime", font_size=30, color=INK), 1.8)
        self.say(Create(VGroup(*(d[0] for d in self.row))), FadeIn(key))
        on = [d for d, c in zip(self.row, HAND, strict=True) if c in PRIMES]
        count = on_panel(Text(f"primes: {len(on)}", font_size=34, color=PEACH), 0.5)
        self.say(
            *(d[0].animate.set_fill(PEACH, 0.9) for d in on),
            *(FadeIn(d[1]) for d in self.row),
            FadeIn(count),
        )
        chance = on_panel(MathTex(r"\text{chance on}=\tfrac{7}{18}", color=INK), -0.7)
        self.probe = SurroundingRectangle(self.row[0][0], color=PEACH)
        self.say(
            FadeOut(count, *(d[1] for d in self.row)),
            *(d[0].animate.set_fill(opacity=0) for d in on),
            Create(self.probe),
            FadeIn(chance),
        )
        guess = MathTex(r"6\cdot\tfrac{7}{18}=\tfrac{7}{3}", color=PEACH)
        self.say(Write(on_panel(guess, -1.9)))
        self.panel = VGroup(key, chance, guess)

    def derivation(self) -> None:
        define = on_panel(MathTex(r"\text{indicator }I=1\text{ or }0", color=INK), 2.7)
        self.say(FadeOut(self.panel, self.probe), Write(define))
        mean_i = formula(r"E[I]=1\cdot\text{chance}+0\cdot\text{rest}=\text{chance}", PEACH, 1.8, 34)
        self.say(Write(mean_i))
        count = on_panel(MathTex(r"X=I_1+I_2+\dots+I_6", color=INK, font_size=38), 0.9)
        self.say(Write(count))
        rule = on_panel(MathTex(r"E[X]=E[I_1]+\dots+E[I_6]", color=MINT, font_size=38), 0.0)
        self.say(Write(rule), hold=0.4)
        put_back = on_panel(MathTex(r"6\cdot\tfrac{7}{18}=\tfrac{7}{3}", color=MINT), -1.0)
        self.say(FadeIn(put_back))
        depend = on_panel(Text("draws depend on each other", font_size=28, color=LAVENDER), -1.9)
        self.say(FadeIn(depend))
        why = formula(r"\text{chance prime at draw }j=\tfrac{7}{18}", LAVENDER, -2.7, 32)
        flash = ShowPassingFlash(SurroundingRectangle(self.cards, color=PEACH), run_time=1.5)
        self.say(Write(why), flash, hold=0.4)
        again = on_panel(MathTex(r"6\cdot\tfrac{7}{18}=\tfrac{7}{3}", color=PEACH), -1.0)
        self.say(FadeOut(put_back, depend, why), FadeIn(again))
        steps = [
            Text(t, font_size=26, color=INK)
            for t in ("name the count", "one piece each", "write each chance", "add")
        ]
        recipe = VGroup(*steps).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([PANEL, -2.5, 0])
        self.say(FadeIn(recipe))
        self.shown = VGroup(self.cards, self.row, define, mean_i, count, rule, again, recipe)

    def demonstration(self) -> None:
        pmf_h, pmf_b = hypergeometric_pmf(), binomial_pmf()
        left = histogram(pmf_h, "no putting back", -3.5)
        right = histogram(pmf_b, "putting back", 3.5)
        total = MathTex(rf"\binom{{18}}{{6}}={tex_int(hands())}", color=GHOST, font_size=34)
        total.move_to([-3.5, 2.45, 0])
        self.say(FadeOut(self.shown), FadeIn(total), FadeIn(left[2]), hold=1.3)
        self.say(FadeIn(left[0]), FadeIn(left[1]))
        note = r"\text{average }\tfrac{7}{3}\approx 2.33"
        left_note = MathTex(note, color=MINT, font_size=32).move_to([-3.5, -2.7, 0])
        self.say(FadeIn(pointer(-3.5, mean(pmf_h))), FadeIn(left_note))
        right_note = MathTex(note, color=MINT, font_size=32).move_to([3.5, -2.7, 0])
        self.say(FadeIn(right), FadeIn(pointer(3.5, mean(pmf_b))), FadeIn(right_note))
        formula = MathTex(r"n\cdot p=6\cdot\tfrac{7}{18}", color=PEACH, font_size=34).move_to([3.5, 2.45, 0])
        self.say(Write(formula))
        same = Text("two shapes, one average", font_size=32, color=PEACH).move_to([0, -3.4, 0])
        self.say(FadeIn(same))
        self.shown = VGroup(total, left, right, left_note, right_note, formula, same)
        self.shown.add(*(m for m in self.mobjects if isinstance(m, Triangle)))

    def back_to_the_question(self) -> None:
        answer = MathTex(r"6\cdot\tfrac{7}{18}=\tfrac{7}{3}", color=PEACH, font_size=64).move_to([0, 0.6, 0])
        both = Text("with and without putting back", font_size=30, color=GHOST).next_to(answer, DOWN, 0.4)
        self.say(FadeOut(self.shown), Write(answer), FadeIn(both))
        self.say(
            FadeIn(Text("dependence changes nothing", font_size=30, color=LAVENDER).next_to(both, DOWN, 0.4))
        )
        self.hats()
        self.faces()
        self.birthdays()

    def hats(self) -> None:
        self.clear()
        self.add(title())
        head = Text("100 guests, 100 hats", font_size=36, color=INK).move_to([0, 2.4, 0])
        chance = MathTex(r"\text{a guest gets own hat: }\tfrac{1}{100}", color=MINT, font_size=40)
        chance.move_to([0, 1.2, 0])
        self.say(FadeIn(head), Write(chance))
        total = MathTex(r"100\cdot\tfrac{1}{100}=1", color=PEACH, font_size=60).move_to([0, -0.2, 0])
        atleast = Text("at least one match: about 63%", font_size=30, color=GHOST).move_to([0, -1.5, 0])
        self.say(Write(total), FadeIn(atleast), hold=0.4)
        pull = Text("several matches at once pull the average up", font_size=30, color=LAVENDER)
        self.say(FadeIn(pull.move_to([0, -2.5, 0])))

    def faces(self) -> None:
        self.clear()
        self.add(title())
        head = Text("6 rolls: how many different faces?", font_size=36, color=INK).move_to([0, 2.4, 0])
        light = Text("one light per face: on if it shows", font_size=30, color=MINT).move_to([0, 1.3, 0])
        self.say(FadeIn(head), FadeIn(light))
        miss = MathTex(r"P(\text{face never shows})=\left(\tfrac{5}{6}\right)^6", color=INK, font_size=40)
        self.say(Write(miss.move_to([0, 0.2, 0])), hold=0.4)
        src = r"6\left(1-\left(\tfrac{5}{6}\right)^6\right)=\tfrac{31031}{7776}\approx 3.99"
        total = MathTex(src, color=PEACH, font_size=44).move_to([0, -1.4, 0])
        self.say(Write(total), hold=0.9)

    def birthdays(self) -> None:
        self.clear()
        self.add(title())
        head = Text("23 people, 253 pairs", font_size=36, color=INK).move_to([0, 2.4, 0])
        light = MathTex(r"\text{pair matches: }\tfrac{1}{365}", color=MINT, font_size=40).move_to([0, 1.2, 0])
        self.say(FadeIn(head), Write(light), hold=0.4)
        total = MathTex(r"\tfrac{253}{365}\approx 0.693", color=PEACH, font_size=60).move_to([0, -0.2, 0])
        self.say(Write(total))
        two = MathTex(r"\text{at least one: }\approx 0.5073", color=GHOST, font_size=36).move_to([0, -1.5, 0])
        self.say(FadeIn(two), hold=0.4)

    def recap(self) -> None:
        self.clear()
        self.add(title())
        points = [
            "An indicator is 1 or 0; E[I] is the chance of its event.",
            "A count is a sum of indicators: add the chances, dependent or not.",
            "Name the count, one piece each, write each chance, add.",
            "Primes, hats, faces, pairs: one move.",
        ]
        rows = VGroup(*(Text(p, font_size=32, color=INK) for p in points)).arrange(DOWN, aligned_edge=LEFT)
        rows.shift(UP * 0.5)
        more = Text("Page: the hats demo · Drill: the exercises", font_size=28, color=PEACH)
        more.next_to(rows, DOWN, 0.8)
        self.say(FadeIn(rows[0]))
        for row in rows[1:3]:
            self.say(FadeIn(row))
        self.say(FadeIn(rows[3]), FadeIn(more))
