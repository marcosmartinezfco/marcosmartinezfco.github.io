"""Step 40, Gambler's ruin and martingales: the video for the page here (see `script.md`)."""

import re
from fractions import Fraction
from pathlib import Path

import manim as mn
import numpy as np
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, LessonScene
from voice_track import script_lines

TITLE = "Gambler's ruin and martingales"
START, WALL, FLIPS, SNAPS = 8, 20, 1000, (0, 10, 40, 150, 1000)
HALF = Fraction(1, 2)


def fr(v: Fraction) -> str:
    return rf"\frac{{{v.numerator}}}{{{v.denominator}}}" if v.denominator > 1 else str(v.numerator)


def ruin(p: Fraction, i: int, n: int) -> tuple[Fraction, Fraction]:
    """Chance to reach n before 0 from i, and the mean number of flips, by the martingales."""
    if p == HALF:
        return Fraction(i, n), Fraction(i * (n - i))
    r = (1 - p) / p
    win = (1 - r**i) / (1 - r**n)
    return win, (n * win - i) / (2 * p - 1)


def ruin_chance(p: Fraction, i: int) -> Fraction:
    """Chance of ever being broke from i dollars against an unlimited house."""
    return min(Fraction(1), ((1 - p) / p) ** i)


def inner_solve(n: int = WALL) -> tuple[np.ndarray, np.ndarray]:
    """Win chance and mean flips at every inner amount: the first-step equations, solved together."""
    a = np.eye(n - 1) - (np.eye(n - 1, k=1) + np.eye(n - 1, k=-1)) / 2
    return np.linalg.solve(a, np.eye(n - 1)[-1] / 2), np.linalg.solve(a, np.ones(n - 1))


def spread(flips: int = FLIPS) -> tuple[dict[int, list[float]], float]:
    """The exact distribution of the fortune at the SNAPS, and the sum of P(still playing)."""
    dist = [0.0] * (WALL + 1)
    dist[START], tail, snaps = 1.0, 0.0, {}
    for k in range(flips + 1):
        if k in SNAPS:
            snaps[k] = dist[:]
        tail += sum(dist[1:WALL])
        p = [0.0, *dist[1:WALL], 0.0]
        dist = [
            dist[0] + p[1] / 2,
            *((p[j - 1] + p[j + 1]) / 2 for j in range(1, WALL)),
            dist[WALL] + p[-2] / 2,
        ]
    return snaps, tail


def txt(text: str, size: int = 30, colour: mn.ManimColor = INK) -> mn.Text:
    return mn.Text(text, font_size=size, color=colour)


def tex(tex: str, size: int = 36, colour: mn.ManimColor = INK) -> mn.MathTex:
    return mn.MathTex(tex, color=colour, font_size=size)


COLOURS = {"": INK, "g": GHOST, "p": PEACH, "m": MINT, "l": LAVENDER}
SPEC = re.compile(r"([tmk])(\d+)([gpml]?):(.*)", re.S)


def mk(spec: str | mn.Mobject) -> mn.Mobject:
    """A text ("t30g:words"), maths ("m36p:tex") or checked line ("k32m:words") from its spec."""
    if not isinstance(spec, str):
        return spec
    kind, size, colour, body = SPEC.fullmatch(spec).groups()
    if kind == "t":
        return txt(body, int(size), COLOURS[colour])
    return tex(rf"\text{{{body}}}\ \checkmark" if kind == "k" else body, int(size), COLOURS[colour])


def ruler(lo: int, hi: int, at: int, tags: dict[int, str] | None = None) -> mn.VGroup:
    def x(v: int) -> float:
        return -5.5 + 11 * (v - lo) / (hi - lo)

    out = mn.VGroup(mn.Line([x(lo), 2.3, 0], [x(hi), 2.3, 0], color=GHOST))
    for v, label in (tags or {lo: str(lo), at: str(at), hi: str(hi)}).items():
        out.add(
            txt(label, 24, GHOST).move_to([x(v), 1.8, 0]),
            mn.Line([x(v), 2.2, 0], [x(v), 2.4, 0], color=GHOST),
        )
    return out.add(mn.Dot([x(at), 2.3, 0], color=PEACH))


