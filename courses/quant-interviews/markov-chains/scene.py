from collections import Counter
from fractions import Fraction
from itertools import combinations

import manim as mn
import numpy as np
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PINK, LessonScene

SEED, WALKS, TARGET = 1, 2000, 7
CLS = {3: PEACH, 2: LAVENDER, 1: MINT, 0: PINK}
H = Fraction(1, 2)


def neighbours(v: int) -> list[int]:
    return [v ^ (1 << i) for i in range(3)]


def distance(v: int) -> int:
    return (v ^ TARGET).bit_count()


def move_chances(v: int) -> dict[int, Fraction]:
    return {d: Fraction(n, 3) for d, n in Counter(distance(w) for w in neighbours(v)).items()}


def ant_p() -> list[list[Fraction]]:
    rows = [move_chances(min(v for v in range(8) if distance(v) == d)) for d in (3, 2, 1)]
    return [[r.get(e, Fraction(0)) for e in (3, 2, 1, 0)] for r in rows] + [[Fraction(0)] * 3 + [Fraction(1)]]


ANT_Q = [r[:3] for r in ant_p()[:3]]


def solve(a: list[list[Fraction]], b: list[Fraction]) -> list[Fraction]:
    m = [[*row, x] for row, x in zip(a, b, strict=True)]
    for i in range(len(m)):
        p = next(r for r in range(i, len(m)) if m[r][i])
        m[i], m[p] = m[p], m[i]
        m[i] = [x / m[i][i] for x in m[i]]
        for r in range(len(m)):
            if r != i:
                m[r] = [x - m[r][i] * y for x, y in zip(m[r], m[i], strict=True)]
    return [row[-1] for row in m]


def i_minus(q: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[(i == j) - x for j, x in enumerate(row)] for i, row in enumerate(q)]


def hitting(q: list[list[Fraction]]) -> list[Fraction]:
    return solve(i_minus(q), [Fraction(1)] * len(q))


def matmul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)] for row in a]


def deuce_q(p: Fraction) -> list[list[Fraction]]:
    zero = Fraction(0)
    return [[zero, p, 1 - p], [1 - p, zero, zero], [p, zero, zero]]


def deuce(p: Fraction) -> tuple[list[Fraction], Fraction]:
    return solve(i_minus(deuce_q(p)), [Fraction(0), p, Fraction(0)]), 2 / (1 - 2 * p * (1 - p))


def walk(rng: np.random.Generator) -> list[int]:
    path = [0]
    while path[-1] != TARGET:
        path.append(path[-1] ^ (1 << int(rng.integers(3))))
    return path


def walk_lengths() -> list[int]:
    rng = np.random.default_rng(SEED)
    return [len(walk(rng)) - 1 for _ in range(WALKS)]


def deck_counts() -> tuple[int, int, int, int, int]:
    orders = list(combinations(range(6), 4))
    red2 = [o for o in orders if 1 in o]
    first_two = [o for o in orders if 0 in o and 1 in o]
    return len(orders), len(red2), sum(2 in o for o in red2), len(first_two), sum(2 in o for o in first_two)


def fr(x: Fraction | int) -> str:
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    return rf"{'-' if x < 0 else ''}\frac{{{abs(x.numerator)}}}{{{x.denominator}}}"


DIST = [distance(v) for v in range(8)]
COIN_Q = [[H, H], [H, Fraction(0)]]
REGIME_P = [[Fraction(9, 10), Fraction(1, 10)], [Fraction(3, 10), Fraction(7, 10)]]
PARTS = "question states equations matrix simulation coin bug regime deuce_game deck interview recap"
EQS = [r"E_3 = 1 + E_2", r"E_2 = 1 + \frac23 E_1 + \frac13 E_3", r"E_1 = 1 + \frac23 E_2"]
EDGES = [(v, w) for v in range(8) for w in neighbours(v) if v < w]


