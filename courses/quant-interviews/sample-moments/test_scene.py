import math
from fractions import Fraction
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())


def test_four_draws_sum_of_squares_and_variances() -> None:
    assert scene.mean(scene.DATA) == 3
    assert scene.sum_sq(scene.DATA, scene.mean(scene.DATA)) == 34
    assert scene.sum_sq(scene.DATA, scene.TRUE_MEAN) == 38  # the picture's pretend true mean
    assert scene.sum_sq(scene.DATA, 3) / 3 == Fraction(34, 3)
    assert round(float(Fraction(34, 3)), 2) == 11.33
    assert scene.sum_sq(scene.DATA, 3) / 4 == Fraction(17, 2) == 8.5


def test_the_split_holds_on_the_draws() -> None:
    around_mu = scene.sum_sq(scene.DATA, scene.TRUE_MEAN)
    assert around_mu == scene.sum_sq(scene.DATA, 3) + scene.split_gap() == 34 + 4
    assert sum(x - 3 for x in scene.DATA) == 0


def test_two_dice_average_both_versions() -> None:
    assert scene.die_variance() == Fraction(35, 12)
    assert scene.dice_average(2) == Fraction(35, 24)
    assert scene.dice_average(1) == Fraction(35, 12) == scene.die_variance()
    assert scene.dice_average(2) == scene.die_variance() * Fraction(2 - 1, 2)
    assert sum(scene.pair_ss(a, a) for a in scene.DICE) == 0


def test_sd_of_sixty_returns() -> None:
    assert round(scene.sd_of_average(), 3) == 0.129
    assert math.isclose(scene.sd_of_average(), 1 / math.sqrt(60))


def test_no_demeaning_and_demeaning_factors() -> None:
    assert scene.no_demean_factor() == Fraction(401, 400)
    assert float(scene.no_demean_factor() - 1) == 0.0025  # a quarter of a percent high
    assert scene.demean_factor() == Fraction(19, 20)
    assert float(1 - scene.demean_factor()) == 0.05  # five percent low


def test_numbers_match_the_page() -> None:
    for shown in (
        r"\frac{35}{24}",
        r"\frac{35}{12}",
        r"\frac{34}{3}",
        r"\frac{17}{2}",
        r"\frac{401}{400}",
        r"\frac{19}{20}",
    ):
        assert shown in PAGE
    assert "2, $-1$, 4 and 7" in PAGE
    assert "$1 + 16 + 1 + 16 = 34$" in PAGE
    assert "0.129" in PAGE
    assert r"\frac{35}{6}" in PAGE
    assert "Pretend the true mean is 2" in PAGE
    assert r"$38 = 34 + 4 \cdot (3 - 2)^2$" in PAGE


def test_script_numbers_match_the_scene() -> None:
    text = (HERE / "script.md").read_text()
    for said in (
        "thirty-four over three",
        "eleven point three three",
        "seventeen over two",
        "thirty-five over twenty-four",
        "thirty-five over twelve",
        "zero point one two nine percent",
        "four hundred and one over four hundred",
        "still dividing by n averages nineteen over twenty of sigma squared: five percent low",
        "thirty-eight equals thirty-four plus four times three minus two, squared, which is one",
        "squared difference averages thirty-five over six",
        "Jensen's inequality, in chapter ten",
        "estimators and tests lesson",
    ):
        assert said in text


def test_script_has_a_line_per_say() -> None:
    assert len(script_lines(HERE)) == 53


def test_scene_uses_only_palette_colours() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_captions_say_what_the_numbers_are() -> None:
    texts = scene.texts()
    assert texts["high_note"].startswith("0.25% high")
    assert texts["low_note"].endswith("5% low")


def test_dice_difference_route() -> None:
    assert 2 * scene.die_variance() == Fraction(35, 6)
    assert scene.dice_average(1) == Fraction(35, 6) / 2
    assert scene.split_gap() == 4 * (3 - scene.TRUE_MEAN) ** 2
