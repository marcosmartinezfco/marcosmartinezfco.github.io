"""Step 4, Conditional probability and Bayes: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from math import ceil, sqrt

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RESAMPLING_ALGORITHMS,
    RIGHT,
    UL,
    UP,
    FadeIn,
    FadeOut,
    FadeTransform,
    Group,
    ImageMobject,
    Indicate,
    MathTex,
    Rectangle,
    Succession,
    Text,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene

WORLD = 10_000
PRIOR = Fraction(1, 100)
SENS = Fraction(99, 100)
SPEC = Fraction(99, 100)
GRID = 100
PICTURE_AT = RIGHT * -3.0 + DOWN * 0.2
SIDE = RIGHT * 3.6
BAR = 6.0


def counts(sens: Fraction = SENS, spec: Fraction = SPEC) -> tuple[int, int, int, int]:
    """Of WORLD people: sick, healthy, sick who test positive, healthy who test positive."""
    sick = int(WORLD * PRIOR)
    healthy = WORLD - sick
    return sick, healthy, int(sick * sens), int(healthy * (1 - spec))


def posterior(sens: Fraction = SENS, spec: Fraction = SPEC) -> Fraction:
    _, _, true_pos, false_pos = counts(sens, spec)
    return Fraction(true_pos, true_pos + false_pos)


def bayes(prior: Fraction, sens: Fraction, false_alarm: Fraction) -> Fraction:
    return prior * sens / (prior * sens + (1 - prior) * false_alarm)


def after_positives(times: int) -> Fraction:
    """The chance of being sick after `times` independent positives: each multiplies the odds."""
    odds = PRIOR / (1 - PRIOR) * (SENS / (1 - SPEC)) ** times
    return odds / (1 + odds)


def rgba(colour: object, alpha: int = 255) -> list[int]:
    return [round(v * 255) for v in colour.to_rgb()] + [alpha]


def people_image(stage: int, sens: Fraction = SENS, spec: Fraction = SPEC) -> np.ndarray:
    """The 100 x 100 people: 0 all, 1 sick column marked, 2 sick tested, 3 all tested, 4 positives only."""
    sick_rows = round(float(sens) * GRID)
    alarm_rows = round(float(1 - spec) * GRID)
    img = np.tile(np.array(rgba(PLATE), dtype=np.uint8), (GRID, GRID, 1))
    if stage >= 1:
        img[:, 0] = rgba(PEACH)
    if stage >= 2:
        img[sick_rows:, 0] = rgba(GHOST)
    if stage >= 3:
        img[GRID - alarm_rows :, 1:] = rgba(LAVENDER)
    if stage >= 4:
        img[np.isin(img[:, :, 0], [rgba(PLATE)[0], rgba(GHOST)[0]])] = rgba(INK, 0)
    return img


def positives_image(true_pos: int, false_pos: int) -> np.ndarray:
    """The positives regrouped into one block: sick ones (peach) first, then healthy ones (lavender)."""
    total = true_pos + false_pos
    width = round(sqrt(0.6 * total))
    cells = np.zeros((ceil(total / width) * width, 4), dtype=np.uint8)
    cells[:true_pos] = rgba(PEACH)
    cells[true_pos:total] = rgba(LAVENDER)
    return cells.reshape(-1, width, 4)


def picture(array: np.ndarray, height: float = 4.4) -> ImageMobject:
    dots = np.repeat(np.repeat(array, 4, axis=0), 4, axis=1)  # each person is a dot: 3 pixels and a gap
    dots[3::4, :, 3] = 0
    dots[:, 3::4, 3] = 0
    image = ImageMobject(dots, resampling_algorithm=RESAMPLING_ALGORITHMS["nearest"])
    image.height = height
    return image.move_to(PICTURE_AT)


def bar(chance: float) -> VGroup:
    """A belief bar: the sick share in peach, the rest in plate."""
    rest = Rectangle(width=BAR, height=0.6, color=GHOST, stroke_width=3).set_fill(PLATE, 1)
    sick = Rectangle(width=max(BAR * chance, 0.03), height=0.6, color=PEACH, stroke_width=3).set_fill(
        PEACH, 1
    )
    return VGroup(rest, sick.move_to(rest.get_left(), aligned_edge=LEFT))


def ratio_tex(top: int, bottom: int, shown: Fraction) -> str:
    return rf"\frac{{{top}}}{{{bottom:,}}} = \frac{{{shown.numerator}}}{{{shown.denominator}}}".replace(
        ",", "{,}"
    )


def tex_part(formula: MathTex, part: str, colour: object) -> None:
    formula.set_color_by_tex(part, colour)


class Bayes(LessonScene):
    def construct(self) -> None:
        self.add(Text("Conditional probability and Bayes", font_size=30, color=GHOST).to_corner(UL))
        self.work = Group()
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.back_to_question()
        self.recap()

    def keep(self, *mobs: object) -> tuple[object, ...]:
        self.work.add(*mobs)
        return mobs

    def clear(self) -> FadeOut:
        gone = FadeOut(*self.work)
        self.work = Group()
        return gone

    def side(self, text: str, colour: object, y: float) -> Text:
        return self.keep(Text(text, font_size=34, color=colour).move_to(SIDE + UP * y))[0]

    def question(self) -> None:
        test = Text("test: 99% accurate\n1 person in 100 is sick", font_size=40, color=INK, line_spacing=1.2)
        test.move_to(UP * 1.8)
        ask = MathTex(r"P(\text{sick} \mid +) = \,?", color=PEACH, font_size=54).move_to(DOWN * 0.3)
        guess = Text("99%?", font_size=44, color=GHOST).move_to(RIGHT * 4.0 + DOWN * 0.3)
        rule = (
            VGroup(
                MathTex(r"P(+ \mid \text{sick}) = 0.99", color=INK, font_size=44),
                MathTex(r"P(- \mid \text{healthy}) = 0.99", color=INK, font_size=44),
            )
            .arrange(DOWN, buff=0.4)
            .move_to(DOWN * 1.6)
        )
        self.say(Write(test), run_time=2)
        self.say(FadeIn(rule))
        self.say(Write(ask))
        self.say(Succession(FadeIn(guess), Indicate(guess, color=PEACH)), run_time=2)
        self.keep(test, ask, rule, guess)

    def intuition(self) -> None:
        stages = [picture(people_image(s)) for s in range(5)]
        notes = [
            ("10,000 people", INK, 1.8),
            ("100 sick", PEACH, 0.8),
            ("99 test positive", PEACH, -0.2),
            ("9,900 healthy:\n99 test positive", LAVENDER, -1.5),
        ]
        self.say(self.clear(), FadeIn(stages[0]), FadeIn(self.side(*notes[0])))
        self.say(FadeTransform(stages[0], stages[1]), FadeIn(self.side(*notes[1])))
        self.say(FadeTransform(stages[1], stages[2]), FadeIn(self.side(*notes[2])))
        self.say(FadeTransform(stages[2], stages[3]), FadeIn(self.side(*notes[3])))
        self.say(FadeTransform(stages[3], stages[4]))
        block = picture(positives_image(*counts()[2:]))
        self.say(FadeTransform(stages[4], block))
        self.people = block

    def derivation(self) -> None:
        _, _, true_pos, false_pos = counts()
        half = MathTex(ratio_tex(true_pos, true_pos + false_pos, posterior()), color=INK, font_size=52)
        half.move_to(SIDE + UP * 1.5)
        self.say(self.clear(), FadeIn(half))
        flip = (
            VGroup(
                MathTex(
                    rf"{counts()[1]:,} \times 1\% = {false_pos}".replace(",", "{,}"),
                    color=LAVENDER,
                    font_size=40,
                ),
                MathTex(rf"{counts()[0]} \times 99\% = {true_pos}", color=PEACH, font_size=40),
            )
            .arrange(DOWN, buff=0.4)
            .move_to(SIDE + DOWN * 0.8)
        )
        self.say(FadeIn(flip), Indicate(self.people, color=INK, scale_factor=1.05))
        self.keep(half, flip)
        self.conditional_and_bayes()

    def conditional_and_bayes(self) -> None:
        cond = MathTex(r"P(A \mid B) = \frac{P(A \text{ and } B)}{P(B)}", color=INK, font_size=46)
        cond.move_to(SIDE + UP * 1.6)
        legend = Text("A = sick    B = positive", font_size=28, color=GHOST).move_to(SIDE + UP * 0.6)
        self.say(self.clear(), Write(cond), FadeIn(legend))
        self.say(Indicate(cond, color=PEACH))
        hit = f"{float(SENS):.2f} \\times {float(PRIOR):.2f}"
        miss = f"{float(1 - SPEC):.2f} \\times {float(1 - PRIOR):.2f}"
        top = MathTex(
            rf"\frac{{ {hit} }}{{ {hit} + {miss} }}",
            substrings_to_isolate=[hit, miss],
            font_size=46,
            color=INK,
        ).move_to(SIDE + DOWN * 0.3)
        tex_part(top, hit, PEACH)
        tex_part(top, miss, LAVENDER)
        self.say(FadeIn(top), Indicate(self.people, color=INK, scale_factor=1.05))
        rule = MathTex(
            r"P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}",
            substrings_to_isolate=["P(B \\mid A)", "P(A)"],
            font_size=46,
            color=INK,
        ).move_to(SIDE + DOWN * 2.0)
        tex_part(rule, "P(B \\mid A)", MINT)
        tex_part(rule, "P(A)", LAVENDER)
        self.keep(cond, legend, top, rule)
        self.say(Write(rule))
        self.say(Indicate(rule, color=PEACH))

    def demonstration(self) -> None:
        sens = spec = Fraction(9, 10)
        sick, healthy, true_pos, false_pos = counts(sens, spec)
        full = picture(people_image(3, sens, spec))
        self.say(self.clear(), FadeTransform(self.people, full))
        notes = [
            (f"{true_pos} of {sick} sick", PEACH, 1.2),
            (f"{false_pos} of {healthy:,} healthy", LAVENDER, 0.2),
        ]
        self.say(*(FadeIn(self.side(*n)) for n in notes))
        block = picture(positives_image(true_pos, false_pos))
        self.say(FadeTransform(full, block))
        answer = MathTex(
            ratio_tex(true_pos, true_pos + false_pos, posterior(sens, spec)), color=PEACH, font_size=52
        )
        answer.move_to(SIDE + DOWN * 1.5)
        self.say(FadeIn(answer))
        self.say(Indicate(block, color=INK, scale_factor=1.05))
        self.keep(block, answer)

    def back_to_question(self) -> None:
        chances = [PRIOR, posterior(), after_positives(2)]
        bars = (
            VGroup(*(bar(float(c)) for c in chances)).arrange(DOWN, buff=1.0).move_to(LEFT * 0.8 + DOWN * 0.2)
        )
        tags = VGroup(
            *(
                Text(t, font_size=30, color=c).next_to(b, RIGHT, 0.4)
                for t, c, b in zip(
                    ("prior: 1/100", "1 positive: 1/2", "2 positives: 99/100"),
                    (INK, PEACH, MINT),
                    bars,
                    strict=True,
                )
            )
        )
        self.say(self.clear(), FadeIn(bars[0], tags[0]))
        self.say(FadeIn(bars[1], tags[1]))
        rare = Text("the rarer the condition, the lower the bar", font_size=30, color=GHOST).move_to(
            DOWN * 3.0
        )
        self.say(Indicate(tags[0], color=PEACH), FadeIn(rare))
        self.keep(rare)
        times = VGroup(*(MathTex(r"\text{odds} \times 99", color=GHOST, font_size=36) for _ in range(2)))
        for label, upper, lower in zip(times, bars[:2], bars[1:], strict=True):
            label.move_to((upper.get_bottom() + lower.get_top()) / 2)
        odds = [Text(t, font_size=28, color=GHOST) for t in ("odds 1 to 99", "1 to 1", "99 to 1")]
        for label, b in zip(odds, bars, strict=True):
            label.move_to(b.get_left() + LEFT * 1.3)
        self.say(FadeIn(odds[0]))
        self.say(FadeIn(times))
        self.say(FadeIn(odds[1], odds[2], bars[2], tags[2]))
        self.keep(bars, tags, times, *odds)

    def recap(self) -> None:
        points = [
            "Conditional: count only where the evidence holds.",
            "Bayes: prior to posterior.",
            "99% accurate, 1 in 100 sick: a positive means 50%.",
            "Say it in counts out of 10,000 people.",
        ]
        rows = VGroup(*(Text(p, font_size=32, color=INK) for p in points)).arrange(DOWN, aligned_edge=LEFT)
        rows.shift(UP * 0.5)
        more = Text("Page: the test sliders · Notebook: the exercises", font_size=28, color=PEACH)
        more.next_to(rows, DOWN, 0.8)
        self.say(self.clear(), FadeIn(rows[0]))
        self.say(FadeIn(rows[1]))
        self.say(FadeIn(rows[2]))
        self.say(FadeIn(rows[3]))
        self.say(FadeIn(more))
