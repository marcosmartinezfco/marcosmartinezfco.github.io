"""Step 26, The bivariate normal: the video for the page in this folder (see `script.md`)."""

from math import acos, asin, degrees, erf, exp, pi, sqrt
from pathlib import Path

import manim as mn
import numpy as np
from video_style import GHOST as GH
from video_style import INK as IN
from video_style import LAVENDER as LV
from video_style import MINT as MT
from video_style import PEACH as PK
from video_style import LessonScene
from voice_track import script_lines

LINES = script_lines(Path(__file__).parent)
RHO = 0.5
CX, CY, SC = -3.6, -0.15, 0.9  # the plane: centre and units per standard deviation
RX, RW, TOP = 3.5, 5.6, 3.4  # right-hand panel: centre x, width, top
BASE, BH, BK = -1.0, 5.0, 0.55  # the bells: baseline, height of one density unit, units per return unit
COLOURS = {"IN": IN, "GH": GH, "PK": PK, "MT": MT, "LV": LV}


def phi(z: float) -> float:
    return exp(-z * z / 2) / sqrt(2 * pi)


def big_phi(z: float) -> float:
    return 0.5 * (1 + erf(z / sqrt(2)))


def both_up(rho: float) -> float:
    return 0.25 + asin(rho) / (2 * pi)


def wedge_degrees(rho: float) -> float:
    return 180 - degrees(acos(rho))


