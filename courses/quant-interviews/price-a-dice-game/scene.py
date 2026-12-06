"""Step 10, Price a dice game: the video for the project in this folder (see `script.md`)."""

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UP,
    Axes,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    ManimColor,
    MathTex,
    Rectangle,
    ReplacementTransform,
    Square,
    Text,
    Transform,
    VGroup,
    Write,
)
from video_style import GHOST, INK, MINT, PEACH, PLATE, LessonScene

SEED = 2026
GAMES = 5000
FACES = range(1, 7)
REROLL = 3.5  # what a fresh roll is worth


def price(k: int) -> float:
    """Price of the rule "reroll when the first roll is at most k"."""
    return float(np.mean([r if r > k else REROLL for r in FACES]))


def best_k() -> int:
    return int(np.argmax([price(k) for k in range(7)]))


def kept_squares() -> int:
    """Sum of the squares of the faces the rule keeps: 4, 5 and 6."""
    return sum(f * f for f in FACES if f > 3)


def fresh_square() -> float:
    """Average square of a fresh roll."""
    return sum(f * f for f in FACES) / 6


def second_moment() -> float:
    return kept_squares() / 6 + 0.5 * fresh_square()


def variance() -> float:
    return second_moment() - price(3) ** 2


def plain_variance() -> float:
    return 91 / 6 - REROLL**2


def two_rerolls() -> float:
    return (5 + 6) / 6 + (4 / 6) * price(3)


def payouts(games: int = GAMES, seed: int = SEED) -> np.ndarray:
    first, second = np.random.default_rng(seed).integers(1, 7, size=(2, games))
    return np.where(first <= 3, second, first)


def running_mean(games: int = GAMES) -> np.ndarray:
    return np.cumsum(payouts(games)) / np.arange(1, games + 1)


def tex(source: str, colour: ManimColor = INK, size: int = 34) -> MathTex:
    return MathTex(source, color=colour, font_size=size)


def words(source: str, colour: ManimColor = INK, size: int = 30) -> Text:
    return Text(source, color=colour, font_size=size)


def bar(axes: Axes, x: float, height: float, colour: ManimColor, opacity: float = 0.85) -> Rectangle:
    low, high = axes.c2p(x, 0), axes.c2p(x, height)
    width = (axes.c2p(1, 0)[0] - axes.c2p(0, 0)[0]) * 0.7
    return Rectangle(
        width=width, height=high[1] - low[1], stroke_width=0, fill_color=colour, fill_opacity=opacity
    ).move_to(low, aligned_edge=DOWN)


