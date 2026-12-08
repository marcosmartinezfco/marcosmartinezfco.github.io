"""Step 39, Stationary distributions: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from math import gcd
from pathlib import Path

import manim as mn
import numpy as np
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene
from voice_track import script_lines

SEED, SIZE, SQ, DAYS, STEPS = 2026, 8, 0.55, 600, 400_000
WINDOW = 46  # a 36-day stretch of the seeded run where the volatile days are separated
PATH = ((0, 0), (1, 2), (3, 3), (2, 1), (0, 0))  # a knight's walk out and back, 4 moves
KNIGHT = ((1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1))
KING = tuple((a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0))
CALM = ((Fraction(9, 10), Fraction(1, 10)), (Fraction(3, 10), Fraction(7, 10)))  # rows: from calm, volatile
FIVE = {0: (1,), 1: (0, 2), 2: (2, 3), 3: (4,), 4: (3,)}  # equal chances among the successors
CLASSES = ((0, 1), (2,), (3, 4))  # communicating classes of FIVE, checked in the test
KINDS = ("transient", "transient", "closed, recurrent")
KNIGHT_BOXES = 2 * (SIZE - 1) * (SIZE - 2)  # 7 x 6 boxes of each shape
KING_EDGES = (SIZE * (SIZE - 1), SIZE * (SIZE - 1), 2 * (SIZE - 1) ** 2)  # horizontal, vertical, diagonal
LONG = {i for i, line in enumerate(script_lines(Path(__file__).parent), 1) if len(line.split()) > 30}
CUBE = {v: [v ^ (1 << k) for k in range(3)] for v in range(8)}
FI, FO, W, UP, DOWN, LEFT, RIGHT = mn.FadeIn, mn.FadeOut, mn.Write, mn.UP, mn.DOWN, mn.LEFT, 3.6


def moves(piece: tuple) -> dict:
    ok = range(SIZE)
    return {(r, c): [(r + a, c + b) for a, b in piece if r + a in ok and c + b in ok] for r in ok for c in ok}


def edges(graph: dict) -> int:
    return sum(len(v) for v in graph.values()) // 2


def two_state_pi() -> tuple[Fraction, Fraction]:
    calm = CALM[1][0] / (CALM[0][1] + CALM[1][0])
    return calm, 1 - calm


def volatile_days(start: int) -> np.ndarray:
    state, out = start, []
    for u in np.random.default_rng(SEED).random(DAYS):
        out.append(state)
        state = int(u < CALM[state][1])
    return np.array(out)


def volatile_return() -> tuple[int, Fraction]:
    wait = int(1 / CALM[0][1])
    return wait, 1 + CALM[1][0] * wait


def inventory_pi() -> list[Fraction]:
    pi = [Fraction(1, 2**k) for k in range(5)]
    return [x / sum(pi) for x in pi]


def period(graph: dict, start: object) -> tuple[list[int], int]:
    here, back, g = {start}, [], 0
    for n in range(1, 25):
        here = {t for u in here for t in graph[u]}
        if start in here:
            back.append(n)
            g = gcd(g, n)
    return back, g


def knight_run() -> tuple[int, float]:
    graph, pos, visits = moves(KNIGHT), (0, 0), 0
    for u in np.random.default_rng(SEED).random(STEPS):
        pos = graph[pos][int(u * len(graph[pos]))]
        visits += pos == (0, 0)
    return visits, STEPS / visits


def fr(a: int, b: int) -> str:
    return rf"\frac{{{a}}}{{{b}}}"


def cell(r: int, c: int) -> np.ndarray:
    return np.array([-3.4 + (c - 3.5) * SQ, -0.3 + (r - 3.5) * SQ, 0])


def tx(s: str, size: int = 30, color: object = INK, x: float = 0, y: float = 0) -> mn.Text:
    return mn.Text(s, font_size=size, color=color).move_to([x, y, 0])


def mx(s: str, size: int = 36, color: object = INK, x: float = 0, y: float = 0) -> mn.MathTex:
    return mn.MathTex(s, font_size=size, color=color).move_to([x, y, 0])


def board(shade: bool = False) -> mn.VGroup:
    squares = mn.VGroup(*(mn.Square(SQ, stroke_width=1, stroke_color=PLATE) for _ in range(SIZE**2)))
    for i, sq in enumerate(squares):
        dark = sum(divmod(i, SIZE)) % 2 == 0
        sq.move_to(cell(*divmod(i, SIZE))).set_fill(PLATE, 0.8 if shade and dark else 0)
    return squares


def node(label: str, x: float, y: float, radius: float = 0.5, size: int = 26) -> mn.VGroup:
    ring = mn.Circle(radius, stroke_color=INK, stroke_width=3).set_fill(mn.BLACK, 1).move_to([x, y, 0])
    return mn.VGroup(ring, tx(label, size, INK, x, y))


def link(a: mn.Mobject, b: mn.Mobject, label: str, dy: float) -> mn.VGroup:
    s, e = (a.get_right(), b.get_left()) if a.get_x() < b.get_x() else (a.get_left(), b.get_right())
    arrow = mn.Arrow(s + UP * dy, e + UP * dy, buff=0.05, color=GHOST, stroke_width=4, tip_length=0.2)
    return mn.VGroup(arrow, mx(label, 28, GHOST).next_to(arrow, UP if dy > 0 else DOWN, 0.05))


def group(*items: mn.Mobject) -> mn.VGroup:
    return mn.VGroup(*items)


def tint(dark: bool, k: int) -> tuple:
    return (PEACH, 0.4) if dark == (k % 2 == 0) else (PLATE, 0.8 if dark else 0)


def cube_drawing() -> tuple[dict, mn.VGroup]:
    at = {w: (-4.2 + 2 * (w & 1) + 0.9 * (w >> 2), -1.1 + 2 * (w >> 1 & 1) + 0.8 * (w >> 2)) for w in CUBE}
    wires = {(a, b): mn.Line([*at[a], 0], [*at[b], 0], color=GHOST) for a in CUBE for b in CUBE[a] if a < b}
    return wires, group(*(node(str(len(CUBE[w])), *at[w], 0.28, 24) for w in CUBE))


class Stationary(LessonScene):
    said = 0

    def say(self, *animations: mn.Animation, hold: float = 0.0, **kwargs: float) -> None:
        self.said += 1  # lines over 30 words may run past their estimated slot: give them 0.4 s
        super().say(*animations, hold=hold + 0.4 * (self.said in LONG), **kwargs)

    def construct(self) -> None:
        self.title = tx("Stationary distributions", 30, GHOST).to_corner(mn.UL)
        self.add(self.title)
        for part in (self.question, self.market, self.balance, self.graph, self.inventory, self.cube):
            part()
        for part in (self.classes_demo, self.knight, self.other_pieces, self.period_demo):
            part()
        self.back_to_the_question()
        self.recap()

    def wipe(self, keep: tuple = ()) -> mn.FadeOut:
        return FO(*[m for m in self.mobjects if m is not self.title and m not in keep])

    def question(self) -> None:
        self.board, self.piece = board(), mn.Dot(cell(0, 0), radius=0.17, color=PEACH)
        ask = tx("A knight walks at random.\nAverage moves to be back\nin its corner?", 36, INK, 3.4, 0.6)
        self.say(FI(self.board, self.piece), W(ask), run_time=2)
        arrows = [mn.Arrow(cell(0, 0), cell(*rc), buff=0.12, color=MINT) for rc in ((1, 2), (2, 1))]
        halves = [mx(r"\frac12", 26, MINT).next_to(a.get_end(), mn.UR, 0.05) for a in arrows]
        self.say(FI(*arrows, *halves))
        plan = group(tx("63 equations?", 34, GHOST), tx("1  share of time in the corner", 30, PEACH))
        plan.add(tx("2  share → return time", 30, PEACH)).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        self.say(FO(ask), FI(plan.move_to([3.4, 0.6, 0])))

    def market(self) -> None:
        calm, vol = node("calm", -4.6, 0.8, 0.6, 20), node("volatile", -1.4, 0.8, 0.6, 20)
        stays = [tx(f"stays {float(CALM[i][i])}", 24, GHOST, x) for i, x in ((0, -4.6), (1, -1.4))]
        chain = group(calm, vol, *stays)
        cross = group(link(calm, vol, "0.1", 0.2), link(vol, calm, "0.3", -0.2))
        self.say(self.wipe(), FI(chain))
        self.say(FI(cross))
        self.keep, self.nodes = (self.title, chain, cross), (calm, vol)
        axes = mn.Axes([0, DAYS, 200], [0, 1, 0.25], 5.6, 3.0, axis_config={"include_ticks": False})
        axes.set_color(GHOST).move_to([3.7, 0.5, 0])
        curves, shares = group(), [np.cumsum(volatile_days(s)) / np.arange(1, DAYS + 1) for s in (0, 1)]
        for share, colour in zip(shares, (MINT, LAVENDER), strict=True):
            pts = [axes.c2p(d + 1, s) for d, s in enumerate(share) if d % 3 == 0]
            curves.add(mn.VMobject(color=colour).set_points_as_corners(pts))
        key = group(tx("start calm", 22, MINT), tx("start volatile", 22, LAVENDER))
        key.arrange(DOWN, aligned_edge=LEFT).next_to(axes, DOWN, 0.2)
        name = tx("share of volatile days", 22, GHOST, 3.7, 2.4)
        self.say(FI(axes, key, name), mn.Create(curves), run_time=4, hold=1.0)
        line = mn.DashedLine(axes.c2p(0, 0.25), axes.c2p(DAYS, 0.25), color=PEACH)
        end = " and ".join(f"{s[-1]:.3f}" for s in shares)
        quarter = mx(fr(1, 4), 30, PEACH).next_to(line, LEFT, 0.1)
        last = tx(f"day {DAYS}: {end}", 24, PEACH, 3.7, -2.4)
        self.say(mn.Create(line), FI(quarter, last))
        dep = tx("days depend on each other:\nstep 36's law does not apply", 26, GHOST, -3.0, -1.4)
        self.say(FI(dep))
        fact = tx("every state reaches every other\n→ the shares settle", 26, PEACH, -3.0, -2.5)
        pi_def = mx(r"\pi=(\pi_{\text{calm}},\pi_{\text{vol}})", 34, INK, 3.4, 1.7)
        self.say(FO(axes, curves, key, name, line, quarter, last), FI(fact), W(pi_def))

    def balance(self) -> None:
        pc, pv = two_state_pi()
        settled = tx("settled: a step changes nothing", 24, GHOST, 3.4, 1)
        self.say(FI(settled), W(mx(r"\pi P=\pi", 44, PEACH, 3.4, -0.2)))
        one = mx(r"\pi_c=0.9\,\pi_c+0.3\,\pi_v", 36, INK, 3.4, -2)
        self.say(W(one))
        two = mx(r"0.1\,\pi_c=0.3\,\pi_v", 36, PEACH, 3.4, -2)
        self.say(mn.ReplacementTransform(one, two))
        out = [fr(*pc.as_integer_ratio()), fr(*pv.as_integer_ratio())]
        result = mx(rf"\pi=\left({out[0]},{out[1]}\right)", 38, PEACH, 3.4, -2)
        fill = [
            n[0].copy().set_fill(PEACH, float(p) * 0.6) for n, p in zip(self.nodes, (pc, pv), strict=True)
        ]
        glow = [f.set_stroke(width=0) for f in fill]
        self.keep += tuple(glow)
        self.say(mn.ReplacementTransform(two, result), *(FI(g) for g in glow))
        sq = mn.Square(0.17, stroke_width=1, stroke_color=PLATE)
        days = volatile_days(0)[WINDOW : WINDOW + 36]
        strip = group(*(sq.copy().set_fill(PEACH, 0.9 * d) for d in days)).arrange(buff=0)
        visits = tx("n days: about n × ¼ volatile", 28, PEACH, 3.4, 0.8)
        self.say(self.wipe(self.keep), FI(strip.move_to([3.4, 1.7, 0]), visits))
        gap = mx(r"\text{gap}\approx\frac{n}{n/4}=4", 38, PEACH, 3.4, -0.2)
        ret = mx(r"\text{return time to }i=\frac1{\pi_i}", 38, INK, 3.4, -1.4)
        self.say(W(gap), W(ret))
        wait, total = volatile_return()
        self.say(self.wipe(self.keep), FI(tx("0.7: volatile again, 1 day\n0.3: in calm", 28, INK, 3.4, 1.2)))
        self.say(FI(tx(f"calm → volatile: 0.1 a day\ngeometric wait: {wait} days", 28, MINT, 3.4, -0.2)))
        self.say(W(mx(rf"1+0.3\cdot {wait}={int(total)}=\frac1{{1/4}}", 40, PEACH, 3.4, -1.6)))

    def graph(self) -> None:
        pair = [node("i", -2.5, 1.5), node("j", 2.5, 1.5)]
        heavy = tx("π P = π for 64 squares: heavy", 34, GHOST, 0, 1.6)
        guess = tx("guess π, check pairs", 34, PEACH, 0, 0.4)
        self.say(self.wipe(), FI(heavy, guess))
        arrows = group(link(pair[0], pair[1], r"p_{ij}", 0.2), link(pair[1], pair[0], r"p_{ji}", -0.2))
        self.say(self.wipe(), FI(*pair, arrows), W(mx(r"\pi_i\,p_{ij}=\pi_j\,p_{ji}", 44, PEACH, 0, -0.2)))
        self.say(W(mx(r"\sum_i\pi_i\,p_{ij}=\pi_j\sum_i p_{ji}", 38, INK, 0, -1.3)))
        self.say(W(mx(r"=\pi_j\ \Rightarrow\ \pi P=\pi", 38, PEACH, 0, -2.3)))

    def inventory(self) -> None:
        xs = [-4 + 2 * k for k in range(5)]
        boxes = group(*(node(str(k), x, 1.5, 0.4) for k, x in enumerate(xs)))
        steps = group(*(link(boxes[k], boxes[k + 1], "1/3", 0.15) for k in range(4)))
        steps.add(*(link(boxes[k + 1], boxes[k], "2/3", -0.15) for k in range(4)))
        self.say(self.wipe(), FI(boxes, steps))
        eq = mx(r"\pi_k\cdot\frac13=\pi_{k+1}\cdot\frac23", 40, PEACH, 0, -0.1)
        self.say(W(eq))
        shares = inventory_pi()
        bars = group(
            *(mn.Rectangle(width=0.8, height=1.8 * float(s / shares[0]), stroke_width=0) for s in shares)
        )
        rel = group(*(mx(fr(1, 2**k) if k else "1", 30, INK, x, -2.7) for k, x in enumerate(xs)))
        for bar, x in zip(bars.set_fill(PEACH, 0.8), xs, strict=True):
            bar.move_to([x, -2.2, 0], aligned_edge=DOWN)
        self.say(FO(eq), FI(bars, rel))
        final = [mx(fr(*s.as_integer_ratio()), 32, PEACH, x, -2.7) for s, x in zip(shares, xs, strict=True)]
        self.say(*(mn.ReplacementTransform(a, b) for a, b in zip(rel, final, strict=True)))

    def cube(self) -> None:
        wires, dots = cube_drawing()
        rule = mx(r"p_{vw}=\frac1{\deg v}", 36, INK, 4.2, 1.5)
        word = tx("degree = edges at the dot", 26, GHOST, 4.2, 0.5)
        self.say(self.wipe(), FI(*wires.values(), dots, rule, word))
        pi_v = mx(r"\pi_v=\frac{\deg v}{2E}", 40, PEACH, 4.2, -0.4)
        two_e = tx(f"E = {edges(CUBE)}, 2E = {2 * edges(CUBE)}", 28, MINT, 4.2, -1.25)
        self.say(W(pi_v), FI(two_e))
        bal = mx(r"\pi_v p_{vw}=\frac{\deg v}{2E}\frac1{\deg v}=\frac1{2E}=\pi_w p_{wv}", 34, INK, 0, -2.2)
        self.say(W(bal), wires[0, 1].animate.set_stroke(PEACH, 8))
        self.say(W(mx(r"\text{return time to }v=\frac{2E}{\deg v}", 34, PEACH, 0, -3.3)))

    def classes_demo(self) -> None:
        ns = [node(str(k), x, 0.8, 0.4) for k, x in enumerate((-5.2, -2.6, 0, 2.6, 5.2))]
        words = tx("communicate: each reaches the other", 30, PEACH, 0, -0.8)
        one = lambda t: fr(1, len(t)) if len(t) > 1 else "1"  # noqa: E731
        h = 0.15
        wires = [link(ns[a], ns[b], one(t), h if b > a else -h) for a, t in FIVE.items() for b in t if a != b]
        self.say(self.wipe(), FI(*ns, *wires[:2], words))
        self.say(FO(words), FI(*wires[2:], mx(r"\text{stay }\frac12", 26, GHOST, 0, 2.3)))
        boxes, names, kinds = group(), group(), group()
        for members, colour, kind in zip(CLASSES, (MINT, LAVENDER, PEACH), KINDS, strict=True):
            box = mn.SurroundingRectangle(group(*(ns[k] for k in members)), color=colour, buff=0.55)
            boxes.add(box)
            names.add(mx("\\{" + ",".join(map(str, members)) + "\\}", 30, colour).next_to(box, DOWN, 0.2))
            kinds.add(tx(kind, 24, GHOST).next_to(names[-1], DOWN, 0.2))
        self.say(mn.Create(boxes), FI(names))
        self.say(FI(kinds))
        self.say(W(mx(r"\pi_3=\pi_4=\frac12,\ \text{the rest }0", 36, PEACH, 0, -2.8)))
        self.say(FI(tx("one class: irreducible", 32, MINT, 0, -3.5)))

    def knight(self) -> None:
        self.board, graph = board(), moves(KNIGHT)
        area = mn.Rectangle(width=3 * SQ, height=2 * SQ, color=MINT, stroke_width=6)
        area.move_to((cell(3, 2) + cell(4, 4)) / 2)
        how = tx("a move is 2 + 1 squares:\nit fits one 2×3 or 3×2 box", 28, MINT, RIGHT, 1.5)
        self.say(self.wipe(), FI(self.board, area, how))
        arrow = [mn.Arrow(cell(a, 2), cell(b, 4), buff=0.1, color=PEACH) for a, b in ((3, 4), (4, 3))]
        two = tx("2 moves in every box", 28, PEACH, RIGHT, 0.5)
        self.say(FI(*arrow, two))
        half, e = KNIGHT_BOXES // 2, edges(graph)
        count = mx(rf"{SIZE - 1}\cdot{SIZE - 2}={half},\ \ 2\cdot {half}={2 * half}", 36, INK, RIGHT, -0.5)
        self.say(FO(*arrow, area, two), W(count))
        deg = {k: len(v) for k, v in graph.items()}
        tot, d = sum(deg.values()), deg[0, 0]
        sums = mx(rf"{2 * half}\cdot2={e}\ \text{{edges}},\ \ \sum\deg={tot}", 34, PEACH, RIGHT, -1.6)
        self.say(W(sums))
        nums = [tx(str(n), 20, PEACH if rc == (0, 0) else GHOST, *cell(*rc)[:2]) for rc, n in deg.items()]
        self.say(FI(*nums))
        corner = mx(rf"\pi={fr(d, tot)},\ \ {fr(tot, d)}={tot // d}", 38, PEACH, RIGHT, -2.7)
        self.say(FI(corner), mn.Indicate(self.board[0], color=PEACH, scale_factor=1.5))
        visits, gap = knight_run()
        out = group(tx(f"{STEPS:,} moves: {visits} visits"), tx(f"average gap {gap:.1f}", 34, PEACH))
        self.say(FO(how, count, sums, corner, *nums), FI(out.arrange(DOWN).move_to([RIGHT, 0.3, 0])))

    def other_pieces(self) -> None:
        (h, v, d), m = KING_EDGES, SIZE - 1
        tot = 2 * edges(moves(KING))
        sums = rf"{h}+{v}+{d}={h + v + d},\ \sum\deg={tot}"
        rows = [rf"{SIZE}\cdot{m}={h}\ \text{{horizontal}}", rf"{SIZE}\cdot{m}={v}\ \text{{vertical}}"]
        rows += [rf"2\cdot{m * m}={d}\ \text{{diagonal}}", sums, rf"{fr(tot, 3)}={tot // 3}"]
        items = group(*(mx(r, 36) for r in rows)).arrange(DOWN, buff=0.3)
        self.say(self.wipe(), FI(*items[:2]))
        self.say(FI(*items[2:]))
        wires, dots = cube_drawing()
        n, deg = len(CUBE), len(CUBE[0])
        eq = mx(rf"{edges(CUBE)}\ \text{{edges}},\ \sum\deg={n * deg}", 36, INK, 3.4, 1.2)
        share = mx(rf"\pi={fr(deg, n * deg)}={fr(1, n)},\ \ \text{{mean return}}={n}", 38, PEACH, 3.4, -0.2)
        self.say(FO(items), FI(*wires.values(), dots, eq, share))

    def period_demo(self) -> None:
        self.board, dot = board(shade=True), mn.Dot(cell(0, 0), radius=0.17, color=PEACH)
        back, g = period(moves(KNIGHT), (0, 0))
        shown = ", ".join(map(str, back[:3]))
        note = tx(f"returns take {shown}, … moves\ngcd = {g}: period {g}", 30, PEACH, RIGHT, 1.2)
        self.say(self.wipe(), FI(self.board, dot, note))
        dark = [s for i, s in enumerate(self.board) if sum(divmod(i, SIZE)) % 2 == 0]
        b = self.board
        hops = [
            mn.AnimationGroup(
                dot.animate.move_to(cell(*p)), *(s.animate.set_fill(*tint(s in dark, k)) for s in b)
            )
            for k, p in enumerate(PATH)
        ]
        words = tx("after n moves: one colour only;\nno settling: needs aperiodic", 28, INK, RIGHT, -0.5)
        self.say(mn.Succession(*hops), FI(words), run_time=3)
        self.say(FI(tx(f"time share: still π\naverage gap {knight_run()[1]:.1f}", 30, MINT, RIGHT, -2.0)))

    def back_to_the_question(self) -> None:
        graph, self.board = moves(KNIGHT), board()
        d, tot = len(graph[0, 0]), 2 * edges(graph)
        mark = mn.Square(SQ, color=PEACH, stroke_width=6).move_to(cell(0, 0))
        self.say(self.wipe(), FI(self.board, mark), W(tx("time ∝ degree", 40, PEACH, RIGHT, 1.5)))
        self.say(W(mx(rf"{KNIGHT_BOXES}\cdot2={tot // 2},\ \ \sum\deg={tot}", 36, INK, RIGHT, 0.4)))
        self.say(W(mx(rf"{fr(d, tot)}\to{fr(tot, d)}", 40, PEACH, RIGHT, -0.7)))
        self.say(
            W(tx(f"{tot // d} moves", 48, PEACH, RIGHT, -1.9)),
            FI(tx("period 2, same share", 26, GHOST, RIGHT, -2.8)),
        )

    def recap(self) -> None:
        rows = [
            mx(r"\pi P=\pi:\ \text{share of time},\ \text{return time }\frac1{\pi_i}"),
            mx(r"\text{detailed balance: }\pi_i\,p_{ij}=\pi_j\,p_{ji}"),
            mx(r"\pi_v=\frac{\deg v}{2E}:\ \text{knight }168,\ \text{king }140\ \text{(mean)}"),
            tx("a period: no settling, same shares · transient: no share", 28),
            tx("Page: die mod 6, urns · chapter drill: more practice", 28, PEACH),
        ]
        column = group(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, -0.2, 0])
        self.say(self.wipe(), FI(rows[0]))
        for row in column[1:]:
            self.say(FI(row))