def cube_pos(v: int) -> np.ndarray:
    return np.array([-5.3 + (v & 1) * 2 + (v >> 2 & 1), -1.4 + (v >> 1 & 1) * 2 + (v >> 2 & 1) * 0.8, 0])


def bug_q(n: int) -> list[list[Fraction]]:
    return [[H * (abs(i - j) == 1) + H * (i == 0 and j == 1) for j in range(n)] for i in range(n)]


def tex(s: str, size: int = 38, colour: mn.ManimColor = INK) -> mn.MathTex:
    return mn.MathTex(s, font_size=size, color=colour)


def txt(s: str, size: int = 30, colour: mn.ManimColor = INK) -> mn.Text:
    return mn.Text(s, font_size=size, color=colour)


def put(m: mn.Mobject, x: float, y: float) -> mn.Mobject:
    return m.move_to([x, y, 0])


def rhs_of(left: mn.Mobject, rows: list[list[Fraction | str]]) -> mn.VGroup:
    return mn.VGroup(tex("="), mat(rows)).arrange(mn.RIGHT, buff=0.3).next_to(left, mn.RIGHT, 0.3)


def mat(rows: list[list[Fraction | str]], scale: float = 0.8) -> mn.Matrix:
    cells = [[x if isinstance(x, str) else fr(x) for x in row] for row in rows]
    m = mn.Matrix(cells, h_buff=1.4, v_buff=1.3, element_alignment_corner=mn.ORIGIN)
    return m.scale(scale).set_color(INK)


def ant_graph() -> mn.VGroup:
    p, nodes, arrows = ant_p(), {}, mn.VGroup()
    for i, d in enumerate((3, 2, 1, 0)):
        circle = mn.Circle(0.38, color=CLS[d])
        nodes[str(d)] = put(mn.VGroup(circle, txt(str(d), 30, CLS[d]).move_to(circle)), 2 * i, 2.1)
    for i, j in ((i, j) for i in range(3) for j in range(4) if i != j and p[i][j]):
        sign, y = (1 if j > i else -1), 2.1 + (-0.22 if j > i else 0.22)
        x0, x1 = (2 * k + sign * s for k, s in ((i, 0.42), (j, -0.42)))
        arrow = mn.Arrow([x0, y, 0], [x1, y, 0], buff=0, color=GHOST, stroke_width=3, tip_length=0.18)
        arrows.add(arrow, put(tex(fr(p[i][j]), 32), (x0 + x1) / 2, y - sign * 0.45))
    g = mn.VGroup(*nodes.values(), arrows)
    g.nodes, g.edges = nodes, arrows
    return g