def histogram(dist: list[float]) -> mn.VGroup:
    out = mn.VGroup()
    for j, d in enumerate(dist):
        h = max(d * 3.0, 0.02)
        bar = mn.Rectangle(width=0.42, height=h, stroke_width=0).set_fill(
            PEACH if j in (0, WALL) else MINT, 0.9
        )
        out.add(bar.move_to([-5.5 + 0.55 * j, -2.2 + h / 2, 0]))
    for j in (0, START, WALL):
        out.add(txt(f"${j}", 22, GHOST).move_to([-5.5 + 0.55 * j, -2.6, 0]))
    return out


class RandomWalksAndRuin(LessonScene):
    def construct(self) -> None:
        self.script, self.said = script_lines(Path(__file__).parent), 0
        self.add(txt(TITLE, 30, GHOST).to_corner(mn.UL))
        self.stuff, self.rul = mn.VGroup(), None
        for name in ("question", "intuition", "derivation", "biased", "demonstration", "answer", "recap"):
            getattr(self, name)()

    def say(self, *animations: mn.Animation, **kw: float) -> None:
        words = len(self.script[self.said].split())
        self.said += 1
        kw.setdefault("hold", 0.9 if words > 34 else 0.4 if words > 22 else 0.0)
        super().say(*animations, **kw)

    def new(self, *specs: str | mn.Mobject, ruler_args: tuple | None = None) -> None:
        group = mn.VGroup(*map(mk, specs)).arrange(mn.DOWN, buff=0.35).move_to([0, -0.5, 0])
        old, self.stuff = self.stuff, group
        extra = []
        if ruler_args:
            gone, self.rul = self.rul, ruler(*ruler_args)
            extra = [mn.Succession(mn.FadeOut(gone, run_time=0.3), mn.FadeIn(self.rul, run_time=0.7))]
        self.say(mn.Succession(mn.FadeOut(old, run_time=0.3), mn.FadeIn(group, run_time=0.7)), *extra)

    def plus(self, *specs: str | mn.Mobject) -> None:
        group = mn.VGroup(*map(mk, specs)).arrange(mn.DOWN, buff=0.3).next_to(self.stuff, mn.DOWN, buff=0.3)
        self.stuff.add(group)
        self.say(mn.FadeIn(group))

    def question(self) -> None:
        self.rul = ruler(0, WALL, START)
        self.add(self.rul)
        self.new("t34p:you hold $8", "t34g:they hold $12")
        self.new(r"m36:P(\text{all } \$20) = \ ?", r"m36:E[\text{flips}] = \ ?")
        self.new("t26g:reported for Qube and HRT (Glassdoor, a prep site)\nthe rules are the course's own")
        self.new(
            "t32:two debts from step 33",
            "t28p:1. a proof for games with no last flip",
            "t28p:2. a fair walk is ahead by 1 with probability 1",
        )

    def intuition(self) -> None:
        self.new(rf"m44:{fr(HALF)} \cdot 9 + {fr(HALF)} \cdot 7 = 8", "t28g:up $1 or down $1, equal chance")
        self.new("t34p:a martingale", r"m40:E[M_{n+1} \mid \text{past}] = M_n")
        self.new(
            "t34:stop at a wall: $0 or $20",
            "t28g:a fair game stopped keeps its mean\n(three conditions, checked next)",
        )
        self.new(
            r"m36:\text{mean fortune at the end} = 8", r"m32:20 \text{ with chance } w, \ 0 \text{ otherwise}"
        )
        self.new(
            r"m36:20\,w = 8",
            rf"m48p:w = {fr(ruin(HALF, START, WALL)[0])}",
            "t26g:your share of the twenty dollars",
        )
        self.new("t32:first: check the three conditions", "t32p:then: the length, a second fair game")

    def derivation(self) -> None:
        self.new("k32m:1. uses only the past")
        self.plus("t30:2. finite expected duration", r"m30:\text{20 heads in a row: chance} \ge 2^{-20}")
        self.new(
            "t26:[ 20 flips ]  [ 20 flips ]  [ 20 flips ]  ...",
            r"m30:\text{each block ends it: chance} \ge 2^{-20}",
        )
        self.plus(r"m30p:\text{blocks needed: mean} \le 2^{20}")
        self.plus(r"m32:\text{mean length} \le 20 \cdot 2^{20}")
        self.plus(r"k32m:3. bounded steps: each flip moves \$1", "k32m:all three hold: w = 2/5 stands")
        self.new(r"m34:h_i = \text{win chance from } i \text{ dollars}")
        self.plus(r"m40p:h_i = \frac{1}{2}\,h_{i-1} + \frac{1}{2}\,h_{i+1}")
        h = inner_solve()[0]
        dots = mn.VGroup(
            *(mn.Dot([-3 + 0.3 * i, -1 + 2 * ([0, *h, 1])[i], 0], color=MINT, radius=0.05) for i in range(21))
        )
        self.new(r"m36:h_{i+1} - h_i = h_i - h_{i-1}", dots)
        marks = mn.VGroup(
            tex(r"h_0 = 0", 28).next_to(dots[0], mn.LEFT),
            tex(r"h_{20} = 1", 28).next_to(dots[20], mn.RIGHT),
            tex(rf"h_8 = {fr(Fraction(h[7]).limit_denominator(100))}", 32, PEACH).next_to(
                dots[8], mn.DOWN, buff=0.5
            ),
        )
        self.stuff.add(marks)
        self.say(mn.FadeIn(marks), mn.Indicate(dots[8], color=PEACH))
        self.plus(r"k30m:19 equations solved by computer: the same line")
        self.new("t28g:S = the fortune", r"m40:(S + X)^2, \quad X = +1 \text{ or } -1")
        self.new(r"m40:= S^2 + 2SX + X^2", "t28g:S is known; X averages 0")
        self.plus(r"m40p:E[(S+X)^2 \mid \text{past}] = S^2 + 1")
        self.new(r"m36:S_n^2 - n \text{ is a martingale}", r"m40p:E[S_T^2 - T] = 8^2 = 64")
        w, length = ruin(HALF, START, WALL)
        self.plus(rf"m32:S_T^2 = 400 \text{{ or }} 0: \ E[S_T^2] = 400 \cdot {fr(w)} = {400 * w}")
        self.plus(rf"m40p:{400 * w} - E[T] = 64 \ \Rightarrow \ E[T] = {length}")
        rect = mn.Rectangle(width=3.6, height=2.4, color=PEACH).set_fill(PEACH, 0.2)
        sides = txt("8 x 12 = 96", 28, PEACH).move_to(rect)
        self.new(r"m40:E[T] = i\,(N - i) = 8 \times 12", mn.VGroup(rect, sides))
        self.new(r"m36:\text{change} = 2SX, \quad |2SX| \le 2N = 40", "t28g:still bounded")
        self.new("t32:stop at the wall or at flip n,\nwhichever comes first", r"m40p:T \wedge n")
        self.plus(r"m40:E[M_{T \wedge n}] = M_0", "t26g:bounded by n: step 33's indicator proof")
        self.new(
            r"m38:n \to \infty: \ M_{T \wedge n} \to M_T",
            "t26g:limit inside the mean:\na standard theorem, used without proof",
        )
        self.new(
            r"m34:|M_{T \wedge n} - M_0| \le c\,T, \quad E[T] < \infty", r"m32:\text{the fortune: } c = 1"
        )
        self.plus(r"m32:S^2 - n: \ c = 40", "t30p:the first debt is paid")

    def biased(self) -> None:
        self.new("t32:heads: up 1, chance p", "t32:tails: down 1, chance q = 1 - p")
        self.plus(r"m40p:r = \frac{q}{p}", r"m36:r^{S}\ \text{is a martingale}")
        self.new(
            r"m34:r^{S} \to r^{S+1} \text{ with chance } p", r"m34:r^{S} \to r^{S-1} \text{ with chance } q"
        )
        self.plus(r"m32p:p\,r^{S+1} + q\,r^{S-1} = r^S\,(p\,r + q/r) = r^S\,(q + p) = r^S")
        self.new(r"m36:r^{S_T} = r^N \text{ with chance } w, \text{ else } 1")
        self.plus("k32m:the three conditions hold again")
        self.plus(r"m30:\text{blocks of } N \text{ flips end it: chance} \ge p^N")
        self.plus(r"m40:w\,r^N + (1 - w) = r^i")
        self.new(
            r"m34:w\,r^N + (1 - w) = r^i", r"m44p:w = \frac{1 - r^i}{1 - r^N}", r"m28g:r \to 1:\ w \to i/N"
        )
        self.new(r"m36:S_n - (p - q)\,n \text{ is a martingale}", "t28g:drift p - q per flip")
        self.plus(r"m40:N\,w - (p - q)\,E[T] = i", "t26g:same checks: bounded steps, finite mean")
        self.plus(r"m40p:E[T] = \frac{N\,w - i}{p - q}")

    def demonstration(self) -> None:
        snaps, tail = spread()
        self.hist = histogram(snaps[0])
        self.cap = txt("after 0 flips", 28, GHOST).move_to([0, 2.0, 0])
        self.rul, old = mn.VGroup(), self.rul
        self.stuff, hold = mn.VGroup(self.hist, self.cap), self.stuff
        self.say(mn.FadeOut(old, hold), mn.FadeIn(self.hist, self.cap))
        for k in SNAPS[1:]:
            d = snaps[k]
            cap = f"after {k} flips" + (f"   at $20: {d[WALL]:.3f}   at $0: {d[0]:.3f}" if k == FLIPS else "")
            self.say(
                mn.Transform(self.hist, histogram(d)),
                mn.Transform(self.cap, txt(cap, 28, GHOST).move_to([0, 2.0, 0])),
            )
        self.new(
            r"m44:E[T] = \sum_{n \ge 0} P(T > n)",
            "t28g:the chance the game is still on, flip by flip",
            ruler_args=(0, WALL, START),
        )
        self.plus(rf"m40p:\sum_{{n < {FLIPS}}} P(T > n) \approx {tail:.1f}")
        self.edge()
        self.window()
        self.house()
        self.ahead()

    def edge(self) -> None:
        p, (w, t), (fw, ft) = Fraction(2, 3), ruin(Fraction(2, 3), 2, 4), ruin(HALF, 2, 4)
        self.new("t32:heads: up 1, chance 2/3", "t32:you hold $2, stop at $0 or $4", ruler_args=(0, 4, 2))
        self.new(r"m40:r = \frac{1}{2}", rf"m40p:w = \frac{{1 - \frac14}}{{1 - \frac1{{16}}}} = {fr(w)}")
        self.plus(
            rf"m36p:E[T] = \frac{{4 \cdot {fr(w)} - 2}}{{{fr(2 * p - 1)}}} = {fr(t)}",
            f"t28g:fair coin: {fw} and {ft}",
        )

    def window(self) -> None:
        self.new("t30:fair coin from 0, walls -5 and +5", ruler_args=(-5, 5, 0))
        self.plus(
            "t28g:shift up 5: start 5, walls 0 and 10",
            rf"m48p:5 \times 5 = {ruin(HALF, 5, 10)[1]}",
            rf"m36p:P(\text{{upper wall}}) = {fr(ruin(HALF, 5, 10)[0])}",
        )
        w, t = ruin(HALF, 3, 10)
        self.new(
            rf"m48p:3 \times 7 = {t}",
            rf"m36:P(\text{{upper wall}}) = {fr(w)}",
            "t28g:shift: start 3, walls 0 and 10",
            ruler_args=(-3, 7, 0),
        )

    def house(self) -> None:
        self.new(
            "t30:you hold $3, the other side is unlimited",
            "t30:heads: chance 3/5",
            r"m36:P(\text{ever broke}) = \ ?",
            ruler_args=(0, 12, 3, {0: "0", 3: "3", 12: "N"}),
        )
        self.new(r"m40:r = \frac{2}{3}", r"m36:P(\text{reach } N \text{ first}) = \frac{1 - r^3}{1 - r^N}")
        self.plus(
            r"m36:r^N \to 0: \text{ escape} \to 1 - r^3",
            rf"m40p:P(\text{{ruin}}) = r^3 = {fr(ruin_chance(Fraction(3, 5), 3))}",
        )
        self.new(
            r"m40:p = \frac{2}{5}: \ r = \frac{3}{2} > 1",
            r"m36:r^N \to \infty, \ \text{escape} \to 0",
            "t32p:ruin has probability 1",
        )

    def ahead(self) -> None:
        self.new(
            "t32:walls at -N and +1, start at 0",
            r"m36:i = N \text{ out of } N + 1",
            ruler_args=(-10, 1, 0, {-10: "-N", 0: "0", 1: "+1"}),
        )
        w, t = ruin(HALF, 10, 11)
        self.plus(rf"m38p:\frac{{N}}{{N+1}}: \ N = 10 \to {fr(w)}", rf"m38:E[T] = 10 \cdot 1 = {t}")
        self.new(
            r"m36:N \to \infty: \ \frac{N}{N+1} \to 1",
            "t26g:never ahead: no likelier than hitting -N first, 1/(N+1) -> 0",
        )
        self.plus("t30p:ahead by 1 at some time, probability 1")
        self.plus("t30m:step 33's promise: paid")
        self.plus("t26g:wait >= game with wall -N: mean >= N for all N")
        self.plus("t28p:so the mean wait is infinite: step 33's claim")
        n4, n6 = ruin(HALF, 4, 8)[1], ruin(HALF, 6, 12)[1]
        self.new(f"t32:the bug on a line: 0 to 4 took {n4}, 0 to 6 took {n6}", ruler_args=(0, 4, 0))
        self.new(r"m36:|S_n| \text{ bounces off } 0", "t28g:walls -n and +n for S", ruler_args=(-4, 4, 0))
        self.new(
            r"m44p:n \times n = n^2", rf"m36:4 \times 4 = {n4}, \quad 6 \times 6 = {n6}", "t30m:pays step 38"
        )

    def answer(self) -> None:
        w, t = ruin(HALF, START, WALL)
        self.new("t30:your fortune: a fair game, stopped at a wall", ruler_args=(0, WALL, START))
        self.plus(rf"m40p:20\,w = 8 \ \Rightarrow \ w = {fr(w)}")
        self.plus(rf"m40p:400 \cdot {fr(w)} - E[T] = 64 \ \Rightarrow \ E[T] = {t}")
        self.plus("t28g:fine print: only the past, finite mean, bounded steps")

    def recap(self) -> None:
        cards = (
            "t28:a martingale: the next value, given the past, averages to now",
            "t28m:only the past, finite mean, bounded steps: stopping keeps the start",
            r"m30p:\text{fair ruin: chance } \frac{i}{N}, \ \text{mean } i(N - i) \text{ flips}",
            r"m30l:\text{biased: } r^S, \ r = \frac{q}{p}, \ w = \frac{1 - r^i}{1 - r^N}",
            r"m30:\text{infinite house: ruin } r^i \text{ if } r < 1, \text{ else probability } 1",
            "t28p:ahead by 1: probability 1, yet the mean wait is infinite",
            "t28g:page: the stock sold at zero. drill: every number",
        )
        group = mn.VGroup(*map(mk, cards)).arrange(mn.DOWN, buff=0.22)
        self.stuff, old = group.move_to([0, -0.3, 0]), self.stuff
        self.rul, ruler_old = None, self.rul
        self.say(mn.FadeOut(old, ruler_old), mn.FadeIn(group[0]))
        for card in group[1:]:
            self.say(mn.FadeIn(card))
