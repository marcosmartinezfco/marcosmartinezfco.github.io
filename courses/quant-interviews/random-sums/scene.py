"""Step 32, Random sums: the video for the page in this folder (see `script.md`)."""

from fractions import Fraction
from functools import cache
from itertools import product

import manim as mn
import numpy as np
from video_style import GHOST, INCORRECT, INK, LAVENDER, MINT, PEACH, PLATE, LessonScene

FACES = range(1, 7)
SIXTH = Fraction(1, 6)
GAMES, SEED, MAX_ROLLS = 200_000, 2026, 100
SAMPLE_WALK = (1, 1, -1, 1)
SAMPLE_PLAY = (2, 5, 3, 6)  # one game of "roll until a six"


def die_mean() -> Fraction:
    return sum(f * SIXTH for f in FACES)


def die_variance() -> Fraction:
    return sum(f * f * SIXTH for f in FACES) - die_mean() ** 2


def walk_case(n: int) -> tuple[Fraction, Fraction]:
    """Average and variance of the position after n steps, from every one of the 2^n paths."""
    ends = [sum(path) for path in product((1, -1), repeat=n)]
    mean = Fraction(sum(ends), len(ends))
    return mean, Fraction(sum(e * e for e in ends), len(ends)) - mean**2


def eve(cases: list[tuple[Fraction, Fraction, Fraction]]) -> tuple[Fraction, Fraction, Fraction]:
    """Cases (chance, average, variance) -> overall average, inside spread, between spread."""
    mean = sum(p * m for p, m, _ in cases)
    return mean, sum(p * v for p, _, v in cases), sum(p * (m - mean) ** 2 for p, m, _ in cases)


def walk_cases() -> list[tuple[Fraction, Fraction, Fraction]]:
    return [(SIXTH, *walk_case(n)) for n in FACES]


def random_sum_variance(mu: Fraction, sigma2: Fraction) -> tuple[Fraction, Fraction]:
    """The two parts of E[N] sigma^2 + Var(N) mu^2."""
    return die_mean() * sigma2, mu**2 * die_variance()


def desk() -> tuple[int, int]:
    """Poisson(10) orders, size average 5 and sd 2: average and variance of the hourly total."""
    count, size_mean, size_var = 10, 5, 2**2
    return count * size_mean, count * size_var + count * size_mean**2  # Poisson variance = average


def random_sum_mean(mu: Fraction) -> Fraction:
    return die_mean() * mu


def wald_mean() -> Fraction:
    """Roll until a six: the wait averages 1/p = 6 rolls (step 15), each roll averages 7/2."""
    return 1 / SIXTH * die_mean()


def split_check() -> Fraction:
    """Five rolls on average are not the closing six, each uniform on 1..5, plus the six itself."""
    return (1 / SIXTH - 1) * Fraction(sum(range(1, 6)), 5) + 6


@cache
def simulate_average(games: int = GAMES, seed: int = SEED) -> float:
    rolls = np.random.default_rng(seed).integers(1, 7, size=(games, MAX_ROLLS), dtype=np.int8)
    first_six = (rolls == 6).argmax(axis=1)
    kept = np.arange(MAX_ROLLS) <= first_six[:, None]
    return float((rolls * kept).sum(dtype=np.int64) / games)


INSIDE_PART = r"E\big[\operatorname{Var}(X\mid Y)\big]"
BETWEEN_PART = r"\operatorname{Var}\big(E[X\mid Y]\big)"


def frac(x: Fraction) -> str:
    return rf"\frac{{{x.numerator}}}{{{x.denominator}}}" if x.denominator != 1 else str(x.numerator)


def tex(*parts: str, size: int = 32, color: mn.ManimColor = INK) -> mn.MathTex:
    return mn.MathTex(*parts, font_size=size, color=color)


def txt(s: str, size: int = 30, color: mn.ManimColor = INK) -> mn.Text:
    return mn.Text(s, font_size=size, color=color)


def column(x: float, head: str, cells: list[str], top: float, step: float) -> mn.VGroup:
    cols = [txt(head, 24, GHOST).move_to([x, top, 0])]
    cols += [tex(c, size=30).move_to([x, top - step * (i + 1), 0]) for i, c in enumerate(cells)]
    return mn.VGroup(*cols)


