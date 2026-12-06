"""Step 9, Markov chains: the video for the page in this folder (see `script.md`)."""

from itertools import accumulate

import numpy as np
from manim import (
    DOWN,
    LEFT,
    PI,
    RIGHT,
    UL,
    UP,
    AnimationGroup,
    Arrow,
    Axes,
    Circle,
    Create,
    CurvedArrow,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    ManimColor,
    MathTex,
    Rectangle,
    Succession,
    Text,
    Transform,
    VGroup,
    Write,
)
from video_style import GHOST, INK, MINT, PEACH, LessonScene

SEED = 2026
RUNS = 3000
HALF = 0.5
PATTERNS = {  # chances of moving between the unfinished states of each pattern
    "HH": np.array([[HALF, HALF], [HALF, 0]]),
    "HT": np.array([[HALF, HALF], [0, HALF]]),
    "HHH": np.array([[HALF, HALF, 0], [HALF, 0, HALF], [HALF, 0, 0]]),
}
START, GOAL, WALK_SEED = 3, 10, 6
AXIS = {"color": GHOST, "include_numbers": True, "font_size": 24}


def expected_steps(q: np.ndarray) -> np.ndarray:
    return np.linalg.solve(np.eye(len(q)) - q, np.ones(len(q)))


def reduced_equation() -> tuple[float, float]:
    return 1 + HALF * 1, HALF * HALF + HALF  # E1 = 1 + E0/2 put into E0 = 1 + E1/2 + E0/2


def run_flips(seed: int) -> str:
    """Flips of one run, up to the first two heads in a row."""
    rng = np.random.default_rng(seed)
    flips = ""
    while not flips.endswith("HH"):
        flips += "HT"[rng.integers(0, 2)]
    return flips


def long_run() -> str:
    return next(f for f in map(run_flips, range(10_000)) if len(f) == 16)


def states_visited(flips: str) -> list[int]:
    return list(accumulate(flips, lambda state, flip: state + 1 if flip == "H" else 0, initial=0))[1:]


def running_mean(runs: int = RUNS, seed: int = SEED) -> np.ndarray:
    waits = [len(run_flips(seed + i)) for i in range(runs)]
    return np.cumsum(waits) / np.arange(1, runs + 1)


def walk(start: int = START, goal: int = GOAL, seed: int = WALK_SEED) -> list[int]:
    rng = np.random.default_rng(seed)
    fortune = [start]
    while 0 < fortune[-1] < goal:
        fortune.append(fortune[-1] + (1 if rng.integers(0, 2) else -1))
    return fortune


def ruin_bets(start: int = START, goal: int = GOAL) -> int:
    return start * (goal - start)


def bar_row(name: str, value: float) -> VGroup:
    box = Rectangle(width=value * 0.5, height=0.5, stroke_width=0, fill_color=PEACH, fill_opacity=0.85)
    return VGroup(words(f"{name}  {value:.0f}", INK, 28), box).arrange(RIGHT, buff=0.3)


def tex(source: str, colour: ManimColor = INK, size: int = 34) -> MathTex:
    return MathTex(source, color=colour, font_size=size)


def words(source: str, colour: ManimColor = INK, size: int = 30) -> Text:
    return Text(source, color=colour, font_size=size)


def loop(node: Circle) -> CurvedArrow:
    return CurvedArrow(
        node.get_top() + LEFT * 0.3, node.get_top() + RIGHT * 0.3, angle=-PI * 1.4, color=GHOST
    )


def straight(a: Circle, b: Circle) -> Arrow:
    return Arrow(a.get_right(), b.get_left(), buff=0.08, color=GHOST)


def plane(x_max: int, x_step: int, y_max: int, across: str, up: str) -> VGroup:
    axes = Axes([0, x_max, x_step], [0, y_max, 2], 10, 4.0, axis_config=AXIS).shift(DOWN * 0.4)
    return VGroup(
        axes,
        words(across, GHOST, 22).next_to(axes.x_axis, DOWN, 0.5),
        words(up, GHOST, 22).next_to(axes.y_axis, UP, 0.15).shift(RIGHT * 1.2),
    )


