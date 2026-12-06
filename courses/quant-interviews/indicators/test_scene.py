from fractions import Fraction
from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


@pytest.mark.parametrize("n", [3, 50, 100])
def test_expected_matches_is_one_for_any_number_of_hats(n: int) -> None:
    assert scene.expected_matches(n) == 1


def test_simulated_matches_average_one() -> None:
    for n in (scene.SMALL, scene.LARGE):
        assert scene.matches(n).mean() == pytest.approx(1, abs=0.08)


def test_three_hats_never_match_exactly_two() -> None:
    counts = scene.matches(scene.SMALL)
    assert set(counts) == {0, 1, 3}


def test_the_single_shuffle_shown_has_some_lights_on() -> None:
    lit = scene.one_shuffle()
    assert 0 < len(lit) <= 6
    assert all(0 <= i < scene.HATS for i in lit)


def test_coupon_collector_matches_the_page() -> None:
    assert scene.coupon_stages() == [
        Fraction(6, 6),
        Fraction(6, 5),
        Fraction(6, 4),
        Fraction(6, 3),
        Fraction(6, 2),
        Fraction(6, 1),
    ]
    assert scene.coupon_total() == Fraction(147, 10)
    assert float(scene.coupon_total()) == pytest.approx(14.7)


def test_fifty_hats_mostly_give_zero_to_two_matches() -> None:
    share = scene.shares(scene.matches(scene.LARGE))
    assert sum(share[k] for k in (0, 1, 2)) > 0.9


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
    assert len(script_lines(HERE)) == 32


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
