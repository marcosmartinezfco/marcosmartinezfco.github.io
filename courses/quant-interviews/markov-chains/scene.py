"""Step 9, Markov chains: the video for the page in this folder (see `script.md`)."""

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
LONG_RUN = 16  # flips in the long example run


def expected_steps(q: np.ndarray) -> np.ndarray:
    return np.linalg.solve(np.eye(len(q)) - q, np.ones(len(q)))


def reduced_equation() -> tuple[float, float]:
    """Put E1 = 1 + E0/2 into E0 = 1 + E1/2 + E0/2: the constant and the coefficient of E0."""
    return 1 + HALF * 1, HALF * HALF + HALF


def run_flips(seed: int) -> str:
    """Flips of one run, up to the first two heads in a row."""
    rng = np.random.default_rng(seed)
    flips = ""
    while not flips.endswith("HH"):
        flips += "HT"[rng.integers(0, 2)]
    return flips


def long_run() -> str:
    """The first seeded run that takes `LONG_RUN` flips to reach two heads."""
    return next(f for f in map(run_flips, range(10_000)) if len(f) == LONG_RUN)


def states_visited(flips: str) -> list[int]:
    """State after each flip: 0 start, 1 one head, 2 done."""
    state, out = 0, []
    for flip in flips:
        state = {(0, "H"): 1, (0, "T"): 0, (1, "H"): 2, (1, "T"): 0}[state, flip]
        out.append(state)
    return out


def running_mean(runs: int = RUNS, seed: int = SEED) -> np.ndarray:
    """The average wait for two heads after each of `runs` runs."""
    waits = [len(run_flips(seed + i)) for i in range(runs)]
    return np.cumsum(waits) / np.arange(1, runs + 1)


def walk(start: int = START, goal: int = GOAL, seed: int = WALK_SEED) -> list[int]:
    rng = np.random.default_rng(seed)
    fortune = [start]
    while 0 < fortune[-1] < goal:
        fortune.append(fortune[-1] + (1 if rng.integers(0, 2) else -1))
    return fortune


def ruin_win_chance(start: int = START, goal: int = GOAL) -> float:
    return start / goal


def ruin_bets(start: int = START, goal: int = GOAL) -> int:
    return start * (goal - start)


def tex(source: str, colour: ManimColor = INK, size: int = 34) -> MathTex:
    return MathTex(source, color=colour, font_size=size)


def words(source: str, colour: ManimColor = INK, size: int = 30) -> Text:
    return Text(source, color=colour, font_size=size)


def loop(node: Circle) -> CurvedArrow:
    top = node.get_top()
    return CurvedArrow(top + LEFT * 0.3, top + RIGHT * 0.3, angle=-PI * 1.4, color=GHOST)


def straight(a: Circle, b: Circle) -> Arrow:
    return Arrow(a.get_right(), b.get_left(), buff=0.08, color=GHOST)


def plane(x_max: int, x_step: int, y_max: int, across: str, up: str) -> VGroup:
    """Axes with their two titles; the axes come first."""
    axes = Axes(
        x_range=[0, x_max, x_step],
        y_range=[0, y_max, 2],
        x_length=10,
        y_length=4.0,
        axis_config={"color": GHOST, "include_numbers": True, "font_size": 24},
    ).shift(DOWN * 0.4)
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
        circles = [Circle(0.6, color=GHOST) for _ in range(3)]
        self.nodes = VGroup(*circles).arrange(RIGHT, buff=2.2)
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

    def edges(self) -> VGroup:
        return VGroup(self.sh, self.ss, self.hd, self.hs)

    def centre_of(self, state: int) -> np.ndarray:
        return self.nodes[state].get_center()


