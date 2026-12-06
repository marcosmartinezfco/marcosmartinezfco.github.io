from fractions import Fraction
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_triangle_chance_matches_the_page() -> None:
    assert scene.corner_area() == Fraction(1, 8)
    assert scene.triangle_chance() == Fraction(1, 4)


def test_triangle_rule_on_known_sticks() -> None:
    assert scene.makes_triangle(0.4, 0.7)
    assert not scene.makes_triangle(0.1, 0.2)  # one piece is 0.8
    assert scene.makes_triangle(0.7, 0.4)  # the order of the breaks does not matter


def test_simulated_sticks_land_near_a_quarter() -> None:
    share = scene.triangle_share(scene.broken_sticks())
    assert len(scene.broken_sticks()) == 800
    assert abs(share - 0.25) < 0.03


def test_duel_matches_the_page() -> None:
    now, other, restart = scene.duel_split()
    assert (now, other, restart) == (Fraction(1, 6), Fraction(5, 36), Fraction(25, 36))
    assert now + other + restart == 1
    assert scene.alice_chance() == Fraction(6, 11)
    assert round(float(scene.alice_chance()), 3) == 0.545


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
    assert len(script_lines(HERE)) == 34


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
