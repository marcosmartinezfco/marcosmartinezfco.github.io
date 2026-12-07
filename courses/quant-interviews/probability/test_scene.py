from fractions import Fraction
from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


@pytest.mark.parametrize(("people", "chance"), [(22, 0.4757), (23, 0.5073), (30, 0.7063), (100, 0.9999997)])
def test_birthday_numbers_match_the_page(people: int, chance: float) -> None:
    assert round(scene.birthday_match(people), 7 if people == 100 else 4) == chance


def test_pairs_shortcut_matches_the_page() -> None:
    assert r"\approx 0.500" in (HERE / "page.mdx").read_text()
    assert round(scene.half_pairs(), 3) == 252.999
    assert round(scene.half_pairs(), 1) == 253.0
    assert scene.ROOM * (scene.ROOM - 1) // 2 == 253
    assert round(scene.pair_shortcut(23), 3) == 0.5
    assert scene.pair_shortcut(22) < 0.5 < scene.pair_shortcut(23)
    assert scene.birthday_match(22) < 0.5 < scene.birthday_match(23)


def test_two_cards_match_the_page() -> None:
    assert scene.two_cards() == (2652, 12, Fraction(1, 221))


def test_seven_has_six_of_thirty_six_pairs() -> None:
    assert scene.sum_ways(7) == 6
    assert sum(scene.sum_ways(s) for s in range(2, 13)) == 36


def test_multisets_are_not_equally_likely() -> None:
    ways = [scene.multiset_ways(c) for c in ((3, 0, 0), (2, 1, 0), (1, 1, 1))]
    assert ways == [1, 3, 6]
    assert 3 * 1 + 6 * 3 + 1 * 6 == 27  # three of the first kind, six of the second, one of the third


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
    assert len(script_lines(HERE)) == 36


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