def edge(arrow: Arrow, label: str, side: object) -> VGroup:
    return VGroup(arrow, words(label, GHOST, 24).next_to(arrow, side, 0.1))


class Chain(VGroup):
    """The states start, one head and done, with the arrows of a pattern ("HH" or "HT")."""

    def __init__(self, pattern: str = "HH") -> None:
        self.nodes = VGroup(*(Circle(0.6, color=GHOST) for _ in range(3))).arrange(RIGHT, buff=2.2)
        self.names = VGroup(tex("E_0", INK, 36), tex("E_1", INK, 36), words("done", INK, 26))
        for name, node in zip(self.names, self.nodes, strict=True):
            name.move_to(node)
        s, h, d = self.nodes
        back = CurvedArrow(h.get_bottom(), s.get_bottom(), angle=-PI / 2.2, color=GHOST)
        self.sh = edge(straight(s, h), "H ½", UP)
        self.ss = edge(loop(s), "T ½", UP + LEFT)
        if pattern == "HH":
            self.hd, self.hs = edge(straight(h, d), "H ½", UP), edge(back, "T ½", DOWN)
        else:
            self.hd, self.hs = edge(straight(h, d), "T ½", UP), edge(loop(h), "H ½", UP + RIGHT)
        super().__init__(self.nodes, self.names, self.sh, self.ss, self.hd, self.hs)


