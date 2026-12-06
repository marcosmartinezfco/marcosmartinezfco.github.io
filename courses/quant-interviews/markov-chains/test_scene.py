from pathlib import Path

import numpy as np
import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


@pytest.mark.parametrize(("pattern", "flips"), [("HH", 6), ("HT", 4), ("HHH", 14)])
def test_expected_flips_match_the_page(pattern: str, flips: int) -> None:
    assert scene.expected_steps(scene.PATTERNS[pattern])[0] == pytest.approx(flips)


def test_first_step_equations_match_the_page() -> None:
    assert scene.reduced_equation() == (1.5, 0.75)
    assert scene.expected_steps(scene.PATTERNS["HH"]) == pytest.approx([6, 4])


def test_stacked_equations_are_the_rows_of_the_matrix_form() -> None:
    m = np.eye(2) - scene.PATTERNS["HH"]
    assert m.tolist() == [[0.5, -0.5], [-0.5, 1.0]]
    assert m @ scene.expected_steps(scene.PATTERNS["HH"]) == pytest.approx([1, 1])


def test_ht_equations() -> None:
    assert scene.expected_steps(scene.PATTERNS["HT"]) == pytest.approx([4, 2])


def test_example_run_ends_in_two_heads() -> None:
    flips = scene.run_flips(22)
    assert flips.endswith("HH")
    assert scene.states_visited(flips)[-1] == 2
    assert len(flips) <= 8


def test_running_average_settles_near_six() -> None:
    mean = scene.running_mean()
    assert abs(mean[-1] - 6) < 0.3
    assert mean[9:].max() < 10  # the plotted part fits the axes


def test_gamblers_ruin_matches_the_page() -> None:
    assert scene.START * 10 == scene.GOAL * 3
    assert scene.ruin_bets() == 21


def test_walk_ends_at_a_wall() -> None:
    fortune = scene.walk()
    assert fortune[0] == 3
    assert fortune[-1] in (0, 10)
    assert all(0 < f < 10 for f in fortune[1:-1])
    assert np.abs(np.diff(fortune)).max() == 1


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
    assert len(script_lines(HERE)) == 41


def test_long_run_takes_sixteen_flips_to_two_heads() -> None:
    flips = scene.long_run()
    assert len(flips) == 16
    assert flips.endswith("HH")
    assert "HH" not in flips[:-1]


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