class MarkovChains(LessonScene):
    def construct(self) -> None:
        self.add(Text("Conditional expectation and Markov chains", font_size=30, color=GHOST).to_corner(UL))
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
        token = Dot(chain.centre_of(0) + DOWN * 0.95, color=PEACH, radius=0.14)
        steps = [
            AnimationGroup(FadeIn(letter), token.animate.move_to(chain.centre_of(state) + DOWN * 0.95))
            for letter, state in zip(letters, states_visited(flips), strict=True)
        ]
        self.say(FadeIn(token), Succession(*steps), run_time=6)
        self.say(Indicate(chain.edges(), color=PEACH))
        self.token_row = VGroup(token, letters)

    def derivation(self) -> None:
        chain = self.chain
        self.say(FadeOut(self.token_row), chain.animate.scale(0.62).move_to(LEFT * 3.7 + UP * 0.4))
        eq = [
            tex(r"E_0 = 1 + \tfrac12 E_1 + \tfrac12 E_0", INK),
            tex(r"E_1 = 1 + \tfrac12 \cdot 0 + \tfrac12 E_0", INK),
            tex(rf"E_0 = {reduced_equation()[0]} + {reduced_equation()[1]}\,E_0", INK),
        ]
        for i, row in enumerate(eq):
            row.move_to(RIGHT * 3.4 + UP * (1.8 - 1.0 * i))
        self.say(Indicate(chain.sh, color=PEACH), Indicate(chain.ss, color=PEACH))
        self.say(Write(eq[0]))
        self.say(Indicate(chain.hd, color=PEACH), Indicate(chain.hs, color=PEACH))
        self.say(Write(eq[1]))
        self.say(Write(eq[2]))
        e0, e1 = expected_steps(PATTERNS["HH"])
        answer = tex(rf"E_0 = {e0:.0f}, \quad E_1 = {e1:.0f}", PEACH, 40).move_to(RIGHT * 3.4 + DOWN * 1.4)
        new = [tex(f"{e:.0f}", PEACH, 36).move_to(n) for e, n in zip((e0, e1), chain.names, strict=False)]
        self.say(Write(answer), Transform(chain.names[0], new[0]), Transform(chain.names[1], new[1]))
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
        form = tex(r"(I - Q)\,\mathbf{e} = \mathbf{1}", PEACH, 48).shift(UP * 1.2)
        q = PATTERNS["HH"]
        rows = rf"{q[0, 0]:g} & {q[0, 1]:g} \\ {q[1, 0]:g} & {q[1, 1]:g}"
        qmat = tex(rf"Q = \begin{{pmatrix}} {rows} \end{{pmatrix}}", INK, 40)
        names = tex(r"\mathbf{e} = \text{expected flips from each state}", GHOST, 32)
        qmat = VGroup(qmat, names).arrange(DOWN, buff=0.5).next_to(form, DOWN, 0.8)
        self.say(FadeOut(plot), Write(form))
        self.say(FadeIn(qmat))
        values = {name: expected_steps(m)[0] for name, m in PATTERNS.items()}
        bars = VGroup()
        for i, (name, value) in enumerate(values.items()):
            bar = Rectangle(
                width=value * 0.5, height=0.5, stroke_width=0, fill_color=PEACH, fill_opacity=0.85
            )
            tag = words(f"{name}  {value:.0f}", INK, 28)
            bars.add(VGroup(tag, bar).arrange(RIGHT, buff=0.3).shift(DOWN * (0.9 * i)))
        bars.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(DOWN * 0.6 + LEFT * 1.5)
        self.say(FadeOut(form, qmat), FadeIn(bars))
        self.bars = bars

    def gamblers_ruin(self) -> None:
        fortune = walk()
        board = plane(len(fortune), 10, GOAL, "bets", "fortune, in pounds")
        axes = board[0]
        walls = VGroup(
            *(DashedLine(axes.c2p(0, y), axes.c2p(len(fortune), y), color=GHOST) for y in (0, GOAL))
        )
        self.say(FadeOut(self.bars), Create(axes), FadeIn(board[1:]), Create(walls), run_time=2)
        path = axes.plot_line_graph(range(len(fortune)), fortune, add_vertex_dots=False, line_color=PEACH)
        self.say(Create(path), run_time=5)
        sentence = rf"P(\text{{reach }} \pounds{GOAL}) = \tfrac{{{START}}}{{{GOAL}}}, \quad "
        sentence += rf"E[\text{{bets}}] = {START} \times {GOAL - START} = {ruin_bets()}"
        result = tex(sentence, PEACH).to_edge(UP, buff=1.0)
        self.say(Write(result))
        self.gambler = VGroup(board, walls, path, result)

    def back_to_question(self) -> None:
        chain = Chain("HH").shift(UP * 0.4)
        self.say(FadeOut(self.gambler), Create(chain), run_time=2)
        answer = tex(r"E_0 = 6", PEACH, 44).next_to(chain, DOWN, 0.8)
        self.say(Write(answer))
        four = tex(r"\text{HT: } E_0 = 4", PEACH, 44).move_to(answer)
        self.say(Transform(chain, Chain("HT").shift(UP * 0.4)), Transform(answer, four))
        self.say(Indicate(chain.hs, color=INK), Indicate(chain.hd, color=INK))
        race = words("Race HH against HT: each wins half the time", INK, 30).next_to(answer, DOWN, 0.6)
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
        for row in rows[1:]:
            self.say(FadeIn(row))
        self.say(FadeIn(more))
