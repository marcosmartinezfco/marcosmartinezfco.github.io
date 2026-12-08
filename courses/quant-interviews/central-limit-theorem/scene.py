"""Step 37, Sums of many small pieces: the video for the page in this folder (see `script.md`)."""

from math import erfc, exp, lgamma, log, pi, sqrt

import manim as mn
import numpy as np
from video_style import GHOST, INCORRECT, INK, MINT, PEACH, PLATE, LessonScene

Dist = tuple[np.ndarray, np.ndarray, int]  # values, chances, gap between neighbouring values
TITLE = "Sums of many small pieces: the CLT and normal approximations"
TOP = mn.UP * 2.6 + mn.LEFT * 6.3


def dice_dist(n: int) -> Dist:
    probs = np.array([1.0])
    for _ in range(n):
        probs = np.convolve(probs, np.full(6, 1 / 6))
    return np.arange(n, 6 * n + 1), probs, 1


def binom_dist(n: int, p: float, values: np.ndarray | None = None, gap: int = 1) -> Dist:
    k = np.arange(n + 1)
    logs = [lgamma(n + 1) - lgamma(j + 1) - lgamma(n - j + 1) + j * log(p) + (n - j) * log(1 - p) for j in k]
    return (k if values is None else values), np.exp(logs), gap


def lumpy_dist(days: int) -> Dist:
    return binom_dist(days, 0.01, days - 100 * np.arange(days + 1), 100)


def moments(d: Dist) -> tuple[float, float]:
    mean = float((d[0] * d[1]).sum())
    return mean, sqrt(float(((d[0] - mean) ** 2 * d[1]).sum()))


def skewness(d: Dist) -> float:
    mean, sd = moments(d)
    return float(((d[0] - mean) ** 3 * d[1]).sum()) / sd**3


def tail(z: float) -> float:
    return 0.5 * erfc(z / sqrt(2))


def z_of(d: Dist, cut: float) -> float:
    mean, sd = moments(d)
    return (cut - mean) / sd


def exact_above(d: Dist, cut: float) -> float:
    return float(d[1][d[0] > cut].sum())


def exact_below(d: Dist, cut: float) -> float:
    return 1 - exact_above(d, cut) - float(d[1][d[0] == cut].sum())


def trades(sigma: float, eps: float, miss: float | None = None) -> float:
    # by the normal (95%), or guaranteed by Chebyshev when `miss` is given
    return (1.96 * sigma / eps) ** 2 if miss is None else sigma**2 / (eps**2 * miss)


def mx(src: str, size: int = 36, colour: object = INK) -> mn.MathTex:
    return mn.MathTex(src, font_size=size, color=colour)


def tx(text: str, size: int = 30, colour: object = INK) -> mn.Text:
    return mn.Text(text, font_size=size, color=colour)


def bell(z: float) -> float:
    return exp(-z * z / 2) / sqrt(2 * pi)


def std_axes(x_range: list[float], y_max: float, width: float = 9.5, numbers: bool = True) -> mn.Axes:
    ax = mn.Axes(x_range=x_range, y_range=[0, y_max, y_max], x_length=width, y_length=3.9, tips=False)
    ax.set_color(GHOST).move_to(mn.DOWN * 0.5)
    ax.y_axis.set_opacity(0)
    if numbers:
        ax.x_axis.add_numbers(font_size=22, color=GHOST)
    return ax


def bars(ax: mn.Axes, d: Dist, shade: object = None, standard: bool = True) -> mn.VGroup:
    loc, scale = moments(d) if standard else (0.0, 1.0)
    lo, hi = ax.x_range[:2]
    out = mn.VGroup()
    for v, p in zip(d[0], d[1], strict=True):
        x, w = (v - loc) / scale, d[2] / scale
        if lo <= x <= hi and p > 1e-7:
            a, b, h = ax.c2p(x - w / 2, 0), ax.c2p(x + w / 2, 0), ax.c2p(0, p / w)[1] - ax.c2p(0, 0)[1]
            colour = PEACH if shade and shade(v) else GHOST
            bar = mn.Rectangle(width=b[0] - a[0], height=h, stroke_width=1, stroke_color=colour)
            bar.set_fill(colour, 0.5).move_to((a + b) / 2 + mn.UP * h / 2)
            bar.value = v
            out.add(bar)
    return out