class MarkovChains(LessonScene):
    def construct(self) -> None:
        self.add(words("Conditional expectation and Markov chains", GHOST).to_corner(UL))
        self.question()
        self.intuition()
        self.derivation()
        self.demonstration()
        self.back_to_question()
        self.recap()

    def question(self) -> None:
        text = words(
            "You flip a fair coin until\nyou get two heads in a row.\nHow many flips do you expect?", INK, 36
        ).shift(UP * 2.3)
        self.say(Write(text), run_time=2)
        self.say(Indicate(text, color=PEACH))
        runs = (run_flips(22), long_run())
        rows = VGroup(*(words(" ".join(f) + f"   ({len(f)} flips)", INK, 34) for f in runs))
        rows.arrange(DOWN, buff=0.6).shift(DOWN * 0.6)
        self.say(FadeIn(rows))
        self.trick = words("name the states, one equation for each", PEACH, 40)
        self.say(FadeOut(text, rows), FadeIn(self.trick))

    def intuition(self) -> None:
        self.chain = chain = Chain("HH").shift(UP * 0.8)
        self.say(FadeOut(self.trick), Create(chain.nodes), FadeIn(chain.names), run_time=2)
        self.say(Create(chain.sh), Create(chain.ss))
        self.say(Create(chain.hd), Create(chain.hs))
        flips = run_flips(22)
        letters = VGroup(*(words(f, INK, 40) for f in flips)).arrange(RIGHT, buff=0.4).shift(DOWN * 2.4)
        spots = [n.get_center() + DOWN * 0.95 for n in chain.nodes]
        token = Dot(spots[0], color=PEACH, radius=0.14)
        moves = zip(letters, states_visited(flips), strict=True)
        steps = [
            AnimationGroup(FadeIn(letter), token.animate.move_to(spots[state])) for letter, state in moves
        ]
        self.say(Succession(FadeIn(token), *steps), run_time=6)
        self.say(Indicate(VGroup(chain.sh, chain.ss, chain.hd, chain.hs), color=PEACH))
        self.token_row = VGroup(token, letters)

    def derivation(self) -> None:
        chain = self.chain
        self.say(FadeOut(self.token_row), chain.animate.scale(0.62).move_to(LEFT * 3.7 + UP * 0.4))
        sources = (
            r"E_0 = 1 + \tfrac12 E_1 + \tfrac12 E_0",
            r"E_1 = 1 + \tfrac12 \cdot 0 + \tfrac12 E_0",
            rf"E_0 = {reduced_equation()[0]} + {reduced_equation()[1]}\,E_0",
        )
        eq = [tex(src).move_to(RIGHT * 3.4 + UP * (1.8 - i)) for i, src in enumerate(sources)]
        self.say(Indicate(chain.sh, color=PEACH), Indicate(chain.ss, color=PEACH))
        self.say(Write(eq[0]))
        self.say(Indicate(chain.hd, color=PEACH), Indicate(chain.hs, color=PEACH))
        self.say(Write(eq[1]))
        self.say(Write(eq[2]))
        e0, e1 = expected_steps(PATTERNS["HH"])
        answer = tex(rf"E_0 = {e0:.0f}, \quad E_1 = {e1:.0f}", PEACH, 40).move_to(RIGHT * 3.4 + DOWN * 1.4)
        solved = [
            Transform(n, tex(f"{e:.0f}", PEACH, 36).move_to(n))
            for e, n in zip((e0, e1), chain.names, strict=False)
        ]
        self.say(Write(answer), *solved)
        self.say(Indicate(VGroup(*eq), color=PEACH))
        self.derived = VGroup(*eq, answer)

    def demonstration(self) -> None:
        mean = running_mean()
        plot = plane(RUNS, 1000, 10, "runs", "average flips until two heads")
        axes = plot[0]
        six = DashedLine(axes.c2p(0, 6), axes.c2p(RUNS, 6), color=MINT)
        path = axes.plot_line_graph(
            np.arange(10, RUNS + 1), mean[9:], add_vertex_dots=False, line_color=PEACH
        )
        self.say(FadeOut(self.chain, self.derived), Create(axes), FadeIn(plot[1:]), Create(six), run_time=2)
        self.say(Create(path), run_time=4)
        final = words(f"after {RUNS:,} runs: {mean[-1]:.2f}", PEACH, 28).next_to(axes, UP, 0.2)
        self.say(FadeIn(final))
        self.matrix_and_patterns(VGroup(plot, six, path, final))
        self.gamblers_ruin()

    def matrix_and_patterns(self, plot: VGroup) -> None:
        form = tex(r"(I - Q)\,\mathbf{e} = \mathbf{1}", PEACH, 48).shift(UP * 1.8)
        q = PATTERNS["HH"]
        rows = rf"{q[0, 0]:g} & {q[0, 1]:g} \\ {q[1, 0]:g} & {q[1, 1]:g}"
        qmat = tex(rf"Q = \begin{{pmatrix}} {rows} \end{{pmatrix}}", INK, 40)
        names = tex(r"\mathbf{e} = \text{expected flips from each state}", GHOST, 30)
        qmat = VGroup(qmat, names).arrange(DOWN, buff=0.5).move_to(LEFT * 3.2 + DOWN * 0.3)
        e0, e1 = expected_steps(q)
        lines = [
            tex(r"\tfrac12 E_0 - \tfrac12 E_1 = 1", INK, 38),
            tex(r"-\tfrac12 E_0 + E_1 = 1", INK, 38),
            tex(rf"\mathbf{{e}} = ({e0:.0f},\ {e1:.0f})", PEACH, 38),
        ]
        stacked = VGroup(*lines).arrange(DOWN, buff=0.4).move_to(RIGHT * 3.2 + DOWN * 0.3)
        self.say(FadeOut(plot), Write(form))
        self.say(FadeIn(qmat))
        self.say(FadeIn(stacked))
        bars = VGroup(*(bar_row(name, expected_steps(m)[0]) for name, m in PATTERNS.items()))
        bars.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(DOWN * 0.6 + LEFT * 1.5)
        self.say(FadeOut(form, qmat, stacked), FadeIn(bars))
        self.bars = bars

    def gamblers_ruin(self) -> None:
        nodes = VGroup(*(Circle(0.38, color=PEACH if i in (0, GOAL) else GHOST) for i in range(GOAL + 1)))
        nodes.arrange(RIGHT, buff=0.1).shift(UP * 1.2)
        nums = VGroup(*(words(str(i), INK, 26).move_to(n) for i, n in enumerate(nodes)))
        token = Dot(nodes[START].get_center() + DOWN * 0.75, color=PEACH, radius=0.15)
        ends = VGroup(
            *(words(t, PEACH, 22).next_to(nodes[i], UP, 0.3) for t, i in (("ruin", 0), ("goal", GOAL)))
        )
        self.say(FadeOut(self.bars), Create(nodes), FadeIn(nums, ends, token), run_time=2)
        moves = ((-1, PI / 2, "−£1 ½"), (1, -PI / 2, "+£1 ½"))
        top = nodes[START].get_top()
        arrows = [CurvedArrow(top, nodes[START + d].get_top(), angle=a, color=GHOST) for d, a, _ in moves]
        tags = [
            words(t, GHOST, 22).next_to(arr, UP, 0.1).shift(RIGHT * d * 0.7)
            for (d, _, t), arr in zip(moves, arrows, strict=True)
        ]
        self.say(Create(VGroup(*arrows)), FadeIn(*tags))
        steps = [token.animate.move_to(nodes[f].get_center() + DOWN * 0.75) for f in walk()[1:]]
        self.say(Succession(*steps), run_time=6)
        src = rf"\text{{bets}} = {START}({GOAL}-{START}) = {START}\times{GOAL - START} = {ruin_bets()}"
        result = [
            tex(r"\text{fair game: average fortune stays } 3 \;\Rightarrow\; 10\,w = 3", INK, 36),
            tex(rf"w = \tfrac{{{START}}}{{{GOAL}}}", PEACH, 44),
            tex(src, PEACH, 36),
        ]
        VGroup(*result).arrange(DOWN, buff=0.45).move_to(DOWN * 1.5)
        for row in result:
            self.say(FadeIn(row))
        self.gambler = VGroup(nodes, nums, ends, token, *arrows, *tags, *result)

    def back_to_question(self) -> None:
        chain = Chain("HH").shift(UP * 0.4)
        self.say(FadeOut(self.gambler), Create(chain), run_time=2)
        answer = tex(r"E_0 = 6", PEACH, 44).next_to(chain, DOWN, 0.8)
        self.say(Write(answer))
        four = tex(r"\text{HT: } E_0 = 4", PEACH, 44).move_to(answer)
        self.say(Transform(chain, Chain("HT").shift(UP * 0.4)), Transform(answer, four))
        self.say(Indicate(chain.hs, color=INK), Indicate(chain.hd, color=INK))
        race = words("Race HH vs HT: after a head, one flip decides.\nH wins HH, T wins HT.", INK, 28)
        race.next_to(answer, DOWN, 0.6)
        self.say(FadeIn(race))
        self.closing = VGroup(chain, answer, race)

    def recap(self) -> None:
        points = [
            "First-step analysis: one equation per state.",
            "A Markov chain forgets its past.",
            "HH takes 6 flips, HT 4, HHH 14.",
            "(I − Q) e = 1 solves every state at once.",
            "Gambler's ruin, £3 to £10: win 3/10, 21 bets.",
        ]
        rows = VGroup(*(words(p, INK, 32) for p in points)).arrange(DOWN, aligned_edge=LEFT).shift(UP * 0.5)
        more = words("Page: the walk demo · Notebook: the exercises", PEACH, 28).next_to(rows, DOWN, 0.8)
        self.say(FadeOut(self.closing), FadeIn(rows[0]))
        for row in (*rows[1:], more):
            self.say(FadeIn(row))
