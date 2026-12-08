# Step 41, Price a dice game: the video for the project in this folder (see `script.md`).

import re
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import sqrt
from pathlib import Path
from statistics import NormalDist

import manim as mn
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene
from voice_track import script_lines

TITLE = "Price a dice game"
F = Fraction
HALF, FACES = F(1, 2), range(1, 7)
HALF_WIDTH, TRADES, WALL = HALF, 100, 5


@lru_cache(None)
def best(a: int, b: int, sides: int = 6, cost: int = 0, rerolls: int = 1) -> Fraction:
    # Best expected sum from the pair (a, b): stop, or re-roll one die at a cost.
    value = Fraction(a + b)
    if rerolls:
        for keep in (a, b):
            fresh = sum(best(*sorted((keep, d)), sides, cost, rerolls - 1) for d in range(1, sides + 1))
            value = max(value, fresh / sides - cost)
    return value


def price(sides: int = 6, cost: int = 0, rerolls: int = 1) -> Fraction:
    pairs = [(a, b) for a in range(1, sides + 1) for b in range(1, sides + 1)]
    return sum(best(a, b, sides, cost, rerolls) for a, b in pairs) / sides**2


def tail_sum() -> list[int]:
    # 36 times the chance that the higher of two dice is at least k, for k = 1..6.
    return [36 - (k - 1) ** 2 for k in FACES]


def lower_cells() -> list[int]:
    # Cells of the 6 by 6 grid whose lower die is exactly k.
    return [13 - 2 * k for k in FACES]


def low_part() -> Fraction:
    # E[L], L = max(lower die, 7/2): each layer of the grid counts its cells times its value.
    return sum(max(F(7, 2), k) * c for k, c in zip(FACES, lower_cells(), strict=True)) / 36


def payout_pmf() -> dict[int, Fraction]:
    # Chances of the payout when the lower die is re-rolled at 3 or less.
    pmf: Counter[int] = Counter()
    for a in FACES:
        for b in FACES:
            lo, hi = min(a, b), max(a, b)
            for d in FACES if lo <= 3 else (lo,):
                pmf[hi + d] += F(1, 216 if lo <= 3 else 36)
    return dict(pmf)


def variance(pmf: dict[int, Fraction] | None = None) -> Fraction:
    pmf = pmf or payout_pmf()
    mean = sum(k * p for k, p in pmf.items())
    return sum(k * k * p for k, p in pmf.items()) - mean * mean


def sigma() -> float:
    return sqrt(variance())


def loss_chance(h: Fraction = HALF_WIDTH, n: int = TRADES) -> float:
    return NormalDist().cdf(-float(h) * sqrt(n) / sigma())


def half_width(chance: float = 0.01, n: int = TRADES) -> float:
    return -NormalDist().inv_cdf(chance) * sigma() / sqrt(n)


def walk_exit(steps: int = 100) -> Fraction:
    # Chance that a fair walk from 0 reaches +5 or -5 within `steps` trades.
    spots, hit = {0: F(1)}, F(0)
    for _ in range(steps):
        nxt: Counter[int] = Counter()
        for x, m in spots.items():
            for y in (x - 1, x + 1):
                nxt[y] += m / 2
        hit += nxt.pop(WALL, 0) + nxt.pop(-WALL, 0)
        spots = dict(nxt)
    return hit


def requote(x: int) -> Fraction:
    return sum(best(x, d) for d in FACES) / 6


def informed_loss(h: Fraction) -> Fraction:
    # Mean loss per arrival of someone who sees the first die and trades when it pays.
    return sum(max(abs(requote(x) - price()) - h, Fraction(0)) for x in FACES) / 6


def fr(v: Fraction) -> str:
    return rf"\frac{{{v.numerator}}}{{{v.denominator}}}" if v.denominator > 1 else str(v.numerator)


def txt(text: str, size: int = 30, colour: mn.ManimColor = INK) -> mn.Text:
    return mn.Text(text, font_size=size, color=colour)


COLOURS = {"": INK, "g": GHOST, "p": PEACH, "m": MINT, "l": LAVENDER}
SPEC = re.compile(r"([tmk])(\d+)([gpml]?):(.*)", re.S)