class MarkovChains(LessonScene):
    def construct(self) -> None:
        self.add(txt("Name the states, write the matrix", 30, GHOST).to_corner(mn.UL))
        self.cur = mn.VGroup()
        for name in PARTS.split():
            getattr(self, name)()

    def swap(self, *new: mn.Mobject, run_time: float = 1.0) -> None:
        self.say(mn.FadeOut(self.cur), mn.FadeIn(*new), run_time=run_time)
        self.cur = mn.VGroup(*new)

    def more(self, *new: mn.Mobject, gone: tuple[mn.Mobject, ...] = (), hold: float = 0.0) -> None:
        self.say(mn.FadeOut(mn.VGroup(*gone)), mn.FadeIn(*new), hold=hold)
        self.cur.add(*new)

    def question(self) -> None:
        self.edges = mn.VGroup(*(mn.Line(cube_pos(v), cube_pos(w), color=GHOST) for v, w in EDGES))
        self.dots = {v: mn.Dot(cube_pos(v), radius=0.13, color=INK) for v in range(8)}
        self.cube = mn.VGroup(self.edges, *self.dots.values())
        self.ant = mn.Dot(cube_pos(0), radius=0.2, color=PEACH)
        ask = put(txt("Average steps to the\nopposite corner?", 40, PEACH), 2.6, 1.2)
        plan = put(txt("state: just enough memory\nlump the cube\none matrix equation", 30), 2.6, -1.4)
        self.say(mn.Create(self.edges), mn.FadeIn(*self.dots.values(), self.ant))
        self.say(mn.Write(ask), mn.Indicate(self.dots[TARGET], color=PEACH))
        self.say(mn.Indicate(mn.VGroup(*self.dots.values()), color=PEACH))
        self.say(mn.FadeIn(plan))
        self.clutter = mn.VGroup(ask, plan)

    def states(self) -> None:
        prop = put(txt("next step: depends on the\ncorner now, not on the past", 30), 2.6, 1.0)
        rule = put(txt("same chances from every corner\nat the same distance", 30, PEACH), 2.6, 1.0)
        near = [mn.Indicate(self.dots[w], color=MINT if distance(w) == 1 else PEACH) for w in neighbours(1)]
        digit = (txt(str(k), 36, CLS[k]).next_to(cube_pos(v), mn.UR, 0.15) for v, k in enumerate(DIST))
        self.digits = mn.VGroup(*(d.set_z_index(2) for d in digit))
        path = walk(np.random.default_rng(SEED))[:10]
        route = mn.VMobject().set_points_as_corners([cube_pos(v) for v in path])
        self.say(mn.FadeOut(self.clutter), mn.MoveAlongPath(self.ant, route), run_time=5)
        self.say(mn.FadeIn(prop))
        paint = [self.dots[v].animate.set_color(CLS[distance(v)]) for v in range(8)]
        self.say(mn.FadeOut(prop, self.ant), *paint, mn.FadeIn(self.digits))
        self.say(mn.Indicate(self.dots[1], color=PEACH), *near)
        self.say(*(mn.Indicate(self.dots[v], color=INK) for v in (1, 2, 4, 3, 5, 6)))
        self.say(mn.FadeIn(rule))
        self.chain = ant_graph()
        self.say(mn.FadeOut(rule), mn.FadeIn(*self.chain.nodes.values(), self.chain.edges[:2]))
        self.say(mn.FadeIn(self.chain.edges[2:]))

    def equations(self) -> None:
        defn = put(tex(r"E_d = \text{average steps from distance } d", 34), 0, 0.55)
        rows = [put(tex(s, 36), 0, -0.75 * i) for i, s in enumerate(EQS)]
        sub = r"E_2 = 1 + \frac23\left(1 + \frac23 E_2\right) + \frac13\left(1 + E_2\right)"
        sub = put(tex(sub, 34), 0, -2.4)
        collect = put(tex(r"E_2 = 2 + \frac79 E_2 \Rightarrow E_2 = 9", 34), 0, -2.4)
        result = put(tex(r"E_3 = 10, \quad E_2 = 9, \quad E_1 = 7", 36, PEACH), 0, -3.3)
        shift = self.chain.animate.move_to([0.3, 1.8, 0])
        self.say(mn.FadeOut(self.cube, self.digits), shift, mn.Write(defn))
        for row, name in zip(rows, "321", strict=True):
            self.say(mn.Write(row), mn.Indicate(self.chain.nodes[name], color=INK))
        self.say(mn.Write(sub), mn.FadeOut(defn))
        self.say(mn.Succession(mn.FadeOut(sub), mn.Write(collect)))
        self.say(mn.Write(result))
        self.say(mn.FadeOut(collect), mn.Indicate(result, color=INK))
        self.cur = mn.VGroup(self.chain, *rows, result)

    def matrix(self) -> None:
        order = put(txt("rows and columns in the order 3, 2, 1, 0", 26, GHOST), 0, -2.4)
        pm, qm = put(mat(ant_p(), 0.9), 0.3, 0.1), put(mat(ANT_Q, 0.9), 0.3, 0.1)
        head = put(tex(r"h = \mathbf{1} + Q\,h", 40), 0, 2.6)
        head2 = put(tex(r"(I - Q)\,h = \mathbf{1}", 40), 0, 2.6)
        left = put(mat(i_minus(ANT_Q)), -2.6, 0)
        sym = mat([["E_3"], ["E_2"], ["E_1"]]).next_to(left, mn.RIGHT, 0.3)
        ones = rhs_of(sym, [[1], [1], [1]])
        nums = mat([[x] for x in hitting(ANT_Q)]).move_to(sym)
        check = put(tex(r"-\frac{10}{3} + 9 - \frac{14}{3} = 9 - 8 = 1", 36, MINT), 0, -2.4)
        self.say(mn.FadeOut(self.cur), mn.FadeIn(order, pm))
        self.say(mn.Indicate(pm.get_rows()[3], color=PEACH))
        caption = txt("rows and columns in the order 3, 2, 1", 26, GHOST).move_to(order)
        qname = tex("Q =").next_to(qm, mn.LEFT)
        self.say(mn.FadeOut(pm), mn.FadeIn(qm, qname), mn.Transform(order, caption))
        self.say(mn.Indicate(qm.get_rows()[2], color=PEACH))
        self.say(mn.Write(head))
        self.say(mn.FadeOut(head), mn.FadeIn(head2))
        flash = mn.ShowPassingFlash(mn.SurroundingRectangle(left.get_rows()[0], color=PEACH))
        self.say(mn.FadeOut(qm, qname, order), mn.Succession(mn.FadeIn(left, sym, ones), flash))
        self.say(mn.FadeOut(sym), mn.FadeIn(nums), mn.Write(check))
        self.cur = mn.VGroup(head2, left, nums, ones, check)

    def simulation(self) -> None:
        lengths, xs = walk_lengths(), range(50, WALKS + 1, 50)
        axes = put(mn.Axes(x_range=[0, WALKS, 500], y_range=[6, 14, 2], x_length=6, y_length=3.6), 3.3, 0.3)
        axes.add_coordinates().set_color(GHOST)
        ten = mn.DashedLine(axes.c2p(0, 10), axes.c2p(WALKS, 10), color=MINT)
        names = mn.VGroup(txt("walks", 24, GHOST).next_to(axes, mn.DOWN, 0.1))
        names.add(txt("average steps", 24, GHOST).rotate(mn.PI / 2).next_to(axes, mn.LEFT, 0.1))
        names.add(put(txt("all 8 corners", 26, GHOST), -3.8, -2.2))
        line = axes.plot_line_graph(
            xs, [sum(lengths[:n]) / n for n in xs], add_vertex_dots=False, line_color=PEACH
        )
        shown = txt(f"average of {WALKS} walks ≈ {np.mean(lengths):.1f}", 26, PEACH).next_to(axes, mn.UP, 0.2)
        self.say(
            mn.FadeOut(self.cur),
            mn.FadeIn(self.cube, self.digits, names),
            mn.Create(axes),
            mn.Create(ten),
            mn.Create(line),
            run_time=4,
        )
        self.say(mn.Write(shown))
        self.cur = mn.VGroup(self.cube, self.digits, axes, ten, names, line, shown)

    def coin(self) -> None:
        qm, (win, wait) = put(mat(COIN_Q), -2.5, -0.7), hitting(COIN_Q)
        sol = put(tex(rf"h = ({fr(win)},\ {fr(wait)})", 40, PEACH), 2.5, -0.7)
        check = tex(r"\frac12\cdot 6 - \frac12\cdot 4 = 1, \quad 4 - \frac12\cdot 6 = 1", 36, MINT)
        said = "states: start, 1 head\nstart: tail stays, head moves\n1 head: head finishes, tail goes back"
        self.swap(put(txt(said, 28), 0, 2.2))
        self.say()
        self.more(tex("Q =").next_to(qm, mn.LEFT), qm)
        self.more(sol, put(check, 0, -2.5))

    def bug(self) -> None:
        h, h6 = hitting(bug_q(4)), hitting(bug_q(6))
        squares = tex(rf"0 \to 4: {fr(h[0])} = 4^2, \quad 0 \to 6: {fr(h6[0])} = 6^2", 38, MINT)
        self.swap(put(txt("bug on 0 to 4: a neighbour, and from 0 it steps to 1", 28), 0, 2.6))
        self.more(put(mn.VGroup(tex("Q ="), mat(bug_q(4))).arrange(mn.RIGHT), -3, 0.2))
        solved = put(tex(rf"h = ({', '.join(fr(x) for x in h)})", 40, PEACH), 3, 0.2)
        self.more(solved, put(tex(r"\text{first row: } 16 - 15 = 1", 36, MINT), 3, -1.4))
        self.more(put(squares, 0, -2.3))

    def regime(self) -> None:
        (cc, cv), (_, vv) = REGIME_P
        rules = txt(f"calm stays calm {cc}, volatile stays {vv}\ntoday: calm.  Volatile in two days?")
        pm = put(mat(REGIME_P), -3.5, 1.0)
        sums = [rf"{fr(cc)} \cdot {fr(cv)} = {fr(cc * cv)}", rf"{fr(cv)} \cdot {fr(vv)} = {fr(cv * vv)}"]
        (a, b), n = (cc * cv, cv * vv), (cc * cv).numerator + (cv * vv).numerator
        sums.append(rf"{fr(a)} + {fr(b)} = \frac{{{n}}}{{{a.denominator}}} = {fr(a + b)}")
        lines = mn.VGroup(*(tex(t, 36, PEACH if i == 2 else INK) for i, t in enumerate(sums)))
        p2 = put(mat(matmul(REGIME_P, REGIME_P)), -3, -2.4)
        self.swap(put(rules, 0, 2.0))
        self.swap(pm, tex("P =").next_to(pm, mn.LEFT))
        self.say(mn.Succession(*(mn.Write(t) for t in lines.arrange(mn.DOWN))), run_time=4)
        self.cur.add(put(lines, 3, 0.8))
        self.say(mn.Indicate(pm.get_rows()[0], color=PEACH), mn.Indicate(pm.get_columns()[1], color=PEACH))
        box = mn.SurroundingRectangle(p2.get_entries()[1], color=PEACH)
        name = tex("P^2 =").next_to(p2, mn.LEFT)
        self.say(mn.Succession(mn.FadeIn(name, p2), mn.ShowPassingFlash(box)))
        self.cur.add(name, p2)

    def deuce_game(self) -> None:
        p, q = Fraction(3, 5), Fraction(2, 5)
        w, points = deuce(p)
        rules = f"first player two points ahead wins from deuce\nserver wins each point with chance {p}"
        top = put(txt(f"deuce: ahead {p}, behind {q}"), 0, 0.0)
        low = put(txt(f"ahead: win {p}, deuce {q}\nbehind: deuce {p}, lose {q}"), 0, -1.1)
        left = put(mat(i_minus(deuce_q(p))), -2.8, 0)
        sym = mat([["w_D"], ["w_A"], ["w_B"]]).next_to(left, mn.RIGHT, 0.3)
        check = put(tex(r"-\frac{18}{65} + \frac{57}{65} = \frac{39}{65} = \frac35", 36, MINT), 0, -3.2)
        back = fr(2 * p * q)
        passes = tex(rf"{fr(p * p)} + {fr(q * q)} \text{{ end it; }} {back} \text{{ back to deuce}}", 36)
        wait = tex(rf"T = 2 + {back}\,T \Rightarrow T = {fr(points)} \approx {float(points):.1f}", 40, PEACH)
        self.swap(put(txt(rules), 0, 2.3))
        self.more(put(txt("server wins?  expected further points?", 30, PEACH), 0, 1.4))
        self.more(top)
        self.more(low)
        self.swap(left, sym)
        self.say(mn.Indicate(sym, color=PEACH))
        self.more(rhs_of(sym, [[0], [p], [0]]))
        nums = mat([[x] for x in w]).move_to(sym)
        self.more(nums, check, gone=(sym,), hold=0.73)
        self.swap(put(txt("each pass from deuce takes exactly two points", 34), 0, 2.2))
        self.more(put(passes, 0, 1.0))
        self.more(put(wait, 0, -0.3))

    def deck(self) -> None:
        n, red2, red23, first2, first23 = deck_counts()
        reds = (PINK, PINK, GHOST, PINK, GHOST, PINK)
        cards = mn.VGroup(*(mn.Rectangle(width=0.9, height=1.3, color=c, fill_opacity=0.8) for c in reds))
        cards.arrange(mn.RIGHT, buff=0.3).move_to([0, 1.3, 0])
        ask = put(txt("4 red, 2 black, dealt one at a time: Markov?", 28, PEACH), 0, 2.4)
        first = txt(f"{n} orders, {red2} with red 2nd, {red23} of them red 3rd: {red23}/{red2} = 3/5")
        second = txt(f"red 1st and 2nd: {first2} orders, {first23} with red 3rd: {first23}/{first2} = 1/2")
        verdict = put(tex(r"\frac35 \neq \frac12:\ \text{not a Markov chain}", 40, PEACH), 0, -2.0)
        state = r"\text{state: } r \text{ reds, } b \text{ blacks left};\ P(\text{red}) = \frac{r}{r+b}"
        state = put(tex(state, 36, MINT), 0, -0.8)
        box = mn.SurroundingRectangle(cards[1:3], color=PEACH)
        self.swap(cards, ask)
        self.more(box, put(first, 0, -0.3))
        self.say(
            mn.Transform(box, mn.SurroundingRectangle(cards[0:3], color=PEACH)),
            mn.Write(put(second, 0, -1.1)),
        )
        self.cur.add(second)
        self.more(verdict)
        self.more(state, gone=(first, second, verdict))
        self.more(put(txt("put into the state what the future needs", 34, PEACH), 0, -2.3))

    def interview(self) -> None:
        g = put(ant_graph(), 0, 2.1)
        rows = mn.VGroup(*(put(tex(s, 40), 0, 0.55 - 0.9 * i) for i, s in enumerate(EQS)))
        result = put(tex(r"E_2 = 9, \quad E_3 = 10", 44, PEACH), 0, -2.4)
        agree = put(txt("the simulation on all eight corners agrees", 28, MINT), 0, -3.3)
        self.swap(g)
        self.say(
            mn.LaggedStart(*(mn.Indicate(g.nodes[k], color=INK) for k in "321"), lag_ratio=0.6), run_time=3
        )
        self.say(mn.LaggedStart(*(mn.Write(r) for r in rows[::-1]), lag_ratio=0.6), run_time=4)
        self.cur.add(rows)
        self.say(mn.Write(result), mn.FadeIn(agree))
        self.cur.add(result, agree)

    def recap(self) -> None:
        points = ["States: just enough memory, one equation each", "Symmetry lumps states: the cube needs 3"]
        points += ["(I − Q) h = 1 gives hitting times", "n steps: entry (i, j) of P to the n"]
        win, extra = deuce(Fraction(3, 5))
        points += [f"Win by two, server wins a point 3/5:\n{win[0]} to win, {extra} further points"]
        points[-1] += "\n(page: variants, problems; drill: exercises)"
        rows = mn.VGroup(*(txt(s, 32) for s in points), txt("Next, step 39: the long run", 32, GHOST))
        rows.arrange(mn.DOWN, aligned_edge=mn.LEFT)
        self.swap(rows[0])
        for row in rows[1:]:
            self.more(row)
