"""Step 24, Covariance and portfolios: the video for the page in this folder (see `script.md`)."""

import re
from fractions import Fraction
from functools import cache
from math import sqrt
from pathlib import Path

import numpy as np
from manim import (
    DOWN,
    RIGHT,
    UL,
    Arrow,
    Axes,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    MathTex,
    Rectangle,
    Text,
    VGroup,
    Write,
)
from video_style import GHOST, INK, LAVENDER, MINT, PEACH, PINK, LessonScene
from voice_track import script_lines

F = Fraction
SX, SY, RHO = F(1, 5), F(3, 10), F(1, 4)  # the question: volatilities 20% and 30%, correlation 0.25
SEED, CLOUD, PAIRS, WEIGHTS = 2026, 300, 200_000, [0, 0.25, 0.5, 0.75, 1]
COV = RHO * SX * SY


def port_var(w: F | float, rho: F = RHO) -> F | float:
    return w * w * SX * SX + (1 - w) ** 2 * SY * SY + 2 * w * (1 - w) * rho * SX * SY


def best_weight() -> F:
    return (SY * SY - COV) / (SX * SX + SY * SY - 2 * COV)


def vol(variance: F | float) -> float:
    return sqrt(float(variance))


def covs_with_portfolio(w: F) -> tuple[F, F]:
    return w * SX * SX + (1 - w) * COV, w * COV + (1 - w) * SY * SY


def days_var(n: int, rho: F, sd: int = 100) -> F:
    return sd * sd * (n + n * (n - 1) * rho)


def variance_ratio(n: int, rho: F) -> F:
    return (1 + (n - 1) * rho) / n


def cloud(rho: float) -> np.ndarray:
    """Seeded pairs in standard units, with correlation rho."""
    z = np.random.default_rng(SEED).standard_normal((CLOUD, 2))
    return np.column_stack([z[:, 0], rho * z[:, 0] + sqrt(1 - rho * rho) * z[:, 1]])


def sim_vols() -> list[float]:
    z = np.random.default_rng(SEED).standard_normal((PAIRS, 2))
    x, r = float(SX) * z[:, 0], float(RHO)
    y = float(SY) * (r * z[:, 0] + sqrt(1 - r * r) * z[:, 1])
    return [float(np.std(w * x + (1 - w) * y)) for w in WEIGHTS]


def tx(v: F) -> str:
    return str(v.numerator) if v.denominator == 1 else rf"\frac{{{v.numerator}}}{{{v.denominator}}}"


@cache
def numbers() -> dict[str, str]:
    w, (cx, cy) = best_weight(), covs_with_portfolio(best_weight())
    top, bot = SY * SY - COV, SX * SX + SY * SY - 2 * COV
    plain = {"sx2": SX * SX, "sy2": SY * SY, "cov": COV, "top": top, "bot": bot, "var": port_var(w)}
    plain |= {"cx": cx, "cy": cy, "v20": variance_ratio(20, F(3, 10))}
    out = {k: f"{float(v):g}" for k, v in plain.items()} | {"w": tx(w), "w1": tx(1 - w), "ratio": tx(SX / SY)}
    out |= {"wsq": r"\frac{9}{16}", "w1sq": r"\frac{1}{16}", "cw": r"\frac{6}{16}"}
    out |= {"vol": f"{100 * vol(port_var(w)):.2f}", "even": f"{100 * vol(port_var(F(1, 2))):g}"}
    out |= {"sd": f"{vol(days_var(5, F(1, 5))):g}", "isd": f"{vol(days_var(5, F(0))):.1f}"}
    out |= {"v20p": f"{20 * vol(variance_ratio(20, F(3, 10))):.2f}", "floor": f"{20 * sqrt(0.3):.2f}"}
    out |= {"sim": f"{100 * sim_vols()[3]:.1f}"}
    out |= {"C": r"\operatorname{Cov}", "V": r"\operatorname{Var}"}
    return out


def fill(tex: str) -> str:
    return re.sub(r"@(\w+)", lambda m: numbers()[m[1]], tex)