def mk(spec: str | mn.Mobject) -> mn.Mobject:
    # A text ("t30g:words"), maths ("m36p:tex") or checked line ("k32m:words") from its spec.
    if not isinstance(spec, str):
        return spec
    kind, size, colour, body = SPEC.fullmatch(spec).groups()
    if kind == "t":
        return txt(body, int(size), COLOURS[colour])
    body = rf"\text{{{body}}}\ \checkmark" if kind == "k" else body
    return mn.MathTex(body.replace("%", r"\%"), color=COLOURS[colour], font_size=int(size))


def ruler(lo: float, hi: float, marks: dict[float, tuple[str, mn.ManimColor]]) -> mn.VGroup:
    # A number line across the top with a labelled dot at each mark.

    def x(v: float) -> float:
        return -5.5 + 11 * (v - lo) / (hi - lo)

    out = mn.VGroup(mn.Line([x(lo), 2.3, 0], [x(hi), 2.3, 0], color=GHOST))
    for v, (label, colour) in marks.items():
        y = 2.75 if colour == PEACH else 1.85
        out.add(mn.Dot([x(v), 2.3, 0], color=colour), txt(label, 22, colour).move_to([x(v), y, 0]))
    return out


def grid() -> mn.VGroup:
    # The 36 pairs, first die across and second up.
    cell = mn.Square(0.5, color=GHOST, stroke_width=2).set_fill(PLATE, 1)
    return mn.VGroup(*(cell.copy().move_to([0.5 * a - 5.6, 0.5 * b - 1.9, 0]) for a in FACES for b in FACES))


def axes(x_range: list[float], top: float, width: float) -> mn.Axes:
    config = {"color": GHOST, "include_numbers": True, "font_size": 28}
    return mn.Axes(x_range, [0, top, top], width, 3.2, axis_config=config)


def histogram(pmf: dict[int, Fraction], colour: mn.ManimColor, ax: mn.Axes, fill: float) -> mn.VGroup:
    bars = mn.VGroup()
    for k, p in pmf.items():
        low, high = ax.c2p(k, 0), ax.c2p(k, float(p))
        bar = mn.Rectangle(width=0.5, height=high[1] - low[1], stroke_width=3, stroke_color=colour)
        bars.add(bar.set_fill(colour, fill).move_to(low, aligned_edge=mn.DOWN))
    return bars


def bell() -> tuple[mn.Axes, mn.VGroup, mn.VGroup]:
    mean, sd = float(HALF_WIDTH) * TRADES, sigma() * sqrt(TRADES)
    ax = axes([-40, 140, 20], 0.02, 9).shift(mn.DOWN * 0.6)
    curve = ax.plot(lambda v: NormalDist(mean, sd).pdf(v), x_range=[-40, 140], color=INK)
    area = ax.get_area(curve, x_range=(-40, 0), color=PEACH, opacity=0.7)
    marks = (txt(s, 22, PEACH).move_to(ax.c2p(v, 0) + mn.DOWN * 0.7) for v, s in ((0, "0"), (50, "mean 50")))
    return ax, curve, mn.VGroup(area, *marks)


