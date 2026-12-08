"""Step 2, Work backwards from the end of the game: the video for the page here (see `script.md`)."""

from fractions import Fraction

import manim as mn
import numpy as np
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, LessonScene

FACES = range(1, 7)
SIM_ROLLS, SIM_SEED = 10_000, 2
UNIT, BAR_X0, DIE_X, P_X, COL_X = 0.42, -3.1, -6.4, -4.75, 0.0
TOP_Y, ROW_DY = 2.0, 0.72
SIDE = mn.RIGHT * 4.0
CHAPTERS = ("Expected value", "Two rolls", "Three rolls", "Backward induction")
AXIS = {"color": GHOST, "include_tip": False}
Y_AXIS = {"numbers_to_include": range(1, 7), "font_size": 22}
FILL = {"stroke_width": 0, "fill_opacity": 0.85}
PIPS = {1: (4,), 2: (0, 8), 3: (0, 4, 8), 4: (0, 2, 6, 8), 5: (0, 2, 4, 6, 8), 6: (0, 2, 3, 5, 6, 8)}
RULE = (r"\text{value} = \max\big(", r"\text{stop now}", r",\;", r"\text{carry on}", r"\big)")
VALUES = (3.5, 4.25, 14 / 3)
ORDER = ("1st roll", "2nd roll", "last roll")
GAINS = ("+0.75", "+0.42")
LABELS = ((2, "value", PEACH), (4, "probability", MINT))
USES = ("dice and card games", "options exercised early", "when to exit a trade")


def value(rolls: int, faces: int = 6) -> Fraction:
    """V_k: the game's worth with `rolls` left; keep a roll only if it beats a fresh try."""
    v = Fraction(faces + 1, 2)
    for _ in range(rolls - 1):
        v = sum(max(Fraction(x), v) for x in range(1, faces + 1)) / faces
    return v


def worth(rolls: int) -> list[Fraction]:
    """Each first face's worth when played well: the larger of the face and a fresh try."""
    fresh = value(rolls - 1)
    return [max(Fraction(x), fresh) for x in FACES]


def running_average(rolls: int = SIM_ROLLS, seed: int = SIM_SEED) -> np.ndarray:
    faces = np.random.default_rng(seed).integers(1, 7, rolls)
    return np.cumsum(faces) / np.arange(1, rolls + 1)


def dec(v: Fraction | float) -> str:
    return f"{float(v):g}"


def mx(*tex: str, size: int = 34, colour: object = INK) -> mn.MathTex:
    return mn.MathTex(*tex, font_size=size, color=colour)


def tx(text: str, size: int = 28, colour: object = INK) -> mn.Text:
    return mn.Text(text, font_size=size, color=colour)


def row_y(r: float) -> float:
    return TOP_Y - ROW_DY * r


def bar_x(v: float) -> float:
    return BAR_X0 + UNIT * v


