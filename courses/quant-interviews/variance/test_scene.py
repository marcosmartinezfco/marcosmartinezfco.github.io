from fractions import Fraction
from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_die_variance_matches_the_page() -> None:
    assert scene.mean(scene.die()) == Fraction(7, 2)
    assert sum(x * x * p for x, p in scene.die().items()) == Fraction(91, 6)
    assert scene.variance(scene.die()) == Fraction(35, 12)
    assert round(float(scene.variance(scene.die())), 2) == 2.92
    assert round(scene.sqrt(scene.variance(scene.die())), 2) == 1.71


def test_coin_variance_matches_the_page() -> None:
    assert scene.mean(scene.coin()) == Fraction(7, 2)
    assert scene.variance(scene.coin()) == Fraction(25, 4)  # 2.5 squared


def test_squared_distances_are_the_squares_in_the_picture() -> None:
    assert set(scene.squared_distances(scene.coin()).values()) == {Fraction(25, 4)}
    assert sorted(set(scene.squared_distances(scene.die()).values())) == [
        Fraction(1, 4),
        Fraction(9, 4),
        Fraction(25, 4),
    ]


def test_adding_and_scaling_match_the_page() -> None:
    assert scene.variance(scene.two_dice()) == Fraction(35, 6)
    assert round(float(scene.variance(scene.two_dice())), 2) == 5.83
    assert scene.variance(scene.doubled_die()) == Fraction(35, 3)
    assert round(float(scene.variance(scene.doubled_die())), 2) == 11.67
    assert scene.mean(scene.two_dice()) == scene.mean(scene.doubled_die()) == 7


def test_hundred_dice_match_the_page() -> None:
    assert scene.dice_sum_mean() == 350
    assert round(float(scene.dice_sum_variance()), 1) == 291.7
    assert round(scene.dice_sum_std(), 2) == 17.08


def test_simulated_totals_are_a_bell_at_350() -> None:
    sums = scene.dice_sums()
    assert sums.mean() == pytest.approx(350, abs=1)
    assert sums.std() == pytest.approx(17.08, abs=0.6)
    assert sum(scene.binned(scene.MANY).values()) == pytest.approx(1, abs=0.01)  # nothing falls off the chart


def test_script_has_the_six_lesson_sections() -> None:
    headings = [line for line in (HERE / "script.md").read_text().splitlines() if line.startswith("## ")]
    assert [h.split(". ", 1)[1] for h in headings] == [
        "The question",
        "Intuition",
        "Derivation",
        "Demonstration",
        "Back to the question",
        "Recap",
    ]
    assert len(script_lines(HERE)) == 29


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
