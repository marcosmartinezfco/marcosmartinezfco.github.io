from fractions import Fraction
from math import asin, pi, sqrt
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = (HERE / "script.md").read_text()
F = Fraction
T = scene.texts()


def test_the_triangle() -> None:
    assert F(1, 2) == scene.REGION
    assert scene.density() == 2
    assert scene.marginal(F(0)) == 2
    assert scene.p_above(F(1, 2)) == F(1, 4)
    assert scene.mean_given() == F(1, 3)
    assert scene.tri(F(1, 2), F(1, 2)) == F(1, 8)
    assert scene.tri(F(1, 4), F(1, 4)) == F(1, 32)


def test_marginal_has_area_one() -> None:
    steps = 1000
    area = sum(scene.marginal(F(i, steps) + F(1, 2 * steps)) for i in range(steps)) / steps
    assert area == 1


def test_the_independence_corner() -> None:
    assert scene.p_both_above(F(3, 4)) == 0
    assert scene.p_above(F(3, 4)) == F(1, 16)
    assert scene.p_above(F(3, 4)) ** 2 == F(1, 256)


def test_dice_table() -> None:
    assert len(scene.dice()) == 36
    assert set(scene.dice().values()) == {1}
    assert scene.p_x_given_s(6, 10) == F(1, 3)
    assert {scene.p_s_given_x(7, x) for x in range(1, 7)} == {F(1, 6)}
    assert scene.p_s(7) == F(1, 6)
    assert scene.p_s(2) == F(1, 36)
    assert scene.p_s_given_x(2, 1) == F(1, 6)
    assert scene.p_s_given_x(2, 6) == 0


def test_average_gap_by_both_routes() -> None:
    assert scene.gap_tail(F(1, 4)) == F(9, 16)
    assert 1 - scene.gap_tail(F(1, 4)) == F(7, 16)
    assert scene.mean_gap() == F(1, 3) == scene.mean_gap_lotus()


def test_disk_marginal() -> None:
    assert abs(2 / pi * (0.5 * sqrt(0.75) + asin(0.5)) - scene.disk_closed()) < 1e-12
    assert round(scene.disk_closed(), 4) == 0.6090
    assert abs(scene.disk_closed() - (sqrt(3) / (2 * pi) + 1 / 3)) < 1e-12
    steps = 100_000
    riemann = sum(2 / pi * sqrt(1 - x * x) for x in (-0.5 + (i + 0.5) / steps for i in range(steps))) / steps
    assert abs(riemann - scene.disk_closed()) < 1e-6


def test_strip_and_lotus_steps() -> None:
    assert scene.lose_area() == F(1, 4)
    assert 1 - scene.lose_area() == F(3, 4)
    assert scene.strip_area() == F(1, 4)
    assert scene.lotus_outer() == F(1, 6)
    assert scene.mean_gap_lotus() == 2 * F(1, 6)
    assert scene.uniform_within(F(1, 2)) == F(1, 2)
    assert T["lose"].endswith(r"\frac{1}{4}")
    assert T["holds"].endswith(r"\frac{3}{4}")
    assert T["strip"].endswith(r"\frac{1}{4}")
    assert T["sixth"].endswith(r"\frac{1}{6}")
    assert T["lotus"].endswith(r"\frac{1}{3}")
    assert T["uni"].endswith("1/2")


def test_strip() -> None:
    assert scene.p_x_above_y_given_below_twice() == F(1, 3)


def test_texts_carry_the_computed_numbers() -> None:
    assert T["small"].endswith(r"\frac{1}{8}")
    assert T["quarter"].endswith(r"\frac{1}{4}")
    assert T["mean"].endswith(r"\frac{1}{3}")
    assert T["corner"].endswith(r"\frac{1}{16}")
    assert T["prod"].endswith(r"\frac{1}{256}")
    assert T["miss"].endswith(r"\frac{9}{16}")
    assert T["gap"].endswith(r"\frac{1}{3}")
    assert "0.6090" in T["disk"]
    assert T["third"].endswith(r"\frac{1}{3}")


def test_script_numbers_match_the_scene() -> None:
    for said in (
        "an eighth over a half is a quarter",
        "one over two hundred fifty-six",
        "one thirty-second",
        "one sixteenth",
        "nine sixteenths",
        "zero point six zero nine zero",
        "A quarter over three quarters: a third",
    ):
        assert said.lower() in SCRIPT.lower()


def test_numbers_match_the_page() -> None:
    for shown in (
        r"E[X \mid X + Y < 1] = \frac{1}{3}",
        r"\frac{1/8}{1/2} = \frac{1}{4}",
        r"\left(\tfrac{1}{16}\right)^2 = \tfrac{1}{256}",
        r"P\left(X > \tfrac{3}{4} \mid X + Y < 1\right)^2",
        r"P(|X - Y| < \frac{1}{4}) = 1 - \left(\frac{3}{4}\right)^2 = \frac{7}{16}",
        r"\frac{\sqrt{3}}{2\pi} + \frac{1}{3} = 0.6090",
        r"\frac{1}{4} + \frac{\ln 4}{4} = 0.5966",
        r"P(X > Y \mid X < 2Y) = \frac{1}{3}",
        r"\int_0^1 (1 - d)^2\,\mathrm{d}d = \frac{1}{3}",
        "P(X = 6 \\mid S = 10) = \\frac{1}{3}",
        r"P(S = 7 \mid X = x) = \frac{1}{6}",
        r"P(S = 2 \mid X = 1) = \frac{1}{6}",
        "the density is 2",
        r"the corner triangle with legs $\frac{1}{4}$, area $\frac{1}{32}$",
        r"the inner integral is $\frac{x^2}{2}$",
        r"$2 \int_0^1 \frac{x^2}{2}\,dx = 2 \cdot \frac{1}{6}$",
        r"the two corner triangles with legs $\frac{3}{4}$ give $P(|X - Y| > \frac{1}{4}) = \frac{9}{16}$",
        r"The disk has area $\pi$, so the joint density is $\frac{1}{\pi}$",
        r"above the $\frac{1}{2}$ a uniform $x$ on $(-1, 1)$ would give",
    ):
        assert shown in PAGE


def test_script_has_a_line_per_say() -> None:
    assert len(script_lines(HERE)) == 55


def test_scene_uses_only_palette_colours() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