def pair(rho: float, n: int, seed: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    x, z = np.random.default_rng(seed).standard_normal((2, n))
    return x, z, rho * x + sqrt(1 - rho**2) * z


def simulated_share(rho: float = RHO, n: int = 10**6, seed: int = 7) -> float:
    x, _, y = pair(rho, n, seed)
    return float(np.mean((x > 0) & (y > 0)))


def cond_sd(rho: float) -> float:
    return sqrt(1 - rho**2)


def p_below_zero_given(rho: float, x: float) -> float:
    return big_phi(-rho * x / cond_sd(rho))


def sum_variance(rho: float) -> float:
    return 2 + 2 * rho


def p_sum_above(rho: float, level: float = 2.0) -> float:
    return 1 - big_phi(level / sqrt(sum_variance(rho)))


def expected_max(rho: float) -> float:
    return sqrt((1 - rho) / pi)


def decimal(x: float, places: int = 4) -> str:
    return f"{x:.{places}f}"


def at(x: float, y: float) -> np.ndarray:
    return np.array([CX + SC * x, CY + SC * y, 0.0])


def words(text: str, point: np.ndarray, colour: object = GH, size: int = 22) -> mn.Text:
    return mn.Text(text, font_size=size, color=colour).move_to(point)


def make(item: tuple) -> mn.MathTex | mn.Text:
    text, colour, size = item
    return (
        mn.MathTex(text[1:], color=colour, font_size=size)
        if text[0] == "$"
        else mn.Text(text, color=colour, font_size=size)
    )


def dots(xs: np.ndarray, ys: np.ndarray, colour: object, keep: np.ndarray | None = None) -> mn.VGroup:
    ok = np.hypot(xs, ys) < 3.1
    ok = ok if keep is None else ok & keep
    return mn.VGroup(
        *(mn.Dot(at(a, b), radius=0.035, color=colour) for a, b in zip(xs[ok], ys[ok], strict=True))
    )


def sector(a0: float, a1: float, colour: object, opacity: float) -> mn.Polygon:
    angles = np.radians(np.linspace(a0, a1, 40))
    corners = [at(0, 0), *[at(3 * np.cos(a), 3 * np.sin(a)) for a in angles]]
    return mn.Polygon(*corners, color=colour, fill_opacity=opacity, stroke_width=0)


def axes(h: str, v: str) -> mn.VGroup:
    return mn.VGroup(mn.Line(at(-3.2, 0), at(3.2, 0), color=GH), mn.Line(at(0, -3.2), at(0, 3.2), color=GH),
                     words(h, at(3.5, 0)), words(v, at(0, 3.45)))  # fmt: skip


def tilt(rho: float, tag: str) -> dict[str, mn.VMobject]:
    th = degrees(acos(rho))
    c, s = np.cos(np.radians(th + 90)), np.sin(np.radians(th + 90))
    arc = mn.Arc(radius=0.8, start_angle=0, angle=np.radians(th), arc_center=at(0, 0), color=PK)
    mid = np.radians(th / 2)
    arrow = mn.Arrow(at(0, 0), at(2.3 * rho, 2.3 * sqrt(1 - rho**2)), buff=0, color=MT)
    return {
        "arrow" + tag: arrow,
        "angle" + tag: mn.VGroup(arc, words(f"{th:.0f}°", at(1.3, 0.55 * np.sin(mid) + 0.3), PK)),
        "half" + tag: mn.VGroup(sector(th - 90, th + 90, LV, 0.22),
                                mn.Line(at(-3 * c, -3 * s), at(3 * c, 3 * s), color=LV)),
        "wedge" + tag: mn.VGroup(sector(th - 90, 90, PK, 0.5), words(f"{wedge_degrees(rho):.0f}°",
                                 at(2.2 * np.cos(mid), 2.2 * np.sin(mid)), IN, 26)),
    }  # fmt: skip


def curve(mean: float, sd: float, colour: object, span: tuple = (-5, 5), shade: float = 0) -> mn.VMobject:
    a, b = span

    def point(u: float) -> np.ndarray:
        return np.array([CX + BK * u, BASE + BH * phi((u - mean) / sd) / sd, 0])

    if shade:
        corners = [[CX + BK * a, BASE, 0], *[point(u) for u in np.linspace(a, b, 40)], [CX + BK * b, BASE, 0]]
        return mn.Polygon(*corners, color=colour, fill_opacity=shade, stroke_width=0)
    return mn.ParametricFunction(point, t_range=[a, b, 0.05], color=colour, stroke_width=4)


def flag(u: float, label: str, colour: object, h: float = 2.4) -> mn.VGroup:
    x = CX + BK * u
    return mn.VGroup(
        mn.DashedLine([x, BASE, 0], [x, BASE + h, 0], color=colour),
        words(label, np.array([x, BASE + h + 0.25, 0]), colour),
    )


def tag(text: str, x: float, y: float, colour: object) -> mn.Text:
    return words(text, np.array([CX + x, BASE + y, 0]), colour)


def cell(i: int, j: int, colour: object, opacity: float) -> mn.Square:
    square = mn.Square(0.5, color=colour, fill_opacity=opacity, stroke_width=0)
    return square.move_to([CX - 1.25 + 0.5 * (i - 1), 1.9 - 0.5 * (j - 1), 0])


def plane_overlays() -> dict[str, mn.VMobject]:
    x, z, y = pair(RHO, 450, 5)
    both = (x > 0) & (y > 0)
    quad = mn.Polygon(at(0, 0), at(3, 0), at(3, 3), at(0, 3), color=PK, fill_opacity=0.22, stroke_width=0)
    rings = (mn.Circle(SC * r, color=GH, stroke_width=1.5).move_to(at(0, 0)) for r in (1, 2, 3))
    xy = {"xy_axes": axes("X", "Y"), "xy_dots": dots(x, y, GH), "xy_in": dots(x, y, PK, both)}
    xz = {"xz_axes": axes("X", "Z"), "xz_dots": dots(x, z, GH), "xz_in": dots(x, z, PK, both)}
    xz8 = {"xz_in8": dots(x, z, PK, 0.8 * x + 0.6 * z > 0)}
    shapes = {"rings": mn.VGroup(*rings), "halfx": sector(-90, 90, MT, 0.2)}
    shapes["xy_quad"] = mn.VGroup(quad, words("both up", at(1.5, 1.5), PK, 26))
    shapes["quarter"] = mn.VGroup(sector(0, 90, LV, 0.3), words("90°", at(1.3, 1.3), IN, 26))
    shapes["given"] = mn.VGroup(mn.DashedLine(at(1, -3), at(1, 3), color=PK), words("X = x", at(1, 3.3), PK))
    return {**xy, **xz, **shapes, **tilt(RHO, ""), **tilt(0.8, "8"), **xz8}


def bell_overlays() -> dict[str, mn.VMobject]:
    cond, tot = cond_sd(0.6), sqrt(sum_variance(RHO))
    ticks = [words(str(u), np.array([CX + BK * u, BASE - 0.35, 0])) for u in (-4, -2, 0, 2, 4)]
    return {
        "line": mn.VGroup(mn.Line([CX - 5 * BK, BASE, 0], [CX + 5 * BK, BASE, 0], color=GH), *ticks),
        "b_before": mn.VGroup(curve(0, 1, GH), tag("B before: mean 0, sd 1", 1.6, 2.4, GH)),
        "b_zero": flag(0, "B = 0", IN, 3.4),
        "b_after": mn.VGroup(curve(-1.2, cond, PK), tag("B now: mean -1.2, sd 0.8", -1.9, 2.95, PK)),
        "b_shade": curve(-1.2, cond, MT, (-5, 0), 0.4),
        "s_bell": mn.VGroup(curve(0, tot, PK), tag("X + Y: sd 1.732", 1.6, 1.7, PK)),
        "s_flag": flag(2, "2", IN, 1.0),
        "s_shade": curve(0, tot, PK, (2, 5), 0.5),
        "s_indep": mn.VGroup(curve(0, sqrt(2), GH), tag("independent: sd 1.414", -1.3, 1.9, GH)),
    }


def trap_overlays() -> dict[str, mn.VMobject]:
    x, _, _ = pair(0, 300, 11)
    s = np.where(np.random.default_rng(12).random(300) < 0.5, -1.0, 1.0)
    square = mn.Square(0.5, color=GH, stroke_width=1.5)
    spots = [(i, j) for i in range(6) for j in range(6)]
    grid = [square.copy().move_to([CX - 1.25 + 0.5 * i, 1.9 - 0.5 * j, 0]) for i, j in spots]

    def line(u: float, y: float = 0) -> np.ndarray:  # the maximum's number line
        return np.array([CX + 1.8 * u, y, 0])

    def dot(u: float, label: str, colour: object) -> list:
        return [mn.Dot(line(u), color=colour), words(label, line(u, -0.4), colour)]

    notes = [tag("D = 0: six doubles", 0, -0.4, MT), tag("S = 2: only 1, 1", 0, -0.9, PK)]
    dots3 = [*dot(-0.7, "Y", LV), *dot(0.7, "X", PK), *dot(0, "", MT)]
    labels = [words("average", line(0, 0.5), MT), words("half the gap", line(0.35, 1.2), PK)]
    arrow = mn.Arrow(line(0, 0.25), line(0.7, 0.25), buff=0, color=PK, tip_length=0.15)
    return {
        "dice": mn.VGroup(*grid, tag("die 1", 0, 3.5, GH), tag("die 2", -2.1, 1.4, GH)),
        "dice_hi": mn.VGroup(*(cell(i, i, MT, 0.4) for i in range(2, 7)), cell(1, 1, PK, 0.9), *notes),
        "trap": dots(x, s * x, GH),
        "trap0": dots(x, s * x, LV, s < 0),
        "maxline": mn.VGroup(mn.Line(line(-1.8), line(1.8), color=GH), *dots3, *labels, arrow),
    }


SHOW_TEXT = (  # the overlays on screen from each line on, until the next entry; "plane" is the X-Z plane
    "0 xy_axes; 1 xy_axes xy_quad; 2 xy_axes xy_quad xy_dots xy_in; 4 xy_axes xy_dots; 5 plane;"
    "7 plane rings; 8 plane rings quarter; 9 plane; 16 plane arrow; 17 plane arrow angle;"
    "18 plane arrow angle half; 19 plane arrow angle half halfx; 20 plane arrow angle half halfx wedge;"
    "25 plane arrow angle wedge xz_in; 26 plane arrow8 angle8 wedge8 xz_in8; 27 plane given;"
    "30 line b_before b_zero; 31 line b_before b_zero b_after; 32 line b_before b_zero b_after b_shade;"
    "33 plane; 36 line s_bell s_flag; 37 line s_bell s_flag s_shade; 38 line s_bell s_flag s_shade s_indep;"
    "39 maxline; 44 dice; 46 dice dice_hi; 48 plane rings; 49 xy_axes trap; 52 xy_axes trap trap0;"
    "53 plane arrow angle; 54 plane arrow angle rings; 55 plane arrow angle half wedge xz_in"
).replace("plane", "xz_axes xz_dots")
SHOW = {int(e.split()[0]): e.split()[1:] for e in SHOW_TEXT.split(";")}

# One panel per script line: items "colour [size] text" split by " | " ("$" starts maths, @name@ is a
# number); a line ending in " |" goes on.
D = decimal
NUMBERS = {"@ang@": "60", "@w@": "120", "@sim@": D(simulated_share(), 3), "@a8@": f"{degrees(asin(0.8)):.0f}"}
NUMBERS |= {"@w8@": f"{wedge_degrees(0.8):.0f}", "@p8@": D(both_up(0.8)), "@sd6@": D(cond_sd(0.6), 1)}
NUMBERS |= {"@pc@": D(p_below_zero_given(0.6, -2)), "@z@": D(2 / sqrt(3), 3), "@ps@": D(p_sum_above(RHO))}
NUMBERS |= {"@pi@": D(p_sum_above(0)), "@ez@": D(2 * phi(0)), "@em@": D(expected_max(RHO))}
NUMBERS |= {"@e0@": D(expected_max(0)), "@s75@": D(sqrt(0.75), 3)}
SHARED = {"@YB@": r"PK $Y = \rho X + \sqrt{1-\rho^2}\,Z", "@SV@": r"IN 32 $X+Y = 1.5X + 0.866Z"}
SHARED |= {"@MX@": r"PK 32 $\max(X,Y) = \frac{X+Y}{2} + \frac{|X-Y|}{2}"}
SHARED |= {"@DC@": r"IN 30 $S = X_1+X_2,\ D = X_1 - X_2", "@TR@": r"PK 42 $Y = S\,X"}
SHARED |= {"@TH@": r"PK 40 $\frac{@w@^\circ}{360^\circ} = \frac{1}{3}"}
PANELS = """
GH two stocks' daily returns | IN 32 $X,\\ Y\\ \\text{jointly normal, mean } 0 |
PK $\\text{correlation } \\rho = 0.5
PK 40 $P(X>0,\\ Y>0)\\,? | GH both up | GH if independent: 1/4
GH how much they move together | PK positive: more than 1/4?
IN 30 1. build Y from X + noise | PK 30 2. both up = an angle
PK 34 jointly normal | IN 30 $aX + bY\\ \\text{is normal, for every } a, b | GH 24 a cloud shaped like an oval
IN $X,\\ Z\\ \\text{independent} | GH standard normal: mean 0, sd 1 | PK X across, Z up
PK $f(x)\\,f(z) = \\frac{e^{-(x^2+z^2)/2}}{2\\pi} | GH 24 independent: densities multiply
IN $x^2 + z^2 = \\text{distance}^2 | PK same all round a circle | GH 24 no direction is special
PK 38 $P(\\text{wedge}) = \\frac{\\text{angle}}{360^\\circ} | MT $90^\\circ \\to \\frac{1}{4}
@YB@
@YB@ | IN 32 $\\rho = 0.5:\\ Y = 0.5X + @s75@Z
@YB@ | MT 30 $\\text{Var}(Y) = \\rho^2 + (1-\\rho^2) = 1 | GH 22 scaling squares, variances add (step 20)
@YB@ | MT 30 $\\text{Var}(Y) = 1 | PK $Y\\ \\text{is a standard normal} |
GH 22 sum of independent normals (step 19)
@YB@ | IN 32 $\\text{Cov}(X,Y) = \\rho\\,\\text{Var}(X) = \\rho | PK 38 $\\text{corr}(X,Y) = \\rho
IN 30 any jointly normal pair | IN 30 with standard margins | GH 22 (stated, not proved)
MT 30 scale never changes a sign | GH so only rho matters
IN 40 $(\\rho,\\ \\sqrt{1-\\rho^2}) | GH 28 $\\rho^2 + (1-\\rho^2) = 1:\\ \\text{an arrow}
PK $\\text{angle} = \\arccos\\rho = @ang@^\\circ | GH 24 Y = the dot's shadow on the arrow
LV $Y > 0:\\ \\text{the arrow's side} | GH 24 a half-plane tilted by that angle
MT 32 $X > 0:\\ \\text{right half} | LV 32 $Y > 0:\\ \\text{tilted half} | PK both up = the overlap
IN 32 $\\text{lines meet at } @ang@^\\circ | PK 38 $180^\\circ - @ang@^\\circ = @w@^\\circ
@TH@ | GH independent: 1/4
IN 40 $\\frac{\\pi - \\arccos\\rho}{2\\pi}
GH 30 $\\frac{\\pi - \\arccos\\rho}{2\\pi} | PK 42 $= \\frac{1}{4} + \\frac{\\arcsin\\rho}{2\\pi}
IN $\\rho = 0:\\ \\frac{1}{4} | IN $\\rho = 1:\\ \\frac{1}{2} | GH 24 the same stock twice
IN 28 $10^6\\ \\text{simulated days, fixed seed} | PK $\\text{share both up} \\approx @sim@ |
GH 30 $\\frac{1}{3} \\approx 0.333
IN 30 $\\rho = 0.8:\\ \\arcsin 0.8 \\approx @a8@^\\circ | IN 32 $\\text{wedge} \\approx @w8@^\\circ |
PK 40 $P = @p8@
PK 38 $\\text{learn } X = x | @YB@
GH 28 $\\text{learn } X = x | @YB@ | GH 24 Z is untouched: independent of X
PK 36 $Y \\mid X{=}x \\sim N\\!\\left(\\rho x,\\ 1-\\rho^2\\right) | GH the mean moves, the spread shrinks
IN 30 A: down 2 sd, correlation 0.6 | GH B: standardised, mean 0, sd 1
IN 32 $\\text{mean } 0.6 \\times (-2) = -1.2 | PK 36 $\\text{sd } \\sqrt{1-0.36} = @sd6@
IN $P(B<0) = \\Phi\\!\\left(\\frac{1.2}{0.8}\\right) | PK 38 $= \\Phi(1.5) = @pc@
PK 40 $P(X+Y>2)\\,? | GH sum of jointly normal: normal | IN so we need its variance
@SV@ | PK $\\text{Var} = 2.25 + 0.75 = 3
@SV@ | PK $\\text{Var} = 3 = 1 + 1 + 2(0.5) | GH 24 Var X + Var Y + 2 Cov (step 24)
IN 36 $X+Y \\sim N(0,\\ 3) | PK $\\text{sd } \\sqrt{3} = 1.732 | IN $\\frac{2}{\\sqrt{3}} = @z@
PK 38 $1 - \\Phi(1.155) = @ps@ | GH about 12 percent
GH $\\text{independent: } @pi@ | IN correlation fattens the tail
@MX@
@MX@ | MT 30 $E\\!\\left[\\frac{X+Y}{2}\\right] = 0 | IN 30 $\\text{Var}(X-Y) = 1 + 1 - 2\\rho = 1
IN 32 $E|Z| = \\text{call} + \\text{put} = 2\\varphi(0) | GH 22 step 19
IN $E|Z| = @ez@ | PK 36 $E[\\max] = \\frac{1}{\\sqrt{2\\pi}} = @em@
PK 40 $E[\\max] = \\sqrt{\\frac{1-\\rho}{\\pi}} | GH 32 $\\rho = 0:\\ @e0@
PK 30 uncorrelated is not independent | @DC@ | GH 24 two dice
@DC@ | PK 28 $\\text{Cov}(S,D) = \\text{Var}(X_1) - \\text{Var}(X_2) = 0
PK 36 $P(S=2,\\ D=0) = \\frac{1}{36} | GH 24 the roll 1, 1
GH 30 $P(S=2,\\ D=0) = \\frac{1}{36} |
IN 30 $P(S=2)\\,P(D=0) = \\frac{1}{36}\\cdot\\frac{6}{36} = \\frac{1}{216}
IN 30 $\\text{jointly normal:} | MT 28 uncorrelated  =>  independent | PK 36 $\\rho = 0:\\ Y = Z
@TR@ | IN 28 $S = \\pm 1\\ \\text{fair, independent of } X | GH 24 X standard normal
@TR@ | MT 28 Y is standard normal too | IN $E[XY] = E[S]\\,E[X^2] = 0 | PK 28 uncorrelated
@TR@ | IN $|Y| = |X|\\ \\text{always} | PK 30 dependent
MT 32 not jointly normal | PK 38 $P(X+Y=0) = \\frac{1}{2} | GH 24 a normal is never exactly 0
PK 38 $Y = 0.5X + 0.866Z | GH half X + root 3 over 2 of Z
GH 30 $Y = 0.5X + 0.866Z | IN 30 same in every direction | PK 30 a probability is an angle
@TH@ | GH half-planes 60° apart
"""
CARDS = [
    "PK 32 $Y = \\rho X + \\sqrt{1-\\rho^2}\\,Z,\\ \\ P(\\text{both up}) = "
    "\\frac14 + \\frac{\\arcsin\\rho}{2\\pi}",
    "IN $\\rho = \\frac{1}{2}:\\ \\frac{1}{3},\\ \\ \\ Y \\mid X{=}x \\sim N(\\rho x,\\ 1-\\rho^2)",
    "IN $\\text{Var}(X{+}Y) = \\text{Var}X + \\text{Var}Y + 2\\,\\text{Cov}",
    "IN uncorrelated is not independent in general, but is if jointly normal; Y = SX the trap",
    "GH drill: wedge, conditional, sum, max, trap, timed set",
]


def parse(spec: str) -> list[tuple]:
    for key, value in {**SHARED, **NUMBERS}.items():  # shared items hold numbers too, so they come first
        spec = spec.replace(key, value)
    items = []
    for part in spec.split(" | "):
        colour, _, rest = part.partition(" ")
        colour, rest = (colour, rest) if colour in COLOURS else ("IN", part)
        head, _, tail = rest.partition(" ")
        size, text = (int(head), tail) if head.isdigit() else (34 if rest[0] == "$" else 26, rest)
        items.append((text, COLOURS[colour], size))
    return items


def panels() -> list[list[tuple]]:
    return [parse(line) for line in PANELS.strip().replace(" |\n", " | ").splitlines()]


def hold_for(line: str) -> float:
    n = len(line.split())
    return 0.9 if n >= 28 else 0.4 if n >= 22 else 0.0


class BivariateNormal(LessonScene):
    def construct(self) -> None:
        self.shapes = {**plane_overlays(), **bell_overlays(), **trap_overlays()}
        self.add(mn.Text("The bivariate normal", font_size=30, color=GH).to_corner(mn.UL))
        self.on: tuple[str, ...] = ()
        self.items: dict[tuple, mn.Mobject] = {}
        for i, items in enumerate(panels()):
            self.step(i, items)
        self.recap(len(panels()))

    def step(self, i: int, items: list[tuple]) -> None:
        now = SHOW.get(i, self.on)
        gone = [mn.FadeOut(self.shapes[n]) for n in self.on if n not in now]
        came = [mn.FadeIn(self.shapes[n]) for n in now if n not in self.on]
        keys = {(slot, item[0]): (slot, item) for slot, item in enumerate(items)}
        gone += [mn.FadeOut(self.items.pop(k)) for k in list(self.items) if k not in keys]
        for key, (slot, item) in keys.items():
            if key not in self.items:
                mob = make(item)
                mob.scale_to_fit_width(min(mob.width, RW))
                self.items[key] = mob.move_to([RX, TOP - 0.5 - slot * 1.05, 0])
                came.append(mn.FadeIn(self.items[key]))
        self.on = now
        plan = [*gone, *came]
        if len(gone) > 4:  # a clear-out: fade the old picture first, then bring in the new
            plan = [mn.Succession(mn.AnimationGroup(*gone, run_time=0.3), mn.AnimationGroup(*came))]
        self.say(*plan, hold=hold_for(LINES[i]))

    def recap(self, first: int) -> None:
        cards = (
            mn.VGroup(*(make(parse(x)[0]) for x in CARDS)).arrange(mn.DOWN, buff=0.35).move_to([0, 0.2, 0])
        )
        shown = [self.shapes[n] for n in self.on] + list(self.items.values())
        self.say(
            mn.Succession(mn.FadeOut(*shown, run_time=0.3), mn.FadeIn(cards[0])), hold=hold_for(LINES[first])
        )
        for k, card in enumerate(cards[1:], start=1):
            self.say(mn.FadeIn(card), hold=hold_for(LINES[first + k]))
        self.wait(1)
