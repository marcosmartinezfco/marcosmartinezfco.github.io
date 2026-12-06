from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_podiums_and_teams_match_the_page() -> None:
    assert len(scene.podiums()) == 5 * 4 * 3 == 60
    assert len(scene.teams()) == comb(5, 3) == 10
    assert len(scene.podiums()) // factorial(3) == len(scene.teams())


def test_stars_and_bars_matches_the_page() -> None:
    assert scene.sharing_count(3, 5) == len(scene.arrangements(3, 5)) == 35
    assert scene.sharing_count(10, 3) == 66  # ten pound coins among three people
    assert scene.sharing_count(3, 2) == len(scene.arrangements(3, 2)) == 4
    assert all(sum(scene.shares(row)) == 3 for row in scene.arrangements(3, 5))


def test_full_house_matches_the_page() -> None:
    assert scene.full_house_steps() == [13, 4, 12, 6]
    assert scene.full_houses() == 3744
    assert scene.hands() == 2_598_960
    assert scene.full_house_chance() == Fraction(3744, 2_598_960)
    assert round(float(scene.full_house_chance()), 5) == 0.00144
    assert round(1 / scene.full_house_chance()) == 694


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