def block(units: int, colour: mn.ManimColor) -> mn.Rectangle:
    return mn.Rectangle(width=units * 0.3, height=0.7, stroke_width=0).set_fill(colour, 0.85)


def rect_flash(target: mn.Mobject) -> mn.Animation:
    return mn.ShowPassingFlash(mn.SurroundingRectangle(target, color=PEACH, buff=0.1), time_width=1.0)


SLOW = {4: 0.67, 30: 0.57}  # extra seconds where the 4K voice ran past its slot


class RandomSums(LessonScene):
    def say(self, *animations: mn.Animation, run_time: float = 1.0, hold: float = 0.0) -> None:
        self.said = getattr(self, "said", -1) + 1
        super().say(*animations, run_time=run_time, hold=hold + SLOW.get(self.said, 0.0))

    def construct(self) -> None:
        self.title = txt("Random sums", 30, GHOST).to_corner(mn.UL)
        self.add(self.title)
        for section in (self.question, self.position, self.eve_law, self.dice, self.coins, self.orders):
            section()
        self.wald()
        self.recap()

    def wipe(self, seconds: float = 0.4) -> mn.Animation:
        rest = [m for m in self.mobjects if m is not self.title]
        return mn.FadeOut(*rest, run_time=seconds) if rest else mn.Wait(seconds)

    def question(self) -> None:
        pts = [[-2.6 + 1.3 * i, 0.3 + 0.8 * p, 0] for i, p in enumerate(np.cumsum((0, *SAMPLE_WALK)))]
        path = mn.VMobject(color=MINT).set_points_as_corners(pts)
        dots = mn.VGroup(*(mn.Dot(p, radius=0.08, color=MINT) for p in pts))
        base = mn.DashedLine([-3.4, 0.3, 0], [3.4, 0.3, 0], color=GHOST)
        die = txt("die shows a number: take that many steps", 36, PEACH).move_to([0, 2.5, 0])
        self.say(mn.FadeIn(die), mn.FadeIn(base), mn.Create(path), mn.FadeIn(dots), run_time=2)
        ask = mn.VGroup(txt("average finish?", 36, MINT), txt("average squared distance?", 36, PEACH))
        self.say(mn.FadeIn(ask.arrange(mn.DOWN, buff=0.3).move_to([0, -1.5, 0])))
        self.cases = column(-4.2, "die shows", [str(n) for n in FACES], 2.4, 0.5)
        self.say(mn.Succession(self.wipe(0.4), mn.FadeIn(self.cases)))

    def position(self) -> None:
        note = txt("die shows n: n steps, each +1 or −1, average 0", 28, GHOST).move_to([0, -1.5, 0])
        self.say(mn.FadeIn(note), rect_flash(self.cases))
        avg = column(1.4, "average position", ["0"] * 6, 2.4, 0.5)
        self.say(mn.FadeIn(avg))
        chance = column(-1.4, "chance", ["1/6"] * 6, 2.4, 0.5)
        total = tex(r"\frac16\cdot 0+\frac16\cdot 0+\dots+\frac16\cdot 0=0", color=PEACH)
        self.say(mn.FadeIn(chance), mn.FadeOut(note), mn.FadeIn(total.move_to([0, -1.7, 0])))
        ends = txt("average finish: 0", 34, PEACH).move_to([0, -2.4, 0])
        self.say(mn.Write(ends))

    def eve_law(self) -> None:
        legend = txt("X: final position   Y: the die", 28, GHOST).move_to([0, -2.4, 0])
        ask = tex(r"\operatorname{Var}(X)=\,?", color=PEACH).move_to([0, 2.4, 0])
        self.say(mn.Succession(self.wipe(0.4), mn.FadeIn(legend, ask)))
        rows = [
            tex(r"\operatorname{Var}(X)=E[X^2]-(E[X])^2"),
            tex(r"E[X^2\mid Y]=\operatorname{Var}(X\mid Y)+(E[X\mid Y])^2"),
            tex(r"E[X^2]=E\big[\operatorname{Var}(X\mid Y)\big]+E\big[(E[X\mid Y])^2\big]"),
        ]
        for row, y in zip(rows, (1.7, 0.7, -0.3), strict=True):
            row.move_to([0, y, 0])
        self.say(mn.FadeOut(ask), mn.Write(rows[0]))
        self.say(mn.Write(rows[1]))
        self.say(mn.Write(rows[2]))
        final = tex(r"\operatorname{Var}(X)", "=", INSIDE_PART, "+", BETWEEN_PART)
        final[2].set_color(MINT)
        final[4].set_color(LAVENDER)
        final.move_to([0, -1.3, 0])
        self.say(mn.Write(final))
        inside = txt("spread inside the cases", 24, MINT).move_to([-3.0, 2.1, 0])
        between = txt("spread between the case averages", 24, LAVENDER).move_to([3.0, 2.1, 0])
        self.say(mn.FadeOut(*rows, legend), final.animate.move_to([0, 2.8, 0]), mn.FadeIn(inside, between))
        cases = walk_cases()
        cols = [
            column(-3.5, "die shows n", [str(n) for n in FACES], 1.4, 0.4),
            column(0, "average position", ["0"] * 6, 1.4, 0.4),
            column(3.5, "variance", [str(int(v)) for _, _, v in cases], 1.4, 0.4),
        ]
        self.table = mn.VGroup(*cols)
        self.say(mn.FadeIn(self.table))
        _, inner, between_part = eve(cases)
        parts = tex(frac(inner), "+", frac(between_part), color=INK).move_to([0, -1.8, 0])
        parts[0].set_color(MINT)
        parts[2].set_color(LAVENDER)
        self.say(mn.Write(parts))
        done = tex(rf"={frac(inner)}={float(inner)}", color=PEACH).next_to(parts, mn.RIGHT, 0.2)
        self.say(mn.Write(done))

    def dice(self) -> None:
        intro = txt("a die decides how many dice to roll and add", 32, PEACH).move_to([0, 2.9, 0])
        self.say(mn.Succession(self.wipe(0.4), mn.FadeIn(intro)))
        legend = tex(
            r"N=\text{dice rolled}\;\;S=\text{their sum}\;\;\mu=\frac72\;\;\sigma^2=\frac{35}{12}", size=30
        )
        legend.move_to([0, 2.9, 0])
        self.say(mn.ReplacementTransform(intro, legend), run_time=1.5)
        mu, s2 = die_mean(), die_variance()
        a, b = random_sum_variance(mu, s2)
        scale, x0 = 0.4, -4.8
        rows = mn.VGroup()
        for n in FACES:
            y = 0.7 - 0.5 * (n - 1)
            half = float(n * s2) ** 0.5
            band = mn.Rectangle(width=2 * half * scale, height=0.28, stroke_width=0).set_fill(MINT, 0.7)
            band.move_to([x0 + n * float(mu) * scale, y, 0])
            dot = mn.Dot([x0 + n * float(mu) * scale, y, 0], radius=0.09, color=LAVENDER)
            rows.add(mn.VGroup(txt(f"n={n}", 24, GHOST).move_to([-6.0, y, 0]), band, dot))
        key = txt("dot: average n·μ     bar: n·μ ± one standard deviation", 24, GHOST).move_to([0, -3.05, 0])
        self.say(mn.LaggedStart(*(mn.FadeIn(r) for r in rows), mn.FadeIn(key), lag_ratio=0.3), run_time=2.5)
        centre = x0 + float(random_sum_mean(mu)) * scale
        guide = mn.DashedLine([centre, 0.7, 0], [centre, -2.2, 0], color=PEACH)
        mean_tex = tex(
            rf"E[S]=E[N]\,\mu=\frac72\cdot\frac72={frac(random_sum_mean(mu))}", size=36, color=PEACH
        ).move_to([0, 2.2, 0])
        self.say(mn.Create(guide), mn.Write(mean_tex))
        inside = tex(r"E\big[\operatorname{Var}(S\mid N)\big]=E[N\sigma^2]=E[N]\,\sigma^2", color=MINT)
        self.say(mn.FadeOut(mean_tex), mn.FadeIn(inside.move_to([0, 2.2, 0])))
        between = tex(
            r"\operatorname{Var}\big(E[S\mid N]\big)=\operatorname{Var}(N\mu)=\mu^2\operatorname{Var}(N)",
            color=LAVENDER,
        )
        self.say(mn.FadeOut(inside), mn.FadeIn(between.move_to([0, 2.2, 0])))
        full = tex(r"\operatorname{Var}(S)=E[N]\,\sigma^2", "+", r"\mu^2\operatorname{Var}(N)")
        full[0].set_color(MINT)
        full[2].set_color(LAVENDER)
        nums = tex(
            rf"=\frac72\cdot\frac{{35}}{{12}}+\frac{{49}}{{4}}\cdot\frac{{35}}{{12}}={frac(a + b)}",
            size=36,
            color=PEACH,
        )
        full.move_to([0, 2.2, 0])
        nums.move_to([0, 1.4, 0])
        self.say(mn.FadeOut(between), mn.FadeIn(full), mn.Write(nums), run_time=2)
        parts = mn.VGroup(
            txt(f"inside ≈ {float(a):.1f}", 30, MINT), txt(f"between ≈ {float(b):.1f}", 30, LAVENDER)
        )
        self.say(mn.FadeIn(parts.arrange(mn.RIGHT, buff=1.0).move_to([0, -2.4, 0])))
        listed = txt("every total listed: average 49/4, variance 735/16", 28, PEACH).move_to([0, -2.4, 0])
        self.say(mn.FadeOut(parts), mn.FadeIn(listed))
        self.say(rect_flash(full[2]))

    def coins(self) -> None:
        mu, s2 = Fraction(1, 2), Fraction(1, 4)
        head = txt("a die decides how many fair coins to flip; count the heads", 30, PEACH).move_to(
            [0, 2.7, 0]
        )
        self.say(mn.Succession(self.wipe(0.4), mn.FadeIn(head)))
        coin = tex(r"\text{one coin: } \mu=\frac12,\quad \sigma^2=p(1-p)=\frac14", size=36).move_to(
            [0, 1.6, 0]
        )
        self.say(mn.Write(coin))
        a, b = random_sum_variance(mu, s2)
        inside = tex(rf"E[N]\,\sigma^2=\frac72\cdot\frac14={frac(a)}", size=36, color=MINT).move_to(
            [0, 0.6, 0]
        )
        self.say(mn.Write(inside))
        between = tex(
            rf"\mu^2\operatorname{{Var}}(N)=\frac14\cdot\frac{{35}}{{12}}={frac(b)}", size=36, color=LAVENDER
        )
        self.say(mn.Write(between.move_to([0, -0.4, 0])))
        total = tex(
            rf"\frac{{42}}{{48}}+\frac{{35}}{{48}}={frac(a + b)}\approx {float(a + b):.1f}",
            size=36,
            color=PEACH,
        ).move_to([0, -1.5, 0])
        self.say(mn.Write(total))

    def orders(self) -> None:
        mean, var = desk()
        a = txt("count: Poisson, average 10", 32, MINT).move_to([0, 2.5, 0])
        b = txt("order size: average 5, standard deviation 2", 32, LAVENDER).move_to([0, 1.8, 0])
        self.say(mn.Succession(self.wipe(0.4), mn.FadeIn(a, b)))
        self.say(mn.Write(tex(rf"E=10\cdot 5={mean}", color=PEACH).move_to([0, 0.6, 0])))
        note = tex(r"\text{size variance }2^2=4,\quad \text{count variance}=10", size=30)
        self.say(mn.FadeIn(note.move_to([0, -0.4, 0])))
        sd = rf"\;\Rightarrow\;\text{{sd}}\approx{np.sqrt(var):.0f}"
        res = tex(rf"\operatorname{{Var}}=10\cdot 4+10\cdot 25={var}{sd}", color=PEACH)
        self.say(mn.Write(res.move_to([0, -1.5, 0])))

    def wald(self) -> None:
        n_used = len(SAMPLE_PLAY)
        chips = mn.VGroup()
        for k in range(1, 7):
            used = k <= n_used
            colour = PEACH if k == n_used else MINT if used else PLATE
            box = mn.Square(0.9, stroke_color=colour, stroke_width=3).move_to([-3 + 1.2 * (k - 1), 1.9, 0])
            chips.add(mn.VGroup(box, txt(str(SAMPLE_PLAY[k - 1]) if used else "–", 30).move_to(box)))
        total = txt(f"total {sum(SAMPLE_PLAY)}", 30, PEACH).move_to([5.6, 1.9, 0])
        first = txt("roll until the first six, add every roll: average total?", 30, PEACH).move_to(
            [0, 2.9, 0]
        )
        self.say(mn.Succession(self.wipe(0.4), mn.FadeIn(chips[:n_used], total, first)))
        count = txt(f"N = {n_used} rolls", 30, MINT).move_to([5.6, 1.2, 0])
        self.say(mn.FadeIn(chips[n_used:], count), rect_flash(chips[n_used - 1]))
        stop = txt("stopping time: stop using only the rolls so far", 30, PEACH).move_to([0, 0.5, 0])
        self.say(mn.FadeIn(stop))
        rule = tex(r"E[S_N]=E[N]\,\mu", color=PEACH).move_to([0, 0.5, 0])
        legend = tex(
            r"S_N:\text{ the total}\quad \mu:\text{ average of one roll}", size=30, color=GHOST
        ).move_to([0, 0.0, 0])
        self.say(mn.ReplacementTransform(stop, rule), mn.FadeIn(legend))
        marks = mn.VGroup(tex(r"I(N\ge k)", size=28, color=GHOST).move_to([-5.4, 1.2, 0]))
        marks.add(
            *(
                tex("1" if k <= n_used else "0", size=30).move_to([-3 + 1.2 * (k - 1), 1.2, 0])
                for k in range(1, 7)
            )
        )
        total_sum = tex(r"S_N=\sum_{k\ge1}X_k\,I(N\ge k)").move_to([0, -0.6, 0])
        self.say(mn.FadeOut(legend), mn.FadeIn(marks), mn.Write(total_sum))
        note = txt("I(N ≥ k) uses rolls 1 to k−1 only", 28, GHOST).move_to([0, -1.5, 0])
        self.say(mn.FadeIn(note), rect_flash(chips[:3]))
        step = tex(r"E[X_k\,I(N\ge k)]=\mu\,P(N\ge k)").move_to([0, -1.5, 0])
        self.say(mn.ReplacementTransform(note, step))
        last = tex(r"E[S_N]=\mu\sum_k P(N\ge k)=\mu\,E[N]", color=PEACH).move_to([0, -2.4, 0])
        self.say(mn.Write(last))
        calc = tex(rf"E[N]\,\mu=6\cdot\frac72={wald_mean()}", size=36, color=PEACH).move_to([0, 1.9, 0])
        self.say(mn.Succession(self.wipe(0.4), mn.Write(calc)))
        five = block(15, MINT).move_to([-3, 0, 0], mn.LEFT)
        five_label = txt("5 rolls × 3 = 15", 26, INK).move_to(five)
        self.say(mn.FadeIn(five, five_label))
        six = block(6, PEACH).next_to(five, mn.RIGHT, 0)
        six_label = txt("6", 26, INK).move_to(six)
        sim = txt(f"200,000 simulated games: {simulate_average():.2f}", 28, GHOST).move_to([0, -1.2, 0])
        self.say(mn.FadeIn(six, six_label, sim))
        dropped = txt("closing six not counted: 21 − 6 = 15", 30, PEACH).move_to([0, -2.0, 0])
        self.say(mn.FadeOut(six, six_label, sim), mn.FadeIn(dropped))
        peek = txt("stop just before the largest roll: not a stopping time", 30, INCORRECT).move_to(
            [0, 0.9, 0]
        )
        self.say(
            mn.FadeOut(five, five_label, dropped),
            mn.FadeIn(peek),
            mn.FadeIn(txt("Wald fails", 34, INCORRECT).move_to([0, 0, 0])),
        )

    def recap(self) -> None:
        points = [
            "Eve's law: inside spread + between spread",
            "Independent count: E[N]μ and E[N]σ² + μ²Var(N)",
            "Stopping time: E[S_N] = E[N]μ, mean only",
            "First ask: does the count depend on the draws?",
        ]
        rows = (
            mn.VGroup(*(txt(p, 32) for p in points))
            .arrange(mn.DOWN, aligned_edge=mn.LEFT, buff=0.4)
            .shift(mn.UP * 0.5)
        )
        more = txt("Page: worked variants and interview problems · Chapter nine drill", 26, PEACH).move_to(
            [0, -2.2, 0]
        )
        self.say(mn.Succession(self.wipe(0.4), mn.FadeIn(rows[0])))
        for row in rows[1:]:
            self.say(mn.FadeIn(row))
        self.say(mn.FadeIn(more))
