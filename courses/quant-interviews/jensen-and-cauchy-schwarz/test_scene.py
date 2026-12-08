import math
from fractions import Fraction
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = (HERE / "script.md").read_text()


def test_two_dice() -> None:
    assert scene.die_variance() == Fraction(35, 12)
    assert round(scene.sigma(), 3) == 1.708
    assert scene.diff_counts() == {0: 6, 1: 10, 2: 8, 3: 6, 4: 4, 5: 2}
    assert sum(d * c for d, c in scene.diff_counts().items()) == 70
    assert scene.mean_abs_diff() == Fraction(35, 18)
    assert round(scene.mean_s(), 3) == 1.375
    assert math.isclose(scene.mean_s(), 35 / (18 * math.sqrt(2)))
    assert scene.mean_s() < scene.sigma()


def test_normal_ratios() -> None:
    assert round(scene.c4(5), 2) == 0.94
    assert round(scene.c4(30), 3) == 0.991
    assert 1 - scene.c4(5) > 0.05
    assert 1 - scene.c4(30) < 0.01


def test_reciprocals() -> None:
    assert (scene.mean_reciprocal(), scene.reciprocal_mean()) == (Fraction(49, 120), Fraction(2, 7))
    assert round(float(scene.mean_reciprocal()), 3) == 0.408
    assert round(float(scene.reciprocal_mean()), 3) == 0.286
    assert Fraction(1, 3) < Fraction(1, 2)  # E[1/X] >= 1/E[X] with E[X] = 2


def test_volatility_drag() -> None:
    assert round(scene.log_mean(), 3) == -0.144
    assert round(scene.five_ups(), 3) == 0.237
    assert scene.share_above() == Fraction(11, 64)
    assert round(float(scene.share_above()), 3) == 0.172
    assert sum(scene.path_counts().values()) == 1024
    assert sum(scene.path_counts()[k] for k in range(7, 11)) == 120 + 45 + 10 + 1 == 176
    assert (Fraction(3, 2) + Fraction(1, 2)) / 2 == 1


def test_option_and_lognormal() -> None:
    assert (scene.call_pay(80, 120), scene.call_at(80, 120)) == (10, 0)
    assert (scene.call_pay(90, 110), scene.call_at(90, 110)) == (5, 0)
    assert round(scene.lognormal_mean(), 4) == 1.0202


def test_opening_picture() -> None:
    assert (1 + 25) // 2 == 13
    assert 3**2 == 9
    assert 13 - 9 == 4 == ((1 - 3) ** 2 + (5 - 3) ** 2) / 2
    for shown in (
        "$X = 1$ or 5 with equal chance has $E[X] = 3$",
        r"\frac{1 + 25}{2} = 13",
        "against $g(3) = 9$",
    ):
        assert shown in PAGE
    assert "gap 4 is $\\operatorname{Var}(X)$" in PAGE
    assert "independently of other years" in PAGE


def test_cauchy_schwarz_numbers() -> None:
    assert scene.cov_bound() == 6
    assert round(7 / 6, 3) > 1
    assert scene.mean_abs_dev_die() == Fraction(3, 2) < scene.sigma()


def test_numbers_match_the_page() -> None:
    for shown in (
        r"\frac{35}{12}", "1.708", "1.375", "0.94", "0.991", r"\frac{49}{120}", "0.408",
        r"\frac{2}{7}", "0.286", "-0.144", "0.237", r"\frac{11}{64}", "0.172", "1.0202",
        "7 over 6", "1.5", "2.1", "1.9", r"\frac{35}{18\sqrt{2}}",
    ):  # fmt: skip
        assert shown in PAGE, shown


def test_script_numbers_match_the_scene() -> None:
    for said in (
        "thirty-five over twelve",
        "one point seven zero eight",
        "one point three seven five",
        "thirty-five over eighteen root two",
        "zero point nine four",
        "zero point nine nine one",
        "forty-nine over one hundred twenty",
        "zero point four zero eight",
        "two sevenths",
        "zero point two eight six",
        "minus zero point one four four",
        "zero point two three seven",
        "eleven over sixty-four",
        "one hundred seventy-six",
        "independently of other years",
        "where a is the average of Y squared",
        "the mean absolute deviation, squared",
        "zero point one seven two",
        "one point zero two zero two",
        "Step twenty-two said",
        "Step twenty-seven's",
        "Step twenty-four got this",
        "mean absolute deviation from the average of two point one percent",
        "one point nine percent",
    ):
        assert said in SCRIPT, said


def test_script_has_a_line_per_say() -> None:
    assert len(script_lines(HERE)) == 68
    assert all(len(line.split()) <= 40 for line in script_lines(HERE))


def test_scene_uses_only_palette_colours() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
