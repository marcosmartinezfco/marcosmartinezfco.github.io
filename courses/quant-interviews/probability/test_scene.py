from fractions import Fraction
from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_at_least_one_six_matches_the_page() -> None:
    assert scene.at_least_one_six() == Fraction(11, 36)
    assert round(float(scene.at_least_one_six()), 3) == 0.306


def test_eleven_pairs_have_a_six() -> None:
    assert scene.pairs_with_a_six() == 11
    assert len(scene.pairs()) == 36


@pytest.mark.parametrize(("people", "chance"), [(22, 0.476), (23, 0.507)])
def test_birthday_numbers_match_the_page(people: int, chance: float) -> None:
    assert round(scene.birthday_match(people), 3) == chance


def test_share_of_sixes_settles_near_a_sixth() -> None:
    share = scene.share_of_sixes()
    assert abs(share[-1] - 1 / 6) < 0.01
    assert share[scene.FIRST_SHOWN - 1 :].max() < 0.5  # the plotted part fits the axes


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
    assert len(script_lines(HERE)) == 35


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
