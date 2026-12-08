"""Step 36, The law of large numbers: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from functools import cache
from math import atan, pi, sqrt

import manim as mn
import numpy as np
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PINK, LessonScene

RUN, FLIPS = 4, 10_000  # the seed of the one run shown, and its length
SIZES = (100, 10_000, 1_000_000)
SIMS = ((1, "1 draw"), (10, "10 draws"), (1000, "1,000 draws"))
REF_LABELS = {0: "0", 0.5: r"\frac12"}
LOG_TICKS = ((1, "10"), (2, "100"), (3, "1,000"), (4, "10,000"))


def count_sd(n: int) -> float:
    # The standard deviation of the heads among n flips: variance n times 1/4.
    return sqrt(n * 0.25)


def fraction_sd(n: int) -> float:
    return count_sd(n) / n


def diluted_fraction() -> Fraction:
    # Ten heads, then 990 flips averaging 495 heads, over 1,000 flips.
    return Fraction(10 + 990 // 2, 1000)


def sample_size(eps: float = 0.01, delta: float = 0.05) -> float:
    # Chebyshev with the largest flip variance, 1/4.
    return 0.25 / (eps**2 * delta)


def dart_sd(n: int) -> float:
    p = pi / 4
    return 4 * sqrt(p * (1 - p) / n)


def volatility_days(relative: float = 0.05) -> float:
    # Relative error sqrt(2/n) of the average of squared normal returns, solved for n.
    return 2 / relative**2


def cauchy_pdf(x: float) -> float:
    return 1 / (pi * (1 + x * x))


def cauchy_within_one() -> float:
    # The area under the density from -1 to 1.
    return 2 / pi * atan(1)


@cache
def coin_run() -> tuple[np.ndarray, np.ndarray]:
    # n over a log grid, with the heads minus n/2 and the fraction of heads, from one seeded run.
    heads = np.random.default_rng(RUN).integers(0, 2, FLIPS).cumsum()
    n = np.unique(np.geomspace(10, FLIPS, 150).astype(int))
    return n, heads[n - 1] - n / 2


def cauchy(shape: int | tuple[int, int], seed: int) -> np.ndarray:
    return np.tan(pi * (np.random.default_rng(seed).random(shape) - 0.5))


@cache
def cauchy_running() -> tuple[np.ndarray, np.ndarray]:
    n = np.unique(np.geomspace(10, FLIPS, 400).astype(int))
    return n, (cauchy(FLIPS, 12).cumsum() / np.arange(1, FLIPS + 1))[n - 1]


@cache
def cauchy_share(n: int, trials: int = 4000) -> float:
    return float((np.abs(cauchy((trials, n), 11).mean(axis=1)) < 1).mean())


def txt(s: str, y: float, color: mn.ManimColor = INK, x: float = 0.0, size: int = 30) -> mn.Text:
    return mn.Text(s, font_size=size, color=color).move_to([x, y, 0])


def tex(s: str, y: float, color: mn.ManimColor = INK, x: float = 0.0, size: int = 34) -> mn.MathTex:
    return mn.MathTex(s, font_size=size, color=color).move_to([x, y, 0])


def rect_flash(target: mn.Mobject) -> mn.Animation:
    return mn.ShowPassingFlash(mn.SurroundingRectangle(target, color=PEACH, buff=0.1), time_width=1.0)


def log_axes(x: float, y_range: list[float], height: float = 3.2, ref: float | None = None) -> mn.Axes:
    # Axes over log10 n from 1 to 4 with the ticks labelled, centred at (x, 0.2).
    cfg = {"color": GHOST, "stroke_width": 2, "include_ticks": False}
    ax = mn.Axes([1, 4, 1], y_range, 5.6, height, tips=False, axis_config=cfg).move_to([x, 0.2, 0])
    for k, label in LOG_TICKS:
        ax.add(mn.Text(label, font_size=18, color=GHOST).next_to(ax.c2p(k, y_range[0]), mn.DOWN, 0.12))
    if ref is not None:
        ax.add(mn.DashedLine(ax.c2p(1, ref), ax.c2p(4, ref), color=GHOST))
        ax.add(mn.MathTex(REF_LABELS[ref], font_size=32, color=GHOST).next_to(ax.c2p(1, ref), mn.LEFT, 0.1))
    return ax


def density_axes(x: float, y: float, half: int, length: float, height: float) -> tuple[mn.Axes, mn.VMobject]:
    cfg = {"color": GHOST, "include_ticks": False}
    ax = mn.Axes([-half, half, 2], [0, 0.35, 0.1], length, height, tips=False, axis_config=cfg).move_to(
        [x, y, 0]
    )
    return ax, ax.plot(cauchy_pdf, x_range=[-half, half], color=PEACH)


def curve(ax: mn.Axes, xs: np.ndarray, ys: np.ndarray, color: mn.ManimColor) -> mn.VMobject:
    pts = [ax.c2p(np.log10(a), b) for a, b in zip(xs, ys, strict=True)]
    return mn.VMobject(color=color, stroke_width=3).set_points_as_corners(pts)


def table_row(y: float, label: str, cells: list[str], color: mn.ManimColor) -> mn.VGroup:
    return mn.VGroup(
        txt(label, y, color, -4.6, 26),
        *(txt(c, y, color, x) for c, x in zip(cells, (-0.8, 2.4, 5.6), strict=True)),
    )


class LawOfLargeNumbers(LessonScene):
    def construct(self) -> None:
        self.title = mn.Text("The law of large numbers", font_size=30, color=GHOST).to_corner(mn.UL)
        self.add(self.title)
        names = "question count_fraction streak law speed sizing cauchy_tail cauchy_average"
        for name in f"{names} volatility answer recap".split():
            getattr(self, name)()

    def wipe(self, seconds: float = 0.4) -> mn.Animation:
        rest = [m for m in self.mobjects if m is not self.title]
        return mn.FadeOut(*rest, run_time=seconds) if rest else mn.Wait(seconds)

    def show(self, *mobs: mn.Mobject, clear: bool = False, **kw: float) -> None:
        # One line: fade the mobjects in, after clearing the screen when `clear`.
        self.say(mn.Succession(self.wipe(), mn.FadeIn(*mobs)) if clear else mn.FadeIn(*mobs), **kw)

    def question(self) -> None:
        self.show(txt("count of heads  →  n/2 ?", 2.6, LAVENDER))
        self.show(txt("fraction of heads  →  1/2 ?", 1.7, MINT))
        self.show(txt("step 20's tools + one new law", 0.5, GHOST))
        n, gap = coin_run()
        left, right = log_axes(-3.6, [-80, 80], ref=0), log_axes(3.6, [0.2, 0.8], ref=0.5)
        self.show(left, right, clear=True)
        self.show(txt("heads − n/2", 2.4, LAVENDER, -3.6, 24), txt("fraction of heads", 2.4, MINT, 3.6, 24))
        self.say(
            mn.Create(curve(left, n, gap, LAVENDER)),
            mn.Create(curve(right, n, 0.5 + gap / n, MINT)),
            run_time=5,
        )
        self.show(txt("spread  →  settling  →  speed  →  failure", -2.7, PEACH, size=26))

    def count_fraction(self) -> None:
        flip = tex(r"X=1\ \text{(heads) or } 0\ \text{(tails)},\quad E[X]=\frac12", 2.6)
        self.show(flip, clear=True)
        var = tex(r"E[X^2]=\frac12,\quad \operatorname{Var}(X)=\frac12-\frac14=\frac14", 1.6, PEACH)
        self.show(var)
        count = tex(r"S=\text{count of heads},\quad \operatorname{Var}(S)=\frac n4", 2.6)
        self.say(mn.FadeOut(flip, var), mn.FadeIn(count))
        sd = tex(r"\operatorname{sd}(S)=\frac{\sqrt n}{2}", 1.6, LAVENDER)
        head = table_row(0.7, "flips n", ["100", "10,000", "1,000,000"], GHOST)
        counts = table_row(-0.2, "count sd", [f"{count_sd(n):g}" for n in SIZES], LAVENDER)
        self.say(mn.FadeIn(sd, head), mn.LaggedStart(*map(mn.FadeIn, counts)))
        ratio = tex(r"F=\frac Sn:\quad \operatorname{sd}(F)=\frac{\operatorname{sd}(S)}{n}", 2.6)
        self.say(mn.FadeOut(count, sd), mn.FadeIn(ratio))
        self.show(tex(r"\operatorname{sd}(F)=\frac{\sqrt n/2}{n}=\frac{1}{2\sqrt n}", 1.6, MINT))
        fracs = table_row(-1.1, "fraction sd", [f"{fraction_sd(n):g}" for n in SIZES], MINT)
        self.say(mn.LaggedStart(*map(mn.FadeIn, fracs)))
        note = txt("100 × the flips:  count gap × 10,  fraction gap ÷ 10", -2.2, PEACH)
        self.say(mn.FadeIn(note), rect_flash(mn.VGroup(*counts[2:], *fracs[2:])))
        self.say(
            mn.FadeOut(note),
            mn.FadeIn(txt("the count drifts   ·   the fraction converges to 1/2", -2.2, PEACH)),
        )

    def streak(self) -> None:
        heads = mn.VGroup(
            *(mn.Circle(0.28, color=PEACH).add(mn.Text("H", font_size=22, color=PEACH)) for _ in range(10))
        )
        heads.arrange(mn.RIGHT, buff=0.15).move_to([0, 1.6, 0])
        due = txt("tails is due?   no:  P(heads) = 1/2", 0.2)
        self.show(heads, due, clear=True)
        bar = mn.Rectangle(width=10, height=0.5, stroke_width=0).set_fill(MINT, 0.6).move_to([0, -0.9, 0])
        sliver = mn.Rectangle(width=0.1, height=0.5, stroke_width=0).set_fill(PEACH, 1).align_to(bar, mn.UL)
        lab = txt("10 heads, then 990 more flips", -1.6, GHOST, size=26)
        self.say(mn.FadeOut(due), mn.FadeIn(bar, sliver, lab))
        self.show(
            tex(rf"10+495=505,\qquad \frac{{505}}{{1000}}={float(diluted_fraction()):.3f}", -2.3, PEACH)
        )
        self.say(
            mn.FadeOut(lab),
            mn.FadeIn(tex(r"505-500=5\ \text{above } n/2", -1.7, LAVENDER)),
            rect_flash(sliver),
        )

    def law(self) -> None:
        draws = tex(r"X_1,\dots,X_n\ \text{independent: average }\mu,\ \text{variance }\sigma^2", 2.6)
        self.show(draws, clear=True)
        avg = tex(r"\bar X=\frac{X_1+\dots+X_n}{n},\qquad E[\bar X]=\mu", 1.5)
        self.show(avg)
        var = tex(r"\operatorname{Var}(\bar X)=\frac{n\sigma^2}{n^2}=\frac{\sigma^2}{n}", 0.4, MINT)
        self.show(var)
        cheb = tex(r"P(k\text{ sd's away})\le\frac{1}{k^2}", 1.5, LAVENDER)
        self.say(mn.FadeOut(draws, avg), var.animate.move_to([0, 2.6, 0]), mn.FadeIn(cheb))
        self.show(
            tex(
                r"\varepsilon=k\frac{\sigma}{\sqrt n}:\quad \frac{1}{k^2}=\frac{\sigma^2}{n\varepsilon^2}",
                0.4,
            )
        )
        law = tex(r"P\big(|\bar X-\mu|\ge\varepsilon\big)\le\frac{\sigma^2}{n\varepsilon^2}", -0.9, PEACH)
        self.show(law)
        self.say(mn.FadeIn(tex(r"\to 0\ \text{ as } n\to\infty", -0.9, PEACH, 5.0, 38)), rect_flash(law))
        self.show(txt("for large n:  X̄ is within ε of μ, with chance near 1", -2.2, GHOST, size=28))
        self.show(txt("strong law (named, not proved): the whole running average → μ", 1.8, MINT), clear=True)
        self.show(txt("proof: finite variance.   the law itself: a finite mean", 0.6, PEACH))
        says = (
            mn.VGroup(
                txt("about the average:  yes", 0, MINT),
                txt("about the sum:  no, its spread keeps growing", 0, LAVENDER),
                txt("about the next draw:  no", 0, LAVENDER),
            )
            .arrange(mn.DOWN, aligned_edge=mn.LEFT, buff=0.3)
            .move_to([0, -1.2, 0])
        )
        self.say(mn.LaggedStart(*map(mn.FadeIn, says), lag_ratio=0.5), run_time=2.5)

    def speed(self) -> None:
        self.show(tex(r"\text{error of an average}\sim\frac{\sigma}{\sqrt n}", 2.6, PEACH), clear=True)
        bars = mn.VGroup(
            *(
                txt(f"n = {n}:  error {e}", 1.2 - 0.8 * i, MINT, -3.5)
                for i, (n, e) in enumerate(((1, "σ"), (4, "σ/2"), (100, "σ/10")))
            )
        )
        costs = mn.VGroup(
            txt("4 × the data: half the error", 0.2, PEACH, 3.2),
            txt("100 × the data: one more digit", -0.7, PEACH, 3.2),
        )
        self.say(mn.LaggedStart(*map(mn.FadeIn, bars), lag_ratio=0.4), mn.FadeIn(costs), run_time=2.5)
        pts = np.random.default_rng(3).random((500, 2))
        sq = mn.Square(4.0, color=GHOST, stroke_width=2).move_to([-3.0, -0.2, 0])
        arc = mn.Arc(radius=4.0, start_angle=0, angle=pi / 2, color=PEACH, arc_center=sq.get_corner(mn.DL))
        o = sq.get_corner(mn.DL)
        dots = mn.VGroup(
            *(
                mn.Dot(o + 4 * np.array([x, y, 0]), radius=0.035, color=MINT if x * x + y * y < 1 else PINK)
                for x, y in pts
            )
        )
        recall = txt("step 16: “the error shrinks like 1/√n, as chapter ten shows”", 2.7, GHOST, size=26)
        self.say(mn.Succession(self.wipe(), mn.FadeIn(recall, sq, arc, dots)), run_time=2.5)
        self.show(tex(r"\pi\approx 4\cdot\frac{\text{inside}}{n}", 1.2, x=3.2))
        self.show(
            tex(r"p=\frac{\pi}{4}:\ \operatorname{Var}(\text{fraction})=\frac{p(1-p)}{n}", -0.2, MINT, 3.2)
        )
        self.show(tex(r"\operatorname{sd}(4\cdot\text{fraction})=4\sqrt{\frac{p(1-p)}{n}}", -1.2, PEACH, 3.2))
        mill = tex(
            rf"n=1{{,}}000{{,}}000:\ \operatorname{{sd}}\approx {dart_sd(10**6):.5f}", -2.0, PEACH, 3.2
        )
        self.show(mill, txt("10 × accuracy: 100 × darts", -2.7, GHOST, 3.2))

    def sizing(self) -> None:
        self.show(txt("within 0.01 of p, chance ≥ 95%, whatever p is:  n = ?", 2.5, PEACH), clear=True)
        self.show(tex(r"P(\text{miss by}>\varepsilon)\le\frac{\sigma^2}{n\varepsilon^2}\le\delta=0.05", 1.3))
        self.show(tex(r"\sigma^2=p(1-p)\le\frac14\Rightarrow\ n\ge\frac{1}{4\varepsilon^2\delta}", 0.0, MINT))
        num = tex(
            rf"n\ge\frac{{0.25}}{{0.0001\times 0.05}}={sample_size():,.0f}".replace(",", "{,}"), -1.3, PEACH
        )
        self.show(num)
        self.say(mn.FadeIn(txt("safe for every p, and loose", -2.3, GHOST)), rect_flash(num))

    def cauchy_tail(self) -> None:
        ax, graph = density_axes(-3.2, -0.3, 6, 6.5, 2.8)
        info = mn.VGroup(
            txt("Cauchy: ratio of two independent", 1.2, INK, 3.6, 26),
            txt("standard normals (stated)", 0.7, INK, 3.6, 26),
            tex(r"f(x)=\frac{1}{\pi(1+x^2)}", -0.3, PEACH, 3.6),
        )
        self.say(mn.Succession(self.wipe(), mn.FadeIn(ax, graph, info)), run_time=2)
        tail = ax.get_area(graph, x_range=(3, 6), color=LAVENDER, opacity=0.6)
        rule = tex(r"P(C>x)\approx\frac{1}{\pi x}\ \Rightarrow\ \text{moments only below }1", 2.5, LAVENDER)
        self.show(tail, rule)
        self.show(txt("no mean", -1.6, PEACH, 3.6))

    def cauchy_average(self) -> None:
        n, running = cauchy_running()
        ax = log_axes(0, [-25, 25], 3.6)
        note = txt("step 17: an infinite average. here: no average at all", -2.7, GHOST, size=26)
        self.say(
            mn.Succession(
                self.wipe(),
                mn.FadeIn(ax, txt("running average of Cauchy draws", 2.7, LAVENDER, size=26), note),
            ),
            mn.Create(curve(ax, n, running, LAVENDER)),
            run_time=3,
        )
        jump = int(np.argmax(np.abs(np.diff(running))))
        dot = mn.Dot(ax.c2p(np.log10(n[jump + 1]), running[jump + 1]), color=PEACH)
        self.say(
            mn.FadeIn(dot, txt("one huge draw", 0, PEACH, size=26).next_to(dot, mn.LEFT, 0.15)),
            rect_flash(dot),
        )
        fact = tex(r"\bar C_n\ \text{is again exactly one Cauchy, for every } n", 0.4, PEACH)
        self.show(fact, clear=True)
        ax2, graph2 = density_axes(-3.4, -1.0, 4, 5.5, 2.4)
        area = ax2.get_area(graph2, x_range=(-1, 1), color=MINT, opacity=0.6)
        one = tex(rf"P(|C|<1)=\frac2\pi\arctan 1={cauchy_within_one():.1f}", -0.6, MINT, 3.2)
        self.say(mn.FadeOut(fact), mn.FadeIn(ax2, graph2, area))
        self.show(tex(r"\int\frac{dx}{\pi(1+x^2)}=\frac{\arctan x}{\pi}", 0.4, MINT, 3.2))
        self.show(one)
        sims = mn.VGroup(
            *(
                txt(f"average of {w}: {cauchy_share(k):.2f}", -1.5 - 0.6 * i, INK, 3.2)
                for i, (k, w) in enumerate(SIMS)
            )
        )
        self.say(mn.LaggedStart(*map(mn.FadeIn, sims), lag_ratio=0.5), run_time=2.5)
        self.show(txt("CLT (next lesson): nothing to standardise by", 2.5, GHOST))

    def volatility(self) -> None:
        rows = [
            (r"\frac1n\sum_i r_i^2\ \text{: average of squared returns, relative error }5\%", INK),
            (r"E[r^2]=\sigma^2\ \Rightarrow\ \text{the average settles at }\sigma^2", MINT),
            (r"\operatorname{Var}(r^2)=E[r^4]-\sigma^4", INK),
            (r"E[r^4]=3\sigma^4\ \Rightarrow\ \operatorname{Var}(r^2)=2\sigma^4", LAVENDER),
            (r"\frac{\sqrt{2\sigma^4/n}}{\sigma^2}=\sqrt{\frac2n}", INK),
            (rf"\sqrt{{\frac{{2}}{{n}}}}=0.05\Rightarrow n=\frac2{{0.0025}}={volatility_days():.0f}", PEACH),
        ]
        for i, (s, c) in enumerate(rows):
            self.show(tex(s, 2.5 - 0.95 * i, c), clear=i == 0)

    def answer(self) -> None:
        self.show(
            tex(r"\operatorname{sd}(S)=\frac{\sqrt n}{2}:\ 5\ \to\ 500\quad\text{grows}", 2.0, LAVENDER),
            clear=True,
        )
        self.show(tex(r"\operatorname{sd}(F)=\frac{1}{2\sqrt n}\to 0\quad F\to\frac12", 0.6, MINT))
        self.show(
            txt(
                "later flips dilute a gap.  no mean: the average is as spread as one draw",
                -1.0,
                PEACH,
                size=26,
            )
        )

    def recap(self) -> None:
        points = [
            "average of independent draws → the mean: Chebyshev on X̄",
            "count error ~ √n, fraction error ~ 1/√n; a streak is diluted",
            "halve the error: 4 × data.  one digit: 100 × data",
            "no mean (Cauchy): the average is as spread as one draw",
            "the page has the variants; the chapter drill has the numbers",
        ]
        rows = (
            mn.VGroup(*(txt(p, 0) for p in points))
            .arrange(mn.DOWN, aligned_edge=mn.LEFT, buff=0.4)
            .move_to([0, 0.3, 0])
        )
        self.show(rows[0], clear=True)
        for row in rows[1:]:
            self.show(row)