def label(text: str, x: float, y: float, colour: object = INK, size: int = 32) -> MathTex:
    return MathTex(fill(text), font_size=size, color=colour).move_to([x, y, 0])


def note(text: str, x: float, y: float, colour: object = INK, size: int = 32) -> Text:
    return Text(text, font_size=size, color=colour).move_to([x, y, 0])


def axes(xs: list[float], ys: list[float], length: float = 10) -> Axes:
    look = {"color": GHOST, "include_numbers": True, "font_size": 22}
    return Axes(x_range=xs, y_range=ys, x_length=length, y_length=4.4, axis_config=look).move_to([0, -0.4, 0])


# One line per script line: `@name` is a number from `numbers()`; flags: ! wipe the rows, # sweep the
# screen, * peach, ~ ghost, > beside the last row, $name calls a hook; " && " puts rows in one line.
QUESTION = r"""
~\text{reported on prep sites; the numbers are our own}
$stocks
$split
$ask
#\text{volatility}=\sqrt{@V\big(wX+(1-w)Y\big)}
~\text{step 20: }@V(X+Y)=@V(X)+@V(Y)+2E[AB]
*\rho=0.25\ne0:\ \text{the cross term stays}
*\text{first: how much do two returns move together?}
"""
INTUITION = r"""
$cloud
$pick
\text{cross term}=2\,E[AB]
$quarters_pos
$quarters_neg
*@C(X,Y)=E[AB]>0
$independent
\rho=\frac{@C(X,Y)}{\sigma_X\,\sigma_Y}
~\rho>0:\ \text{wider}\qquad\rho<0:\ \text{narrower}
"""
DERIVATION = r"""
#A=X-\mu_X,\quad B=Y-\mu_Y
*@C(X,Y)=E[AB]
AB=XY-\mu_YX-\mu_XY+\mu_X\mu_Y
E[AB]=E[XY]-\mu_X\mu_Y-\mu_X\mu_Y+\mu_X\mu_Y
*@C(X,Y)=E[XY]-E[X]\,E[Y] && ~\text{first term: 2D LOTUS (step 23)}
!*\text{independent}\Rightarrow E[XY]=E[X]E[Y]\Rightarrow@C=0 && ~\text{step 20's vanishing cross term}
!\text{distance of }aX+bY\text{ from its average: }aA+bB
*@C(aX+bY,Z)=a@C(X,Z)+b@C(Y,Z) && @C(Z,aX+bY)=a@C(Z,X)+b@C(Z,Y)
@C(W,W)=E[A^2]=@V(W)
!@V(aX+bY)=@C(aX+bY,\,aX+bY)
=a^2@V(X)+b^2@V(Y)
\quad+ab@C(X,Y)+ba@C(Y,X)
!@V(aX+bY)=a^2@V(X)+b^2@V(Y) && *\qquad+\,2ab@C(X,Y)
~a=b=1:\text{ step 20 with its cross term named; independent: last term }0
*b=-1:\ @V(X-Y)=@V(X)+@V(Y)-2@C(X,Y)
!@V(\sum_iX_i)=\sum_i@V(X_i) && \quad+\sum_{i\ne j}@C(X_i,X_j) && ~n\text{ variances, }n(n-1)\text{ covs}
!U=\frac{X}{\sigma_X},\quad V=\frac{Y}{\sigma_Y},\quad @C(U,V)=\rho
@V(U+V)=2+2\rho,\qquad@V(U-V)=2-2\rho
*-1\le\rho\le1
!P=wX+(1-w)Y && *@V(P)=w^2\sigma_X^2+(1-w)^2\sigma_Y^2 && \qquad+2w(1-w)\rho\sigma_X\sigma_Y
2w\sigma_X^2-2(1-w)\sigma_Y^2+2(1-2w)\rho\sigma_X\sigma_Y=0
!*w^*=\frac{\sigma_Y^2-\rho\sigma_X\sigma_Y}{\sigma_X^2+\sigma_Y^2-2\rho\sigma_X\sigma_Y}
~\text{bottom}=\text{coefficient of }w^2=@V(X-Y)>0:\ \text{a bowl}
"""
NUMBERS = r"""
#\sigma_X^2=@sx2,\qquad\sigma_Y^2=@sy2
@C=0.25\cdot0.2\cdot0.3=@cov
\text{top}=@sy2-@cov=@top
\text{bottom}=@sx2+@sy2-2(@cov)=@bot
*w^*=\frac{@top}{@bot}=@w,\qquad1-w^*=@w1
!@V=@wsq\,(@sx2)+@w1sq\,(@sy2)
\quad+@cw\,(@cov)=@var
*\sigma=\sqrt{@var}=@vol\% && ~\text{even split: }@even\%
$sim_dots
$sim_curve
"""
COVARIANCES = r"""
#@C(P,X)=@w@V(X)+@w1@C(X,Y)
=@w(@sx2)+@w1(@cov)=@cx
@C(P,Y)=@w(@cov)+@w1(@sy2)=@cy
~P=Y+w(X-Y)
~\frac{d@V}{dw}=2\big[@C(P,X)-@C(P,Y)\big]=0
*@V(P)=@C(P,P)=@w\,@C(P,X)+@w1@C(P,Y)=@var
#\sigma_X=\sigma_Y\Rightarrow\frac{\sigma^2-\rho\sigma^2}{2\sigma^2-2\rho\sigma^2}=\frac12
\rho=0\Rightarrow w:(1-w)=\frac{1}{\sigma_X^2}:\frac{1}{\sigma_Y^2}
\rho=\frac{\sigma_X}{\sigma_Y}=@ratio\Rightarrow w^*=1
*1-w^*=\frac{\sigma_X(\sigma_X-\rho\sigma_Y)}{\text{bottom}}<0\text{ when }\rho>@ratio:\ \text{short }Y
#*\text{two more uses: correlated days, many assets}
"""
DAYS = r"""
#X_1,\dots,X_5\ \text{jointly normal, }N(0,100^2)
\text{every pair: corr}=0.2
\text{5 variances}+20\text{ ordered pairs},\ @C=0.2\cdot100^2
@V=100^2(5+20\cdot0.2)=9\cdot100^2,\quad\text{sd}=@sd
*P(\text{total}<-300)=\Phi(-1)=0.1587
~\text{independent days: sd }@isd,\ P=0.0899\text{ (the trap)}
#n=20,\ \sigma=20\%,\ \rho=0.3,\ w_i=\frac{1}{20}
@V=\frac{1}{20^2}\left[20\,\sigma^2+20\cdot19\cdot0.3\,\sigma^2\right]
=\frac{1+19(0.3)}{20}\sigma^2
*=@v20\,\sigma^2,\quad20\%\sqrt{@v20}=@v20p\%
$floor_curve
$floor_line
"""
BACK = r"""
#@V=w^2(@sx2)+(1-w)^2(@sy2)
\quad+2w(1-w)(@cov)
*w^*=\frac{@top}{@bot}=@w,\ @V=@var,\ \sigma\approx@sim\%
~@C(P,X)=@C(P,Y)\qquad\text{short selling allowed?}
"""
RECAP = r"""
#*@C(X,Y)=E[XY]-E[X]E[Y]
\rho=\frac{@C(X,Y)}{\sigma_X\sigma_Y}\in[-1,1]
\text{independent}\Rightarrow@C=0
@V(aX+bY)=a^2@V(X)+b^2@V(Y)+2ab@C
n\text{ variables: }n\text{ variances}+n(n-1)\text{ covs}
!*w^*=\frac{\sigma_Y^2-\rho\sigma_X\sigma_Y}{\sigma_X^2+\sigma_Y^2-2\rho\sigma_X\sigma_Y}=@w,\ \sigma=@vol\%
~\text{split the money: covariance term, differentiate, check the covariances}
*\text{Page: interview problems, hat matches, which correlations can coexist}
*\text{Drill: joint distributions}
"""