def corner(g: mn.VGroup, k: int) -> mn.SurroundingRectangle:
    return mn.SurroundingRectangle(*(x for i, x in enumerate(g) if i // 6 < k > i % 6), color=PEACH)


def sweep(g: mn.VGroup) -> mn.Succession:
    r = corner(g, 1).set_stroke(opacity=0)
    grow = (mn.Transform(r, corner(g, k), run_time=0.7) for k in range(1, 6))
    return mn.Succession(mn.Wait(1.0), *grow, mn.Wait(0.5), mn.FadeOut(r, run_time=0.5))


STEPS = (
    "t26:step 2: backward induction · rule|t26:steps 10, 13: grid, tail sum · price|"
    "t26:step 20: variance · swing|t26:step 37: central limit theorem · quote|"
    "t26:steps 31, 33: conditioning · requote|t26:step 40: the walk · limit"
)
NAMES = ("cost 1", "8 sides", "2 re-rolls")


class PriceADiceGame(LessonScene):
    def construct(self) -> None:
        self.script, self.said = script_lines(Path(__file__).parent), 0
        self.add(txt(TITLE, 30, GHOST).to_corner(mn.UL))
        self.stuff, self.side, self.extra = mn.VGroup(), 0.0, mn.VGroup()
        for name in ("goal", "price", "swing", "market", "requotes", "result", "rules", "meaning"):
            getattr(self, name)()

    def say(self, *animations: mn.Animation, **kw: float) -> None:
        words, self.said = len(self.script[self.said].split()), self.said + 1
        slow = {18: 0.49, 23: 0.65, 66: 0.92}.get(self.said - 1, 0.0)
        kw.setdefault("hold", slow + (0.9 if words > 34 else 0.4 if words > 22 else 0.0))
        super().say(*animations, **kw)

    def beat(self, spec: str | mn.Mobject, *also: mn.Animation, **kw: float) -> None:
        # One line of script: "|"-separated specs replace the stack; a leading "+" adds to it.
        text = isinstance(spec, str)
        parts = spec.lstrip("+").split("|") if text else [spec]
        group = mn.VGroup(*map(mk, parts)).arrange(mn.DOWN, 0.35, center=text)
        group.scale_to_fit_width(min(group.width, 8 if self.side else 12))
        if text and spec.startswith("+"):
            self.stuff.add(group.next_to(self.stuff, mn.DOWN, 0.3))
            self.say(mn.FadeIn(group), *also, **kw)
        else:
            old, self.stuff = self.stuff, group.move_to([self.side, -0.5, 0]) if text else group
            fade = mn.Succession(mn.FadeOut(old, run_time=0.3), mn.FadeIn(group, run_time=0.7))
            self.say(mn.AnimationGroup(fade, *also), **kw)

    def beats(self, *specs: str) -> None:
        for spec in specs:
            self.beat(spec)

    def goal(self) -> None:
        self.beats(
            "t38p:two dice, paid the sum|t34:2 + 5 = £7|t28g:re-roll one die, once, keep the new value",
            "t38p:what would you pay?|t38:make me a market|t38:now I change a rule",
            "t28:dice games: Jane Street|t28:a market on two dice: Citadel|t26g:no rules reported: ours",
            "t38p:the Block 1 finale|t28g:every tool names its step",
            "t32p:1. a price you can defend|t32p:2. a quote you can survive|t32p:3. a line per change",
            "t34:restate: two dice, the sum, one re-roll of one die",
            "+t34p:guess: a bit more than 7|t28g:check: after the price",
        )

    def price(self) -> None:
        self.beats(
            r"m40:\text{a fresh die is worth } \frac{7}{2}\ \text{(step 2)}|t28g:so a re-rolled die: 3.5",
            "t34:re-roll the lower die|t30:only if it shows 1, 2 or 3|t26g:a die showing v gains 3.5 - v",
            r"m40:E[X] = E[\max(A,B)] + E[L]|m34p:L = \max\big(\min(A,B), \frac{7}{2}\big)",
        )
        cells, self.side = grid(), 2.6
        self.beat("t30:36 equally likely pairs|t26g:first die across, second up", mn.FadeIn(cells))
        self.beat(
            r"m36:P(\max \le k) = \frac{k^2}{36}|t30p:k = 3: 9 cells", mn.Create(c3 := corner(cells, 3))
        )
        top, tot = "+".join(map(str, tail_sum())), sum(tail_sum())
        self.beat(r"m34:P(\max \ge k) = \frac{36-(k-1)^2}{36}", mn.FadeOut(c3))
        flash = sweep(cells)
        self.beat(rf"t30p:corners below: 0, 1, 4, 9, 16, 25|m34p:\frac{{{top}}}{{36}}", flash, run_time=5.5)
        self.beat(rf"m44p:E[\max] = \frac{{{tot}}}{{36}}|m34g:\approx {tot / 36:.2f}")
        lo = [min(i // 6, i % 6) + 1 for i in range(36)]
        labels = mn.VGroup(*(txt(str(v), 20, GHOST).move_to(c) for v, c in zip(lo, cells, strict=True)))
        self.beat(
            rf"m34:\min = k \text{{ on }} 13 - 2k \text{{ cells}}|t30p:{', '.join(map(str, lower_cells()))}",
            mn.FadeIn(labels),
        )
        paint = [
            [c.animate.set_fill(k, 0.5) for v, c in zip(lo, cells, strict=True) if (v <= 3) == (k == MINT)]
            for k in (MINT, PEACH)
        ]
        self.beat(r"t32:lower at most 3: 27 cells|m34m:L = \frac{7}{2}", *paint[0])
        self.beat(r"m36:\frac{4\cdot5 + 5\cdot3 + 6\cdot1}{36} = \frac{41}{36}", *paint[1])
        el, p = fr(low_part()), float(price())
        self.beats(
            rf"m34:E[L] = \frac{{7}}{{2}} \cdot \frac{{27}}{{36}} + \frac{{41}}{{36}} = {el}",
            rf"m34p:E[X] = \frac{{161}}{{36}} + {el} = {fr(price())}|m40g:\approx {p:.2f}",
            f"k30m:all 36 pairs, every option: {price()}",
            f"+k30m:a million games: within 0.01 of {p:.3f}",
        )
        self.cells = mn.VGroup(cells, labels)

    def swing(self) -> None:
        self.beat(
            r"t34:a price is half the answer|m34:\mathrm{Var}(X) = E[X^2] - E[X]^2", mn.FadeOut(self.cells)
        )
        self.side, var, p = 0.0, variance(), float(price())
        self.beat(rf"m38p:\mathrm{{Var}}(X) = {fr(var)} \approx {var:.2f}")
        ax = axes([1, 13, 1], 0.2, 7.5).move_to([-2.5, -0.9, 0])
        plain = {a + b: F(6 - abs(a + b - 7), 36) for a in FACES for b in FACES}
        key = [
            rf"m32p:\text{{payout: }}\sigma \approx \pounds{sigma():.2f}",
            r"m30g:\text{plain dice: Var} = \frac{35}{6} \approx 5.83",
        ]
        key = mn.VGroup(*map(mk, key)).arrange(mn.DOWN, 0.4).move_to([4.2, -0.4, 0])
        self.beat(
            mn.VGroup(ax, histogram(plain, GHOST, ax, 0.25), histogram(payout_pmf(), PEACH, ax, 0.7), key)
        )
        self.beats(
            rf"m34p:+\frac{{89}}{{72}} \approx {p - 7:.2f}|m34m:\text{{var }} {var:.2f} < 5.83",
            f"t34p:re-roll the lower die at 3 or less|t34:price {p:.2f}|t34:swing {sigma():.1f}",
        )

    def market(self) -> None:
        h, m, sd = float(HALF_WIDTH), float(price()), sigma() * sqrt(TRADES)
        self.rul = ruler(2, 12, {m - h: ("bid", MINT), m: ("fair value", PEACH), m + h: ("ask", MINT)})
        self.add(self.rul)
        self.beats(
            "t34:bid: where you buy the game|t34:ask: where you sell it",
            rf"m34:m = {fr(price())}|m34:\text{{bid }} m - h,\ \text{{ask }} m + h|t26g:h: your pay",
            "t32:a stranger, no information|t32:sells at your bid, buys at your ask|t28g:equal chance",
            r"m32:\text{buy at bid: payout} - (m - h) = h + (\text{payout} - m)",
            r"+m32:\text{sell at ask: } (m + h) - \text{payout} = h + (m - \text{payout})",
            r"m36:h \pm \text{distance}|t28g:sign independent of payout|m32:\text{mean 0, var }\sigma^2",
            r"m36:\text{mean} = n\,h|m36:\text{sd} = \sigma\sqrt{n}|t26g:means and variances add (step 20)",
            r"m34:\text{net profit} \approx \text{normal}|t26g:central limit theorem, step 37|t26g:not exact",
        )
        ax, curve, area = bell()
        sdx = rf"\sigma \times 10 = {sigma():.4f} \times 10 = {sd:.2f}"
        self.beat(
            rf"m32:h = \frac12,\ n = 100|m32:\text{{mean}} = 50|m32:\text{{sd}} = {sdx}", mn.FadeOut(self.rul)
        )
        self.stuff.move_to([0, 2.4, 0])
        self.add(ax, curve)
        phi = mk(rf"m32p:\Phi(-{h * TRADES / sd:.4f}) = {loss_chance():.4f}").move_to([3.5, 0.3, 0])
        self.say(mn.FadeIn(area), mn.FadeIn(phi))
        self.extra = mn.VGroup(ax, curve, area, phi)
        odds = rf"m36p:P(\text{{loss}}) \approx {loss_chance():.1%}|k28m:20 000 sessions: within 0.5 points"
        self.beat(odds, mn.FadeOut(self.extra))
        self.beats(
            r"m44:h = \frac{z\,\sigma}{\sqrt{n}}|t28g:one loss in a hundred",
            r"m36:z = 1.645\ (5%)|m36p:z = 2.326\ (1%)|t26g:step 19's table, upper tail",
            rf"m44p:h = \frac{{2.326 \times {sigma():.4f}}}{{10}} = {half_width():.3f}",
            "t34p:the spread pays for the noise|t34:not for being right",
        )

    def requotes(self) -> None:
        marks = {float(requote(x)): (str(x), MINT) for x in FACES} | {float(price()): ("m", PEACH)}
        self.rul = ruler(6.5, 10.5, marks)
        up, down = requote(6) - price(), price() - requote(1)
        self.beat(r"m36:E[X \mid \text{first die} = x]|t26g:dots: first die, step 31", mn.FadeIn(self.rul))
        self.beats(
            rf"m36p:6 + \frac{{17}}{{4}} = {fr(requote(6))}|t26g:the other die: step 2's two-roll game, 17/4",
            r"m36:\frac{7}{2} + \frac{7}{2} = 7|t26g:a one is always re-rolled",
            rf"m32:{r',\ '.join(fr(requote(x)) for x in FACES)}|t26g:one value for each first die",
            rf"m34p:\text{{average}} = {fr(price())}|t30:a fair game: same quote on average|t26g:step 33",
            rf"m34:6:\ +{fr(up)} \approx +{up:.2f}|m34:1:\ -{fr(down)} \approx -{down:.2f}",
        )

    def result(self) -> None:
        row = [rf"m34:\text{{h = {n}: }}{fr(informed_loss(F(n)))}" for n in ("1/2", "1", "3/2")]
        edge = requote(6) - price()
        self.beat(
            "t32p:an informed trader sees the die|t30:trades if requote is over h away", mn.FadeOut(self.rul)
        )
        self.beats(
            row[0] + "|t26g:expected loss per informed arrival",
            "+" + "|".join(row[1:]),
            rf"m36p:h \ge {fr(edge)} \approx {edge:.2f}|t30:no one profits|t26g:vs {half_width():.3f}",
        )
        self.rul = ruler(-WALL, WALL, {-WALL: ("-5", GHOST), 0: ("0", PEACH), WALL: ("+5", GHOST)})
        self.add(self.rul)
        self.beats(
            "t32:position limit 5 each way|t30g:a symmetric random walk (step 40)",
            rf"m36p:5 \times 5 = {WALL**2}\ \text{{trades}}|m34:P(+5\ \text{{first}}) = \frac12",
        )
        self.beat(rf"m44p:P(\text{{limit in 100}}) = {walk_exit():.4f}|t30:99 in 100", mn.FadeOut(self.rul))

    def rules(self) -> None:
        self.beat(
            "t38p:one input at a time|t32:1. each re-roll costs 1|t32:2. eight sides|t32:3. two re-rolls"
        )
        for head, kw in (
            (r"m36:\frac{7}{2} - 1 = \frac{5}{2}|t32:re-roll a 1 or a 2 only", {"cost": 1}),
            (r"m36:\text{fresh die} = \frac{9}{2}|t32:re-roll the lower at 4 or less", {"sides": 8}),
        ):
            self.beat(rf"{head}|m36p:{fr(price(**kw))} \approx {float(price(**kw)):.2f}")
        two = price(rerolls=2)
        self.prices = [price(cost=1), price(sides=8), two]
        self.beats(
            "t32:work backwards (step 2)|t30:after a re-roll: one-re-roll game|t26g:known for every pair",
            "t30:re-roll now: average over the new face|t30:of the one-re-roll game on (kept, new)|"
            "t26g:each pair: larger of its sum and that",
            rf"m44p:{fr(two)} \approx {two:.2f}|m34g:\text{{against}}\ {price():.2f}",
            "|".join(rf"k32m:{p}" for p in self.prices) + "|t26g:one function, every pair listed",
        )

    def meaning(self) -> None:
        self.beats(
            "t34:ask what they want first|t34:restate the rules|t34p:price and swing together",
            "t34:a market: fair value, width|t34:and what trade would change it",
            rf"m40p:\pounds{price():.2f} \pm 0.5|t30:100 trades: £23 noise|t30:a loss {loss_chance():.1%}",
            "t34:someone sees a die: quote wider|t34:after a reveal: requote",
            "|".join(rf"m38p:\text{{{n}: }}{fr(p)}" for n, p in zip(NAMES, self.prices, strict=True)),
            STEPS,
            "t32:next: the first mock|t28g:chapters 7, 8 return there|t28g:then market making",
        )
