from fractions import Fraction
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_fair_die_averages_three_and_a_half() -> None:
    assert scene.expected_value(scene.fair_die()) == Fraction(7, 2)
    assert Fraction(21, 6) == Fraction(7, 2)


def test_loaded_die_averages_four_and_a_half() -> None:
    loaded = scene.loaded_die()
    assert sum(loaded.values()) == 1
    assert scene.expected_value(loaded) == Fraction(9, 2)


def test_casino_game_loses_fifty_pence() -> None:
    assert scene.expected_profit() == Fraction(-1, 2)
    assert scene.expected_profit(stake=Fraction(7, 2)) == 0


def test_running_average_settles_near_the_mean() -> None:
    average = scene.running_average()
    assert abs(average[-1] - 3.5) < 0.1
    assert average.min() >= 1
    assert average.max() <= 6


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
    assert len(script_lines(HERE)) == 27


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