class CentralLimitTheorem(LessonScene):
    def construct(self) -> None:
        self.add(tx(TITLE, 30, GHOST).to_corner(mn.UL))
        self.stage, self.rows = mn.VGroup(), mn.VGroup()
        names = "question intuition derivation sketch staircase exact_check game sample_size lumpy failures"
        for name in [*names.split(), "answer", "recap"]:
            getattr(self, name)()

    def swap(self, *new: mn.Mobject) -> mn.Animation:
        old, self.stage, self.rows, self.corner = self.stage, mn.VGroup(*new), mn.VGroup(), TOP
        return mn.Succession(mn.FadeOut(old, run_time=0.3), mn.FadeIn(*new)) if len(old) else mn.FadeIn(*new)

    def head(self, item: mn.Mobject) -> mn.Animation:
        anim = self.swap(item.move_to(TOP, aligned_edge=mn.LEFT))
        self.rows = mn.VGroup(item)
        return anim

    def row(self, item: mn.Mobject) -> mn.Animation:
        if len(self.rows):
            item.next_to(self.rows[-1], mn.DOWN, 0.35, aligned_edge=mn.LEFT)
        else:
            item.move_to(self.corner, aligned_edge=mn.LEFT)
        self.rows.add(item)
        return self.note(item)

    def note(self, item: mn.Mobject, at: object = None) -> mn.Animation:
        self.stage.add(item if at is None else item.move_to(at))
        return mn.FadeIn(item)

    def shade(self, ax: mn.Axes, curve: mn.VMobject, lo: float, hi: float) -> mn.Animation:
        return self.note(ax.get_area(curve, x_range=(lo, hi), color=PEACH, opacity=0.45))

    def figure(self, d: Dist, shade: object = None) -> mn.Animation:
        ax = std_axes([-4, 4, 1], 0.5)
        self.ax, self.curve = ax, ax.plot(bell, x_range=[-4, 4], color=MINT, stroke_width=4)
        self.bars = bars(ax, d, shade)
        return self.swap(ax, self.bars, self.curve)

    def line(self, tex: str, size: int = 36, colour: object = INK, hold: float = 0.0) -> None:
        self.say(*(self.row(mx(t, size, colour)) for t in tex.split("|")), hold=hold)

    def words(self, text: str, size: int = 30, colour: object = INK, hold: float = 0.0) -> None:
        self.say(self.row((mx if text[0] == "\\" else tx)(text, size, colour)), hold=hold)

    def question(self) -> None:
        dice = mn.VGroup(*(mn.Square(0.3, stroke_width=0).set_fill(PLATE, 0.5) for _ in range(100)))
        dice.arrange_in_grid(10, 10, buff=0.08).move_to(mn.LEFT * 4.5 + mn.DOWN * 0.3)
        ask = tx("sum above 370?", 44, PEACH).move_to(mn.RIGHT * 2.5 + mn.UP * 1.5)
        self.say(self.swap(dice, ask), run_time=2)
        self.rows = mn.VGroup(ask)
        mean, sd = moments(dice_dist(100))
        self.line(rf"\text{{mean }} {mean:.0f}|\text{{variance }} {sd**2:.1f}", hold=0.9)
        self.say(
            self.row(mx(rf"\text{{sd }}{sd:.2f}")), self.row(mx(rf"370={mean:.0f}+20", 36, GHOST)), hold=0.4
        )
        self.line(r"\text{shape} = \;?", 44, PEACH)
        promises = [
            "step 19: why sums look nearly normal: chapter ten",
            "step 20: a chance off a standard deviation: the CLT",
            "step 21: sums look normal, no reason given",
            "step 34: the shape gets the chips game close",
            "step 36: what shape is the gap around an average?",
        ]
        self.say(self.head(tx(promises[0], 30, MINT)), hold=0.4)
        self.say(self.row(tx(promises[1], 30, MINT)), self.row(tx(promises[2], 30, MINT)), hold=0.4)
        self.say(self.row(tx(promises[3], 30, MINT)), self.row(tx(promises[4], 30, MINT)), hold=0.4)
        plan = ["1. watch the shape appear", "2. say why it must", "3. use it: these dice and three more"]
        self.say(self.head(tx(plan[0], 36, PEACH)), *(self.row(tx(p, 36)) for p in plan[1:]), hold=0.4)

    def intuition(self) -> None:
        def tag(n: int) -> mn.Text:
            return tx(f"{n} dice" if n > 1 else "1 die", 32, PEACH).move_to(mn.RIGHT * 4.5 + mn.UP * 2.4)

        cap = tx("standardised: (sum - mean) / sd", 28, GHOST).move_to(mn.UP * 2.4 + mn.LEFT * 2)
        ax = std_axes([-4, 4, 1], 0.5)
        self.bars, self.tag = bars(ax, dice_dist(1)), tag(1)
        self.say(self.swap(ax, self.bars, self.tag, cap), hold=0.4)
        self.say(mn.Indicate(cap, color=INK), run_time=1.5)
        curve = ax.plot(bell, x_range=[-4, 4], color=MINT, stroke_width=4)
        for n in (2, 3, 5, 10):
            new, new_tag = bars(ax, dice_dist(n)), tag(n)
            draw = [mn.Create(curve)] * (n == 10)
            self.say(mn.FadeOut(self.bars, self.tag), mn.FadeIn(new, new_tag), *draw, hold=0.4 * (n == 10))
            self.stage.add(new, new_tag, curve)
            self.bars, self.tag = new, new_tag
        for text, colour, hold in (
            ("exact chances, not a simulation", MINT, 0.4),
            ("any draw: the same bell?", PEACH, 0.9),
        ):
            new = tx(text, 30, colour).move_to(mn.UP * 2.4 + mn.LEFT * 2)
            self.say(mn.FadeOut(cap), mn.FadeIn(new), hold=hold)
            self.stage.add(new)
            cap = new
        self.say(mn.Indicate(cap, color=INK))

    def derivation(self) -> None:
        first = mx(r"X_1,\dots,X_n \;\text{independent, mean } \mu,\ \text{variance } \sigma^2")
        self.say(self.head(first), self.row(mx(r"S_n = X_1+\dots+X_n")), hold=0.4)
        self.line(r"\text{mean } n\mu, \quad \text{variance } n\sigma^2, \quad \text{sd } \sigma\sqrt{n}")
        self.line(
            r"Z_n = \frac{S_n - n\mu}{\sigma\sqrt{n}}, \quad \text{mean } 0, \ \text{variance } 1", hold=0.4
        )
        box = mx(r"Z_n \longrightarrow \text{standard normal}", 44, PEACH)
        self.theorem = mn.VGroup(box, mn.SurroundingRectangle(box, color=PEACH, buff=0.25))
        need = tx("needs only a mean and a finite variance", 30, MINT)
        self.say(self.row(self.theorem), self.row(need), hold=0.9)
        self.stage.add(self.theorem)

    def sketch(self) -> None:
        shrink = self.theorem.animate.scale(0.5).move_to(mn.LEFT * 4.5 + mn.DOWN * 3.5)
        first = mx(r"M_X(t) = E\!\left[e^{tX}\right]", 36, MINT).move_to(TOP, aligned_edge=mn.LEFT)
        product = mx(r"M_{X+Y} = M_X\,M_Y \;\;\text{(independent)}", 36, MINT)
        self.stage.remove(self.theorem)
        self.say(
            shrink, self.swap(first, product.next_to(first, mn.DOWN, 0.35, aligned_edge=mn.LEFT)), hold=0.9
        )
        self.stage.add(self.theorem)
        self.rows = mn.VGroup(first, product)
        sketch = r"\frac{Y_i}{\sqrt{n}}, \ Y = \frac{X-\mu}{\sigma}, \ E[Y]=0, \ E[Y^2]=1"
        steps = [
            (rf"Z_n = \sum {sketch}", 30, INK, 0.4),
            (r"M_Y(s) = 1 + s\,E[Y] + \frac{s^2}{2}E[Y^2] + \cdots", 36, INK, 0.4),
            (r"= 1 + \frac{s^2}{2} + \text{smaller terms}", 36, PEACH, 0),
            (r"M_{Z_n}(t) = M_Y\!\left(\frac{t}{\sqrt{n}}\right)^{n}", 36, INK, 0.4),
            (r"= \left(1 + \frac{t^2}{2n} + \cdots\right)^{n}", 36, INK, 0),
            (r"\to e^{t^2/2}|\left(1+\frac{x}{n}\right)^n \to e^x,\ x=\frac{t^2}{2}", 36, PEACH, 0.9),
            (r"\text{a standard normal's function}|\text{(steps 21, 27)}", 32, MINT, 0.4),
            (r"\text{so } Z_n \to \text{standard normal}", 32, PEACH, 0.4),
            (r"\text{assumes the function exists}|\text{a finite variance is enough}", 30, GHOST, 0.4),
            (r"\text{how large must } n \text{ be?}", 30, GHOST, 0),
        ]
        for i, (tex, size, colour, hold) in enumerate(steps):
            if i == 4:
                self.rows, self.corner = mn.VGroup(), mn.UP * 2.6 + mn.RIGHT * 0.8
            self.line(tex, size, colour, hold)
        general = (
            r"S_n \approx N(n\mu,\ n\sigma^2), \quad \bar X \approx N\!\left(\mu,\ \frac{\sigma^2}{n}\right)"
        )
        self.say(self.head(mx(general, 40, PEACH)), hold=0.9)
        mean, sd = moments(dice_dist(100))
        dice = r"n = 100, \ \mu = \frac{7}{2}, \ \sigma^2 = \frac{35}{12} \Rightarrow "
        self.line(dice + rf"\text{{mean }} {mean:.0f}, \ \text{{sd }} {sd:.2f}", hold=0.9)

    def staircase(self) -> None:
        d = dice_dist(100)
        mean, sd = moments(d)
        ax = std_axes([365, 376, 1], 0.016, 11)
        curve = ax.plot(lambda s: bell((s - mean) / sd) / sd, x_range=[365, 376], color=MINT, stroke_width=4)
        steps = bars(ax, d, None, standard=False)
        self.say(self.swap(ax, steps, curve), hold=0.4)
        self.say(*(b.animate.set_fill(PEACH, 0.6).set_stroke(PEACH) for b in steps if b.value > 370))
        cut = mn.DashedLine(ax.c2p(370.5, 0), ax.c2p(370.5, 0.0145), color=INK)
        self.stage.add(cut)
        self.say(mn.Create(cut), self.note(tx("370.5", 30), ax.c2p(370.5, 0.0145) + mn.UP * 0.3))
        z, corner = z_of(d, 370.5), mn.RIGHT * 3.0
        zline = mx(rf"Z = \frac{{370.5 - {mean:.0f}}}{{{sd:.2f}}} = {z:.4f}")
        self.say(self.note(zline, corner + mn.UP * 2.6), hold=0.4)
        ptext = mx(rf"P \approx {tail(z):.4f}", 40, PEACH)
        self.say(self.shade(ax, curve, 370.5, 376), self.note(ptext, corner + mn.UP * 1.7), hold=0.4)

    def exact_check(self) -> None:
        d = dice_dist(100)
        z, z0 = z_of(d, 370.5), z_of(d, 370)
        both = tx(f"exact {exact_above(d, 370):.4f}  ·  normal {tail(z):.4f}", 32, PEACH)
        self.say(self.figure(d, lambda v: v > 370), self.note(both, mn.UP * 2.6), hold=0.4)
        wrong = tx(f"cut at 370: Z = {z0:.2f},  {tail(z0):.4f}", 32, INCORRECT)
        self.say(self.note(wrong, mn.UP * 1.9), hold=0.4)
        self.say(self.note(tx("a bar is 1 wide in sums: half a bar is 0.5", 30, GHOST), mn.UP * 1.2))

    def game(self) -> None:
        d = binom_dist(100, 0.5)
        self.say(self.head(tx("100 rolls:  even wins 3,  odd loses 2", 36, PEACH)), hold=0.4)
        self.line(r"\text{total} = 5E - 200 < 0 \iff E \le 39", hold=0.4)
        stats = mx(rf"E:\ \text{{mean }} {moments(d)[0]:.0f}, \ \text{{sd }} {moments(d)[1]:.0f}")
        self.say(self.figure(d, lambda v: v <= 39), self.note(stats, mn.UP * 2.6))
        z = z_of(d, 39.5)
        said = mx(rf"Z = \frac{{39.5-50}}{{5}} = {z:.1f} \to {tail(-z):.4f}", 36, PEACH)
        self.say(self.shade(self.ax, self.curve, -4, z), self.note(said, mn.UP * 1.8), hold=0.4)
        z0 = z_of(d, 40)
        text = rf"\text{{exact }} {exact_below(d, 40):.4f}, \ \text{{Chebyshev}} \le {1 / 4:.2f}"
        self.say(self.note(mx(text, 32, MINT), mn.UP * 1.1), hold=0.9)
        wrong = mx(rf"\text{{cut at 40: }}Z = {z0:.0f} \to {tail(-z0):.4f}", 32, INCORRECT)
        self.say(self.note(wrong, mn.RIGHT * 3.8 + mn.UP * 0.6), hold=0.4)

    def sample_size(self) -> None:
        sigma, eps, n = 0.30, 0.01, trades(0.30, 0.01)
        self.say(self.head(mx(r"\sigma = 0.30, \quad \varepsilon = 0.01, \quad 95\%", 40, PEACH)), hold=0.9)
        self.line(r"\bar X \approx N(\mu, \sigma^2/n), \quad \text{sd } \sigma/\sqrt{n}")
        ax = std_axes([-4, 4, 1], 0.5, 9.5, False)
        curve = ax.plot(bell, x_range=[-4, 4], color=MINT, stroke_width=4)
        band = ax.get_area(curve, x_range=(-1.96, 1.96), color=PEACH, opacity=0.4)
        label = tx("95%", 32).move_to(ax.c2p(0, 0.12))
        edges = [mx(f"{x}", 40, PEACH).next_to(ax.c2p(x, 0), mn.DOWN, 0.15) for x in (-1.96, 1.96)]
        picture = mn.VGroup(ax, curve, band, label, *edges).scale(0.7).move_to(mn.RIGHT * 3.5 + mn.DOWN * 1.0)
        self.say(mn.FadeIn(picture), self.row(mx(r"1.96\,\frac{\sigma}{\sqrt{n}} \le \varepsilon")), hold=0.4)
        need = rf"n \ge \left(\frac{{1.96 \sigma}}{{\varepsilon}}\right)^2 = {n:.1f} \to {int(n) + 1:,}"
        self.say(mn.FadeOut(picture), self.row(mx(need.replace(",", "{,}"), 36, PEACH)), hold=0.9)
        self.line(r"\varepsilon/2 \to 4n, \qquad \varepsilon/10 \to 100n", hold=0.4)
        cheb = rf"\text{{Chebyshev (guaranteed): }} {trades(sigma, eps, 0.05):,.0f}"
        self.line(cheb.replace(",", "{,}"), 36, MINT, 0.4)
        self.words("is the mean above zero? a later lesson on tests", 28, GHOST)

    def lumpy(self) -> None:
        rule = r"\text{skewness } \frac{\gamma}{\sqrt{n}}, \quad \text{excess kurtosis } \frac{\kappa}{n}"
        self.say(self.head(mx(rule, 34, PEACH)), hold=0.4)
        self.words("small values: a rule of thumb, not a theorem", 30, GHOST, 0.4)
        one, hundred, many = lumpy_dist(1), lumpy_dist(100), lumpy_dist(10_000)
        self.words("wins $1 on 99 days in 100, loses $99 on the other one", 30, PEACH)
        mean, sd = round(moments(one)[0]), moments(one)[1]
        stats = rf"\text{{mean }} {mean:.0f}, \ \text{{variance }} {sd**2:.0f}, \ \text{{sd }} {sd:.2f}, "
        self.line(stats + rf"\ \text{{skewness }} {skewness(one):.2f}", 34, hold=0.4)
        self.line(r"\text{100 days: total} = 100 - 100K", hold=0.4)
        fig = self.figure(hundred, lambda v: v < 0)
        b, h = self.bars, hundred[1]
        labels = [(f"total 100: {h[0]:.3f}", INK, b[0].get_top() + mn.RIGHT * 0.6 + mn.UP * 0.3)]
        labels += [(f"total 0: {h[1]:.3f}", INK, b[1].get_top() + mn.UP * 0.7)]
        labels += [
            (f"negative: {exact_below(hundred, 0):.3f}", PEACH, b[3].get_top() + mn.LEFT + mn.UP * 0.4)
        ]
        self.say(fig, *(self.note(tx(t, 24, c), at) for t, c, at in labels), hold=0.4)
        z = z_of(hundred, -50)
        said = mx(rf"\text{{cut at }} -50: \ Z = {z:.2f}, \ \text{{normal }} {tail(-z):.3f}", 32, INCORRECT)
        self.say(self.shade(self.ax, self.curve, -4, z), self.note(said, mn.UP * 1.9), hold=0.4)
        self.say(self.note(tx(f"sum skewness {skewness(hundred):.2f}", 30), mn.RIGHT * 4 + mn.UP * 0.2))
        z = z_of(many, -50)
        report = rf"\text{{skewness }} {skewness(many):.3f}; \ \text{{exact }} {exact_below(many, 0):.3f}, "
        report += rf"\ \text{{normal }} {tail(-z):.3f}"
        self.say(self.figure(many, lambda v: v < 0), self.note(mx(report, 32, PEACH), mn.UP * 2.6), hold=0.9)
        self.say(self.note(tx("a lumpy draw needs thousands of terms; a die, ten", 30, MINT), mn.UP * 1.9))

    def failures(self) -> None:
        fails = "no finite variance (the Cauchy)|dependence that does not fade|the far tail of any sum"
        self.say(self.head(tx("where it fails", 36, PEACH)), self.row(tx(fails.split("|", 1)[0], 34)))
        for text in fails.split("|")[1:]:
            self.words(text, 34)

    def answer(self) -> None:
        mean, sd = moments(d := dice_dist(100))
        z, pct = z_of(d, 370.5), tail(z_of(d, 370.5)) * 100
        t = rf"\text{{mean }} {mean:.0f},\text{{ variance }}100 \cdot \frac{{35}}{{12}} \approx {sd**2:.0f},"
        self.say(self.head(mx(t + rf"\ \text{{sd }} {sd:.1f}")), hold=0.9)
        self.line(rf"\text{{cut at }} 370.5: \ Z = \frac{{20.5}}{{17.1}} \approx {z:.1f}", hold=0.4)
        end = rf"\approx {pct:.1f}\%, \ \text{{exact }} {exact_above(d, 370) * 100:.2f}\%"
        self.line(end, 48, PEACH, 0.9)

    def recap(self) -> None:
        rows = [
            r"\text{A standardised sum is close to a standard normal: } S_n \approx N(n\mu,\ n\sigma^2)",
            "Whole numbers: cut halfway, 370.5. 0.1208 became 0.1150 (exact 0.1152)",
            r"\text{An average is pinned when } n \ge (1.96\,\sigma/\varepsilon)^2",
            r"\text{Skewness falls like } 1/\sqrt{n}\text{, excess kurtosis like } 1/n",
            "Fails: no finite variance, dependence, far tails",
            "Page: the interview problems. Chapter drill: exercises, timed set",
        ]
        self.say(self.head(mx(rows[0], 38)), hold=0.9)
        for text, hold in zip(rows[1:], (0.9, 0.0, 0.4, 0.0, 0.4), strict=True):
            self.words(text, 38 if text[0] == "\\" else 30, PEACH if text[0] == "P" else INK, hold)
