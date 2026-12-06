from math import comb
from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_geometric_mean_and_variance_match_the_page() -> None:
    pmf = [(1 - 1 / 6) ** (k - 1) / 6 for k in range(1, 400)]
    mean = sum(k * q for k, q in enumerate(pmf, 1))
    variance = sum(k * k * q for k, q in enumerate(pmf, 1)) - mean**2
    assert round(mean, 6) == 6
    assert round(variance, 4) == 30


def test_pmfs_are_probabilities() -> None:
    assert sum(scene.binomial_pmf(10, 0.5)) == pytest.approx(1)
    assert sum(scene.poisson_pmf(4)) == pytest.approx(1, abs=1e-3)
    assert sum(scene.geometric_pmf(1 / 6)) < 1


def test_page_examples() -> None:
    assert round(comb(10, 5) / 2**10, 3) == 0.246
    assert scene.binomial_pmf(10, 0.5)[5] == pytest.approx(252 / 1024)
    assert round(scene.poisson_pmf(4)[0], 4) == 0.0183
    assert round(scene.at_least_two_sixes(), 4) == 0.5155
    assert round(scene.at_least_one_order(), 4) == 0.9502


def test_normal_bands_match_the_page() -> None:
    assert [round(scene.within(k), 3) for k in (1, 2, 3)] == [0.683, 0.954, 0.997]
    assert [f"{scene.within(k):.0%}" for k in (1, 2)] == ["68%", "95%"]


def test_simulated_waits_settle_near_six() -> None:
    assert abs(scene.waits(5000).mean() - 6) < 0.3
    assert len(scene.example_rolls()) <= 8
    assert scene.example_rolls()[-1] == 6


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
    assert len(script_lines(HERE)) == 42


def test_long_run_takes_twenty_rolls_ending_in_a_six() -> None:
    run = scene.long_run()
    assert len(run) == 20
    assert run[-1] == 6
    assert 6 not in run[:-1]


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