def die(n: int) -> mn.VGroup:
    body = mn.RoundedRectangle(corner_radius=0.08, width=0.5, height=0.5, color=INK, stroke_width=2)
    """A die face; pips sit on a 3 x 3 grid numbered 0-8 row by row."""
    pips = [mn.Dot([0.13 * (k % 3 - 1), 0.13 * (1 - k // 3), 0], radius=0.04, color=INK) for k in PIPS[n]]
    return mn.VGroup(body, *pips)


def bar(span: tuple[float, float], r: int, colour: object) -> mn.Rectangle:
    lo, hi = span
    shape = mn.Rectangle(width=UNIT * (hi - lo), height=0.42, fill_color=colour, **FILL)
    return shape.move_to([(bar_x(lo) + bar_x(hi)) / 2, row_y(r), 0])


def sum_over_six(values: list[Fraction]) -> mn.MathTex:
    """E = 1/6 ( v1 + v2 + ... ), one substring per value so each can fly in from its row."""
    parts = [r"E = \tfrac16 \big(", *(rf"{'+' * (i > 0)} {dec(v)}" for i, v in enumerate(values)), r"\big)"]
    total = mx(*parts, size=40)
    return total.scale_to_fit_width(min(total.width, 5.2)).move_to(SIDE)


class BackwardInduction(LessonScene):
    def construct(self) -> None:
        self.panel = mn.VGroup()
        self.tag: mn.Mobject | None = None
        self.question()
        self.expected_value()
        self.two_rolls()
        self.three_rolls()
        self.answers()
        self.recap()

    def morph(self, tex: str, extra: tuple[mn.Animation, ...] = (), last: bool = False) -> None:
        """One step of the sum per line: matching glyphs glide, the rest fade in or out."""
        eq = mx(tex, size=40, colour=PEACH if last else INK).move_to(SIDE)
        self.say(mn.TransformMatchingShapes(self.panel, eq), *extra, run_time=1.6)
        self.panel = eq

    def fly(self, cells: list[mn.Mobject], values: list[Fraction]) -> None:
        total = sum_over_six(values)
        flights = [mn.TransformFromCopy(c, t) for c, t in zip(cells, total[1:-1], strict=True)]
        brackets = mn.FadeIn(total[0], total[-1])
        self.say(mn.FadeOut(self.panel), brackets, mn.LaggedStart(*flights, lag_ratio=0.2), run_time=2.5)
        self.panel = total

    def chapter(self, n: int) -> mn.Animation:
        new = tx(f"{n} · {CHAPTERS[n - 1]}", 20, GHOST).to_corner(mn.UL, buff=0.35)
        anim = mn.FadeIn(new, shift=mn.DOWN * 0.2) if self.tag is None else mn.FadeTransform(self.tag, new)
        self.tag = new
        return anim

    def question(self) -> None:
        cube = die(5).scale(2.4).shift(mn.UP * 0.6 + mn.LEFT * 1.5)
        price = mx(r"\pounds\,?", size=96, colour=PEACH).next_to(cube, mn.RIGHT, 1.2)
        spin = mn.Succession(mn.FadeIn(cube, scale=0.5), mn.Rotate(cube, angle=mn.TAU))
        again = die(2).scale(1.4).set_opacity(0.4).next_to(cube, mn.DOWN, 0.9)
        arrow = mn.CurvedArrow(cube.get_left() + mn.LEFT * 0.1, again.get_left(), angle=mn.PI / 2, color=MINT)
        tag = tx("re-roll?", 24, MINT).next_to(arrow, mn.LEFT, 0.15)
        reroll = mn.Succession(mn.Create(arrow), mn.FadeIn(again, tag))
        self.say(spin, reroll, mn.FadeIn(price, scale=1.4), run_time=4, hold=0.6)
        game = mn.VGroup(cube, price, again, arrow, tag)
        items = [tx(f"{i}   {c}", 30, INK) for i, c in enumerate(CHAPTERS, start=1)]
        index = mn.VGroup(*items).arrange(mn.DOWN, buff=0.35, aligned_edge=mn.LEFT).move_to(mn.RIGHT * 3.2)
        shrink = game.animate.scale(0.6).move_to(mn.LEFT * 3.5)
        self.say(shrink, mn.LaggedStart(*(mn.FadeIn(i, shift=mn.RIGHT * 0.3) for i in items), lag_ratio=0.25))
        title = mx(r"E[X]", size=72, colour=PEACH)
        self.say(mn.FadeOut(game, index), mn.Write(title), self.chapter(1), run_time=2)
        self.panel = title

    def expected_value(self) -> None:
        self.dice = [die(n).move_to([DIE_X, row_y(r), 0]) for r, n in enumerate(FACES)]
        small = mx(r"E[X]", size=44, colour=PEACH).move_to(SIDE)
        dice_in = mn.LaggedStart(*(mn.FadeIn(d, shift=mn.RIGHT * 0.3) for d in self.dice), lag_ratio=0.15)
        self.say(mn.Transform(self.panel, small), dice_in, run_time=2)
        eq = mx(r"E[X] =", r"\sum_x", r"x", r"\cdot", r"P(X = x)", size=44)
        eq[0].set_color(PEACH)
        eq[2].set_color(PEACH)
        eq[4].set_color(MINT)
        tags = [tx(t, 22, c).next_to(eq[i], mn.DOWN, 0.5) for i, t, c in LABELS]
        formula = mn.VGroup(eq, *tags).move_to(SIDE)
        self.say(mn.ReplacementTransform(self.panel, eq[0]), mn.Write(eq[1:]), mn.FadeIn(*tags), run_time=2)
        self.panel = formula
        rows = [mx(str(x), r"\times", r"\tfrac16", "=", rf"\tfrac{{{x}}}{{6}}") for x in FACES]
        for r, row in enumerate(rows):
            row[0].set_color(PEACH)
            row[2].set_color(MINT)
            row.move_to([P_X, row_y(r), 0])
        self.bars = [bar((0, x), r, PEACH) for r, x in enumerate(FACES)]
        probs = mn.LaggedStart(*(mn.TransformFromCopy(eq[4], row[2]) for row in rows), lag_ratio=0.15)
        faces = mn.LaggedStart(*(mn.FadeIn(row[:2]) for row in rows), lag_ratio=0.15)
        grow = mn.LaggedStart(*(mn.GrowFromEdge(b, mn.LEFT) for b in self.bars), lag_ratio=0.15)
        self.say(probs, faces, grow, run_time=3)
        self.say(mn.LaggedStart(*(mn.Write(row[3:]) for row in rows), lag_ratio=0.3), run_time=3.5)
        total = mx(r"E[X] =", *(rf"{'+' * (x > 1)} \tfrac{{{x}}}{{6}}" for x in FACES), size=40)
        total.scale_to_fit_width(min(total.width, 5.2)).move_to(SIDE)
        flights = [mn.TransformFromCopy(row[4], t) for row, t in zip(rows, total[1:], strict=True)]
        flights = mn.LaggedStart(*flights, lag_ratio=0.15)
        self.say(mn.FadeOut(self.panel), mn.FadeIn(total[0]), flights, run_time=2)
        self.panel = total
        self.mean = self.mean_line(Fraction(7, 2))
        self.morph(r"E[X] = \frac{1+2+3+4+5+6}{6}")
        self.morph(r"E[X] = \frac{21}{6} = 3.5", extra=(mn.FadeOut(*rows), mn.Create(self.mean)), last=True)
        self.simulate()

    def mean_line(self, v: Fraction) -> mn.VGroup:
        line = mn.DashedLine([bar_x(v), row_y(-0.6), 0], [bar_x(v), row_y(5.6), 0], color=MINT)
        return mn.VGroup(line, mx(dec(round(float(v), 2)), size=30, colour=MINT).next_to(line, mn.UP, 0.1))

    def simulate(self) -> None:
        axes = mn.Axes([0, 4, 1], [1, 6, 1], 5.0, 3.4, axis_config=AXIS, y_axis_config=Y_AXIS)
        axes.move_to(SIDE + mn.DOWN * 0.3)
        labels = [tx(f"{10**k:,}", 18, GHOST).move_to(axes.c2p(k, 1) + mn.DOWN * 0.35) for k in range(5)]
        avg = running_average()
        n = np.unique(np.geomspace(1, SIM_ROLLS, 400).astype(int))
        curve = axes.plot_line_graph(np.log10(n), avg[n - 1], add_vertex_dots=False, line_color=LAVENDER)
        target = mn.DashedLine(axes.c2p(0, 3.5), axes.c2p(4, 3.5), color=MINT)
        title = tx("average of n simulated rolls → E[X] = 3.5", 22, GHOST).next_to(axes, mn.UP, 0.2)
        frame = mn.FadeIn(axes, *labels, title, target)
        self.say(mn.FadeOut(self.panel), frame, mn.Create(curve), run_time=3.5, hold=0.5)
        self.panel = mn.VGroup(axes, curve, target, title, *labels)

    def lift(self, rolls: int) -> mn.VGroup:
        """The growth of each low bar up to a fresh try's worth: the gain from rolling again."""
        fresh, before = value(rolls - 1), worth(rolls - 1) if rolls > 2 else [Fraction(x) for x in FACES]
        return mn.VGroup(*(bar((b, fresh), r, LAVENDER) for r, b in enumerate(before) if b < fresh))

    def worth_cells(self, rolls: int) -> list[mn.MathTex]:
        fresh = value(rolls - 1)
        cells = [mx(dec(w), colour=LAVENDER if w == fresh else INK) for w in worth(rolls)]
        return [c.move_to([COL_X, row_y(r), 0]) for r, c in enumerate(cells)]

    def choice(self) -> tuple[mn.VGroup, mn.MathTex]:
        rolled = die(2).scale(1.6).move_to(SIDE + mn.LEFT * 1.8)
        ends = [SIDE + mn.RIGHT * 1.0 + mn.UP * 0.9, SIDE + mn.RIGHT * 1.0 + mn.DOWN * 0.9]
        start = rolled.get_right()
        arrows = [mn.Arrow(start, ends[i], color=c, buff=0.3) for i, c in enumerate((PEACH, MINT))]
        names = (("keep", PEACH, mn.UP), ("re-roll", MINT, mn.DOWN))
        tags = [tx(t, 22, c).next_to(arrows[i].get_center(), d, 0.25) for i, (t, c, d) in enumerate(names)]
        kept = mx("2", size=44, colour=PEACH).next_to(ends[0], mn.RIGHT, 0.1)
        unknown = mx("?", size=44, colour=MINT).next_to(ends[1], mn.RIGHT, 0.1)
        return mn.VGroup(rolled, *arrows, *tags, kept, unknown), unknown

    def outcomes(self) -> None:
        """All 36 ways two rolls go, then each row squeezed into its average: the worth column."""
        top = mn.VGroup(*(die(n).scale(0.8) for n in FACES)).arrange(buff=0.4).move_to([3.7, row_y(-1), 0])

        def paid(x: int, y: int) -> mn.MathTex:
            cell = mx(str(y if x < 4 else x), size=30, colour=MINT if x < 4 else PEACH)
            return cell.move_to([top[y - 1].get_x(), row_y(x - 1), 0])

        rows = [mn.VGroup(*(paid(x, y) for y in FACES)) for x in FACES]
        lit = mn.Indicate(mn.VGroup(*self.dice), color=PEACH, scale_factor=1.1)
        self.say(mn.LaggedStart(*(mn.FadeIn(d, shift=mn.DOWN * 0.3) for d in top), lag_ratio=0.1), lit)
        kept = [c for row in rows[3:] for c in row]
        self.say(mn.LaggedStart(*map(mn.FadeIn, kept), lag_ratio=0.04), run_time=2)
        fall = [mn.TransformFromCopy(top[c], cell) for row in rows[:3] for c, cell in enumerate(row)]
        self.say(mn.LaggedStart(*fall, lag_ratio=0.04), run_time=2.5)
        self.head = tx("worth", 22, GHOST).move_to([COL_X, row_y(-1), 0])
        self.gains, self.cells = self.lift(2), self.worth_cells(2)
        ups = [mx(f"+{dec(3.5 - x)}", size=24, colour=LAVENDER) for x in (1, 2, 3)]
        self.ups = mn.VGroup(*(u.next_to(self.cells[r], mn.RIGHT, 0.2) for r, u in enumerate(ups)))
        squeeze = [mn.ReplacementTransform(mn.VGroup(self.tags[r], rows[r]), self.cells[r]) for r in range(6)]
        grow = [mn.GrowFromEdge(g, mn.LEFT) for g in self.gains]
        self.say(mn.FadeIn(self.head), *squeeze[:3], *grow, mn.FadeIn(self.ups), run_time=2.5)
        lit = [mn.Indicate(b, color=PEACH) for b in self.bars[3:]]
        self.say(*squeeze[3:], mn.FadeOut(top), *lit, run_time=2)

    def two_rolls(self) -> None:
        picture, unknown = self.choice()
        self.say(mn.FadeOut(self.panel), mn.FadeIn(picture), self.chapter(2), run_time=1.5)
        self.panel = picture
        fresh = mx("3.5", size=44, colour=MINT).move_to(unknown, aligned_edge=mn.LEFT)
        self.say(mn.Transform(unknown, fresh), mn.Indicate(self.mean, color=MINT))
        kinds = [("re-roll", MINT) if x < 4 else ("keep", PEACH) for x in FACES]
        self.tags = [tx(t, 20, c).move_to([COL_X, row_y(r), 0]) for r, (t, c) in enumerate(kinds)]
        dim = [b.animate.set_fill(GHOST, 0.5) for b in self.bars[:3]]
        tags_in = mn.LaggedStart(*map(mn.FadeIn, self.tags), lag_ratio=0.15)
        self.say(mn.FadeOut(self.panel), *dim, tags_in, run_time=2)
        self.panel = mn.VGroup()
        self.outcomes()
        self.fly(self.cells, worth(2))
        self.morph(r"E = \frac{3 \cdot 3.5 + 4 + 5 + 6}{6}")
        self.morph(r"E = \frac{10.5 + 15}{6}")
        self.morph(r"E = \frac{25.5}{6} = 4.25", last=True)
        up = mn.Transform(self.mean, self.mean_line(Fraction(17, 4)))
        self.say(up, mn.Indicate(self.panel, color=PEACH))
        self.say(mn.Indicate(self.gains, color=LAVENDER), mn.Indicate(self.ups, color=LAVENDER), hold=0.6)
        self.say(mn.Circumscribe(mn.VGroup(self.gains, self.ups), color=LAVENDER), run_time=2)

    def three_rolls(self) -> None:
        self.say(mn.Indicate(self.mean, color=MINT), mn.Indicate(self.panel, color=MINT), self.chapter(3))
        tag = tx("re-roll", 20, MINT).next_to(self.cells[3], mn.RIGHT, 0.2)
        kept = [mn.Indicate(b, color=PEACH) for b in self.bars[4:]]
        self.say(*kept, self.bars[3].animate.set_fill(GHOST, 0.5), mn.FadeIn(tag))
        gains, cells = self.lift(3), self.worth_cells(3)
        swap = [mn.Transform(a, b) for a, b in zip(self.cells, cells, strict=True)]
        grow = [mn.GrowFromEdge(g, mn.LEFT) for g in gains]
        self.say(*grow, *swap, mn.FadeOut(self.ups, tag), run_time=2, hold=0.3)
        self.gains.add(*gains)
        self.fly(self.cells, worth(3))
        self.morph(r"E = \frac{4 \cdot 4.25 + 5 + 6}{6}")
        self.morph(r"E = \frac{17 + 11}{6}")
        up = mn.Transform(self.mean, self.mean_line(Fraction(14, 3)))
        self.morph(r"E = \frac{28}{6} \approx 4.67", extra=(up,), last=True)
        self.ladder()
        self.timeline()
        vk = mx(r"V_k = \tfrac16 \sum_{x=1}^{6} \max\big(", "x", r",\;", r"V_{k-1}", r"\big)", size=48)
        stop = mn.BraceLabel(vk[1], r"\text{stop now}", mn.DOWN, font_size=34).set_color(PEACH)
        carry = mn.BraceLabel(vk[3], r"\text{carry on}", mn.UP, font_size=34).set_color(MINT)
        group = mn.VGroup(vk, stop, carry).move_to(SIDE)
        self.say(mn.FadeOut(self.panel), mn.FadeIn(group, shift=mn.UP * 0.2))
        rule = mx(*RULE, size=36)
        rule[1].set_color(PEACH)
        rule[3].set_color(MINT)
        self.say(mn.TransformMatchingShapes(group, rule.move_to(SIDE)), run_time=2)
        uses = [tx(t, 22, GHOST) for t in USES]
        mn.VGroup(*uses).arrange(mn.DOWN, buff=0.25).next_to(rule, mn.DOWN, 0.7)
        fade = mn.LaggedStart(*(mn.FadeIn(u, shift=mn.UP * 0.2) for u in uses), lag_ratio=0.4)
        self.say(fade, run_time=2.5)
        self.panel = mn.VGroup(rule, *uses)

    def ladder(self) -> None:
        vals = VALUES
        bars = [mn.Rectangle(width=0.9, height=v * 0.6, fill_color=PEACH, **FILL) for v in vals]
        cols = mn.VGroup(*bars).arrange(buff=0.9, aligned_edge=mn.DOWN).move_to(SIDE + mn.DOWN * 0.2)
        tops = [mx(f"{v:.3g}", size=30).next_to(cols[i], mn.UP, 0.15) for i, v in enumerate(vals)]
        labels = ("1 roll", "2 rolls", "3 rolls")
        names = [tx(n, 20, GHOST).next_to(cols[i], mn.DOWN, 0.2) for i, n in enumerate(labels)]
        adds = [mx(a, size=24, colour=LAVENDER).next_to(tops[i + 1], mn.UP, 0.1) for i, a in enumerate(GAINS)]
        rise = mn.LaggedStart(*(mn.GrowFromEdge(c, mn.DOWN) for c in cols), lag_ratio=0.3)
        self.say(mn.FadeOut(self.panel), rise, mn.FadeIn(*tops, *names, *adds), run_time=2.5, hold=0.5)
        self.panel = mn.VGroup(cols, *tops, *names, *adds)

    def timeline(self) -> None:
        """The ladder's values flip onto a time-ordered timeline: the one-roll game is the last roll."""
        xs = [SIDE[0] + d for d in (-1.9, 0.0, 1.9)]
        tops = list(self.panel[1:4])  # 3.5, 4.25, 4.67 over the 1-, 2- and 3-roll columns
        vals = [mx(f"{v:.3g}", colour=MINT).move_to([xs[i], 0.6, 0]) for i, v in enumerate(VALUES[::-1])]
        names = [tx(n, 22).move_to([xs[i], 1.6, 0]) for i, n in enumerate(ORDER)]
        flip = mn.LaggedStart(*map(mn.ReplacementTransform, tops, vals[::-1], strict=True), lag_ratio=0.6)
        rest = mn.VGroup(*(m for m in self.panel if all(m is not t for t in tops)))
        self.say(mn.FadeOut(rest), flip, mn.FadeIn(*names), self.chapter(4), run_time=3)
        ks = [tx(f"{3 - i} left", 20, GHOST).next_to(n, mn.DOWN, 0.12) for i, n in enumerate(names)]
        self.say(
            mn.FadeIn(ks[2]), mn.Circumscribe(mn.VGroup(names[2], ks[2], vals[2]), color=MINT), run_time=2
        )
        self.say(mn.FadeIn(ks[1]), mn.FadeIn(ks[0]), mn.Indicate(mn.VGroup(*vals), color=MINT), run_time=2)
        play = mn.Arrow([1.3, 2.3, 0], [6.7, 2.3, 0], color=GHOST, buff=0)
        low = [v.get_bottom() + mn.DOWN * 0.15 for v in vals]
        uses = [mn.CurvedArrow(low[i + 1], low[i], angle=-mn.PI / 2, color=MINT) for i in (1, 0)]
        solve = mn.Arrow([6.7, -0.9, 0], [1.3, -0.9, 0], color=PEACH, buff=0)
        name = tx("backward induction", 26, PEACH).next_to(solve, mn.DOWN, 0.15)
        fill = mn.LaggedStart(mn.GrowArrow(play), *map(mn.Create, uses), mn.GrowArrow(solve), lag_ratio=0.8)
        self.say(fill, mn.Write(name), run_time=4)
        tags = [mx(f"V_{3 - i} = {v.get_tex_string()}", colour=MINT).move_to(v) for i, v in enumerate(vals)]
        self.say(*(mn.TransformMatchingShapes(a, b) for a, b in zip(vals, tags, strict=True)), run_time=2)
        self.panel = mn.VGroup(*names, play, *tags, *uses, solve, name, *ks)

    def answers(self) -> None:
        table = mn.VGroup(*self.dice, *self.bars, *self.cells, self.gains, self.mean, self.head)
        two = mx(r"2 \text{ rolls: keep} \ge 4", r"\;\to\; 4.25", size=40)
        rule = r"3 \text{ rolls: keep} \ge 5, \text{ then} \ge 4"
        three = mx(rule, r"\;\to\; \tfrac{14}{3} \approx 4.67", size=40)
        for eq in (two, three):
            eq[1].set_color(PEACH)
        mn.VGroup(two, three).arrange(mn.DOWN, buff=0.6)
        self.say(mn.FadeOut(table, self.panel), mn.FadeIn(two, shift=mn.UP * 0.2), hold=0.5)
        self.say(mn.FadeIn(three, shift=mn.UP * 0.2), hold=0.5)
        self.panel = mn.VGroup(two, three)

    def recap(self) -> None:
        ev = mx(r"E\big[\text{best decision}\big]", size=48, colour=PEACH).shift(mn.UP * 2)
        rule = mx(*RULE, size=44)
        rule[1].set_color(PEACH)
        rule[3].set_color(MINT)
        chain = mx(r"V_1 = 3.5 \;\to\; V_2 = 4.25 \;\to\; V_3 \approx 4.67", size=40, colour=MINT)
        chain.shift(mn.DOWN * 1.6)
        self.say(mn.FadeOut(self.panel), mn.Write(ev))
        self.say(mn.Write(rule))
        self.say(mn.Circumscribe(rule[3], color=MINT), mn.Write(chain), run_time=3)
        more = tx("on the page: a 20-sided die · the pirates", 24, GHOST).to_edge(mn.DOWN, buff=0.6)
        self.say(mn.FadeIn(more, shift=mn.UP * 0.2), hold=0.3)