class PriceADiceGame(LessonScene):
    def construct(self) -> None:
        self.add(Text("Price a dice game", font_size=30, color=GHOST).to_corner(UL))
        self.goal()
        self.method()
        self.result()
        self.meaning()

    def goal(self) -> None:
        self.axes = Axes(
            x_range=[0, 7, 1], y_range=[0, 6.5, 1], x_length=6.6, y_length=4.2, axis_config={"color": GHOST}
        ).shift(LEFT * 3.4 + DOWN * 0.5)
        self.faces = VGroup(*(VGroup(Square(0.8, color=INK), words(str(f), INK, 34)) for f in FACES))
        self.faces.arrange(RIGHT, buff=0.25).shift(UP * 0.3)
        first = words("Roll one die. Get paid the number shown, in pounds.", INK, 34).shift(UP * 2.0)
        self.say(Write(first), FadeIn(self.faces), run_time=2)
        again = words("Not happy? Roll once more, and keep the second.", MINT, 34).shift(DOWN * 1.6)
        self.say(Write(again))
        ask = words("What would you pay to play?", PEACH, 44).shift(DOWN * 1.6)
        self.say(Transform(again, ask), Indicate(self.faces, color=PEACH))
        goal = words("Goal: a fair price, and how much one game swings", INK, 32).shift(DOWN * 2.8)
        self.say(FadeIn(goal))
        self.intro = VGroup(first, again, goal)

    def method(self) -> None:
        axes = self.axes
        self.bars = VGroup(*(bar(axes, f, f, GHOST, 0.6) for f in FACES))
        names = VGroup(*(words(str(f), GHOST, 24).move_to(axes.c2p(f, 0) + DOWN * 0.3) for f in FACES))
        line = DashedLine(axes.c2p(0, REROLL), axes.c2p(7, REROLL), color=MINT)
        tag = words("a reroll: 3.5", MINT, 26).next_to(line, UP, 0.1).align_to(line, LEFT)
        self.say(
            FadeOut(self.intro),
            ReplacementTransform(self.faces, self.bars),
            Create(axes.x_axis),
            FadeIn(names),
            Create(line),
            FadeIn(tag),
            run_time=2,
        )
        keep = VGroup(*self.bars[3:])
        self.say(*(b.animate.set_fill(PEACH, 0.85) for b in keep))
        redo = [bar(axes, f, REROLL, MINT, 0.85) for f in (1, 2, 3)]
        self.say(*(Transform(b, new) for b, new in zip(self.bars[:3], redo, strict=True)))
        self.panel_steps(line, tag, names)

    def panel_steps(self, line: DashedLine, tag: Text, names: VGroup) -> None:
        rows = [
            tex(r"\text{keep: } \tfrac{4+5+6}{3} = 5", PEACH),
            tex(r"\text{reroll: } 3.5", MINT),
            tex(rf"\tfrac{{5 + {REROLL}}}{{2}} = {price(3):.2f}", PEACH, 44),
        ]
        for i, row in enumerate(rows):
            row.move_to(RIGHT * 3.6 + UP * (1.8 - 0.8 * i))
        mean = DashedLine(self.axes.c2p(0, price(3)), self.axes.c2p(7, price(3)), color=PEACH)
        self.say(Indicate(VGroup(*self.bars[3:]), color=INK), Write(rows[0]), Write(rows[1]))
        self.say(Write(rows[2]), Create(mean))
        swing = words("the other half: the swing", INK, 30).move_to(RIGHT * 3.6 + UP * 1.8)
        self.say(FadeOut(*rows), FadeIn(swing))
        parts = [
            tex(rf"\text{{keep: }} \tfrac{{16+25+36}}{{6}} = \tfrac{{{kept_squares()}}}{{6}}", PEACH, 32),
            tex(rf"\text{{reroll: }} \tfrac12 \cdot \tfrac{{{round(fresh_square() * 6)}}}{{6}}", MINT, 32),
            tex(rf"E[X^2] = \tfrac{{245}}{{12}} \approx {second_moment():.2f}", INK),
            tex(
                rf"\operatorname{{Var}} = \tfrac{{245}}{{12}} - {price(3):.2f}^2 \approx {variance():.2f}",
                PEACH,
            ),
        ]
        for i, row in enumerate(parts):
            row.move_to(RIGHT * 3.6 + UP * (0.7 - 0.9 * i))
        for row in parts:
            self.say(Write(row))
        check = words("check: simulate, and try every k", INK, 26).move_to(RIGHT * 3.6 + DOWN * 3.0)
        self.say(FadeIn(check))
        self.method_group = VGroup(self.axes.x_axis, self.bars, line, tag, names, mean, swing, check, *parts)

    def result(self) -> None:
        big = tex(rf"\pounds{price(3):.2f}", PEACH, 110)
        rule = words("reroll 1, 2 or 3 · keep 4, 5 or 6", INK, 34).next_to(big, DOWN, 0.5)
        self.say(FadeOut(self.method_group), Write(big), FadeIn(rule))
        plot = self.simulation()
        self.say(FadeOut(big, rule), Create(plot[:3]), Create(plot[3]), run_time=6)
        rules = self.rules_chart()
        self.say(FadeOut(plot), FadeIn(rules))
        self.swing(rules)

    def simulation(self) -> VGroup:
        axes = Axes(
            x_range=[0, GAMES, 1000],
            y_range=[3, 5, 0.5],
            x_length=10,
            y_length=4.2,
            axis_config={"color": GHOST, "include_numbers": True, "font_size": 24},
        ).shift(DOWN * 0.5)
        mean = running_mean()
        label = words(f"after {GAMES:,} games: {mean[-1]:.3f}", PEACH, 28).next_to(axes, UP, 0.2)
        target = DashedLine(axes.c2p(0, price(3)), axes.c2p(GAMES, price(3)), color=MINT)
        path = axes.plot_line_graph(
            np.arange(50, GAMES + 1), mean[49:], add_vertex_dots=False, line_color=PEACH
        )
        return VGroup(axes, label, target, path)

    def rules_chart(self) -> VGroup:
        axes = Axes(
            x_range=[0, 7, 1], y_range=[0, 5, 1], x_length=8, y_length=4, axis_config={"color": GHOST}
        )
        axes.shift(DOWN * 0.5)
        bars = VGroup(*(bar(axes, k + 0.5, price(k), PEACH if k == best_k() else PLATE) for k in range(7)))
        names = VGroup(
            *(words(f"{k}", GHOST, 24).move_to(axes.c2p(k + 0.5, 0) + DOWN * 0.3) for k in range(7))
        )
        title = words("price when you reroll a first roll of at most k", GHOST, 26).next_to(axes, UP, 0.3)
        values = VGroup(*(words(f"{price(k):.2f}", INK, 22).next_to(b, UP, 0.1) for k, b in enumerate(bars)))
        return VGroup(bars, names, title, values)

    def swing(self, rules: VGroup) -> None:
        sd = variance() ** 0.5
        rows = VGroup(
            tex(
                rf"\operatorname{{Var}} \approx {variance():.2f}, \quad \sigma \approx \pounds{sd:.2f}",
                PEACH,
                44,
            ),
            tex(rf"\text{{plain die: }} \tfrac{{91}}{{6}} - 3.5^2 \approx {plain_variance():.2f}", GHOST, 38),
        ).arrange(DOWN, buff=0.6)
        smaller = words("smaller: low payouts replaced by averages", MINT, 30).next_to(rows, DOWN, 0.6)
        self.say(FadeOut(rules), Write(rows[0]))
        self.say(FadeIn(rows[1]))
        self.say(FadeIn(smaller))
        final = tex(
            rf"\tfrac{{5+6}}{{6}} + \tfrac{{4}}{{6}} \times 4.25 = "
            rf"\tfrac{{14}}{{3}} \approx \pounds{two_rerolls():.2f}",
            PEACH,
            44,
        )
        self.say(FadeOut(rows, smaller), *self.second_reroll())
        self.say(FadeOut(self.second), Write(final))
        self.final = final

    def second_reroll(self) -> list:
        """With two rerolls a reroll is worth the one-reroll price, so only a 5 or a 6 is kept."""
        axes = Axes(
            x_range=[0, 7, 1], y_range=[0, 6.5, 1], x_length=6.6, y_length=4.2, axis_config={"color": GHOST}
        )
        axes.shift(DOWN * 0.5)
        heights = [(f, f) if f > 4 else (f, price(3)) for f in FACES]
        bars = VGroup(*(bar(axes, f, h, PEACH if f > 4 else MINT) for f, h in heights))
        tag = words(f"a reroll is now worth {price(3):.2f}", MINT, 28).next_to(axes, UP, 0.3)
        names = VGroup(*(words(str(f), GHOST, 24).move_to(axes.c2p(f, 0) + DOWN * 0.3) for f in FACES))
        self.second = VGroup(axes, bars, tag, names)
        return [Create(axes), FadeIn(bars, tag, names)]

    def meaning(self) -> None:
        sd = variance() ** 0.5
        card = tex(rf"\pounds{price(3):.2f} \pm \pounds{sd:.2f}", PEACH, 80).shift(UP * 1.4)
        self.say(FadeOut(self.final), Write(card))
        self.say(Indicate(card, color=INK))
        steps = words("work backwards  →  compare with the next roll  →  simulate", INK, 32).next_to(
            card, DOWN, 0.9
        )
        self.say(FadeIn(steps))
        line = Axes(
            x_range=[0, 7, 1], y_range=[0, 1, 1], x_length=8, y_length=0.1, axis_config={"color": GHOST}
        )
        line.shift(DOWN * 1.8)
        dot = Dot(line.c2p(price(3), 0), color=PEACH)
        ends = VGroup(Dot(line.c2p(1, 0), color=INK), Dot(line.c2p(6, 0), color=INK))
        note = words("one game: £1 to £6", INK, 28).next_to(line, DOWN, 0.5)
        self.say(Create(line.x_axis), FadeIn(dot, ends, note))