SLOW = {40: 0.33, 81: 0.33}  # extra seconds where the 4K voice ran past its slot


class Covariance(LessonScene):
    def construct(self) -> None:
        self.title = Text("Covariance and portfolios", font_size=30, color=GHOST).to_corner(UL)
        self.add(self.title)
        self.rows, self.cx, self.o, self.said = VGroup(), 0.0, {}, -1
        self.spoken = script_lines(Path(__file__).parent)
        plan = [(QUESTION, 0, 34), (INTUITION, 3.9, 30), (DERIVATION, 0, 32), (NUMBERS, 0, 32)]
        plan += [(COVARIANCES, 0, 32), (DAYS, 0, 32), (BACK, 0, 32)]
        for script, cx, size in [*plan, (RECAP, 0, 28)]:
            self.cx = cx
            self.run(script, size)
        self.wait(0.5)

    def row(self, tex: str, colour: object, size: int, beside: bool) -> list[Write]:
        m = MathTex(fill(tex), font_size=size, color=colour)
        if beside:
            m.next_to(self.rows[-1], RIGHT, 0.1)
        elif len(self.rows):
            m.next_to(self.rows[-1], DOWN, 0.3).set_x(self.cx)
        else:
            m.move_to([self.cx, 2.8, 0])
        self.rows.add(m)
        return [Write(m)]

    def wipe(self) -> list[FadeOut]:
        old, self.rows = self.rows, VGroup()
        return [FadeOut(*old)] if len(old) else []

    def sweep(self) -> list[FadeOut]:
        self.rows = VGroup()
        rest = [m for m in self.mobjects if m is not self.title]
        return [FadeOut(*rest)] if rest else []

    def run(self, script: str, size: int = 34) -> None:
        for line in script.strip().splitlines():
            self.said += 1
            # long lines run past their slot: hold them
            hold = 0.9 if (w := len(self.spoken[self.said].split())) > 32 else 0.4 if w > 22 else 0.0
            self.say(*self.rows_for(line, size), hold=hold + SLOW.get(self.said, 0.0))

    def rows_for(self, line: str, size: int) -> list:
        anims, flags = [], {"!": self.wipe, "#": self.sweep}
        for part in line.split(" && "):
            colour, beside, text = INK, False, part
            while text and text[0] in "!#*~>$":
                flag, text = text[0], text[1:]
                if flag == "$":
                    return getattr(self, text)()
                anims += flags.get(flag, list)()
                colour = {"*": PEACH, "~": GHOST}.get(flag, colour)
                beside = beside or flag == ">"
            anims += self.row(text, colour, size, beside)
        return anims

    def stocks(self) -> list:
        cards = [
            note(f"Stock {n}\nvolatility {100 * s:g}%", x, 1.0, c, 36)
            for n, s, x, c in (("X", SX, -4.2, MINT), ("Y", SY, 4.2, LAVENDER))
        ]
        return [FadeIn(*cards, note(f"correlation {float(RHO):g}", 0, 1.0, INK, 36))]

    def split(self) -> list:
        bars = [
            Rectangle(width=wd, height=0.8, stroke_width=0).set_fill(c, 0.45).move_to([x, -0.9, 0])
            for wd, c, x in ((5, MINT, -1.5), (3, LAVENDER, 2.5))
        ]
        names = [label(t, x, -0.9, INK, 36) for t, x in ((r"w", -1.5), (r"1-w", 2.5))]
        return [
            FadeIn(*bars, *names, note("a negative share means selling that stock short", 0, -1.8, GHOST, 28))
        ]

    def ask(self) -> list:
        return [Write(note("Which split gives the lowest volatility, and how low?", 0, -2.8, PEACH, 40))]

    def at(self, z: np.ndarray) -> list[float]:
        return [-3.4 + 0.75 * float(z[0]), -0.4 + 0.75 * float(z[1]), 0]

    def dots(self, rho: float) -> VGroup:
        return VGroup(*(Dot(self.at(p), radius=0.05, color=MINT) for p in cloud(rho)))

    def cloud(self) -> list:
        cross = [
            Line([-6, -0.4, 0], [-0.8, -0.4, 0], color=GHOST),
            Line([-3.4, -2.9, 0], [-3.4, 2.3, 0], color=GHOST),
        ]
        names = [note("X", -0.55, -0.4, GHOST, 30), note("Y", -3.4, 2.6, GHOST, 30)]
        self.o["dots"] = self.dots(0.8)
        return [*self.sweep(), FadeIn(self.o["dots"], *cross, *names)]

    def pick(self) -> list:
        x, y = self.at(next(q for q in cloud(0.8) if q[0] > 1.3 and q[1] > 1.3))[:2]
        arrows = [
            Arrow([-3.4, -0.4, 0], [x, -0.4, 0], color=PEACH, buff=0),
            Arrow([x, -0.4, 0], [x, y, 0], color=LAVENDER, buff=0),
        ]
        names = [
            label("A", (x - 3.4) / 2, -0.85, PEACH, 30),
            label("B", x + 0.3, (y - 0.4) / 2, LAVENDER, 30),
        ]
        self.o["pick"] = VGroup(Dot([x, y, 0], radius=0.1, color=PEACH), *arrows, *names)
        return [FadeIn(self.o["pick"])]

    def quarters(self, spots: list[tuple[float, float, str]], colour: object) -> list:
        boxes = [
            Rectangle(width=2.6, height=2.6, stroke_width=0).set_fill(colour, 0.2).move_to([x, y, 0])
            for x, y, _ in spots
        ]
        return [
            FadeIn(*boxes, *(note(sign, x, y + (1.0 if y > 0 else -1.0), colour, 44) for x, y, sign in spots))
        ]

    def quarters_pos(self) -> list:
        return self.quarters([(-2.1, 0.9, "+"), (-4.7, -1.7, "+")], MINT)

    def quarters_neg(self) -> list:
        return self.quarters([(-4.7, 0.9, "−"), (-2.1, -1.7, "−")], PINK)

    def independent(self) -> list:
        old, self.o["dots"] = [self.o["dots"], self.o["pick"]], self.dots(0.0)
        return [FadeOut(*old), FadeIn(self.o["dots"]), *self.row(r"@C(X,Y)\approx0", PEACH, 30, False)]

    def sim_dots(self) -> list:
        self.o["axes"] = ax = axes([-0.25, 1.25, 0.25], [0.15, 0.4, 0.05])
        dots = [Dot(ax.c2p(w, v), radius=0.1, color=MINT) for w, v in zip(WEIGHTS, sim_vols(), strict=True)]
        names = [
            note("share w in the 20% stock", 0, -3.55, GHOST, 26),
            note("volatility", -5.8, 1.6, GHOST, 26),
        ]
        return [*self.sweep(), FadeIn(ax, *dots, *names)]

    def sim_curve(self) -> list:
        ax = self.o["axes"]
        curve = ax.plot(lambda w: vol(port_var(w)), x_range=[-0.25, 1.25], color=LAVENDER)
        low = Dot(ax.c2p(0.75, vol(port_var(F(3, 4)))), radius=0.12, color=PEACH)
        return [Create(curve), FadeIn(low, label(r"w=@w,\ \sigma\approx@sim\%", 0.2, 1.2, PEACH, 32))]

    def floor_curve(self) -> list:
        self.o["axes"] = ax = axes([0, 60, 10], [0.1, 0.21, 0.02])
        curve = ax.plot(lambda n: 0.2 * sqrt((1 + (n - 1) * 0.3) / n), x_range=[1, 60], color=LAVENDER)
        spot = Dot(ax.c2p(20, 0.2 * vol(variance_ratio(20, F(3, 10)))), radius=0.1, color=PEACH)
        names = [note("number of assets", 0, -3.35, GHOST, 26), note("volatility", -3.9, 2.0, GHOST, 26)]
        return [
            *self.sweep(),
            FadeIn(ax, curve, spot, label(r"20\text{ assets: }@v20p\%", 0.6, 1.4, PEACH, 30), *names),
        ]

    def floor_line(self) -> list:
        ax, y = self.o["axes"], 0.2 * sqrt(0.3)
        return [
            Create(Line(ax.c2p(0, y), ax.c2p(60, y), color=PEACH)),
            FadeIn(label(r"\text{floor }@floor\%", 4.0, -1.0, PEACH, 30)),
        ]
