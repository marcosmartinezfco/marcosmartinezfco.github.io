from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_best_rule_and_price_match_the_page() -> None:
    assert scene.best_k() == 3
    assert scene.price(3) == pytest.approx(4.25)
    assert max(scene.price(k) for k in range(7)) == scene.price(3)


def test_variance_matches_the_page() -> None:
    assert scene.second_moment() == pytest.approx(245 / 12)
    assert round(scene.variance(), 2) == 2.35
    assert round(scene.variance() ** 0.5, 2) == 1.53
    assert round(scene.plain_variance(), 2) == 2.92
    assert scene.plain_variance() == pytest.approx(scene.fresh_square() - 3.5**2)


def test_squares_behind_the_second_moment() -> None:
    assert scene.kept_squares() == 16 + 25 + 36
    assert round(scene.fresh_square() * 6) == 91


def test_two_rerolls_match_the_page() -> None:
    assert scene.two_rerolls() == pytest.approx(14 / 3)
    assert round(scene.two_rerolls(), 2) == 4.67


def test_simulated_games_settle_on_the_price() -> None:
    mean = scene.running_mean()
    assert abs(mean[-1] - 4.25) < 0.1
    assert mean[49:].min() > 3  # the plotted part fits the axes
    assert mean[49:].max() < 5


def test_script_has_the_four_project_sections() -> None:
    headings = [line for line in (HERE / "script.md").read_text().splitlines() if line.startswith("## ")]
    assert [h.split(". ", 1)[1] for h in headings] == ["Goal", "Method", "Result", "What it means"]
    assert len(script_lines(HERE)) == 27


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
