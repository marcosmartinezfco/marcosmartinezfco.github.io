from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = (HERE / "page.mdx").read_text()
DICE = scene.dice_dist(100)


def test_dice_sum_moments_match_the_page() -> None:
    mean, sd = scene.moments(DICE)
    assert round(mean, 6) == 350
    assert round(sd**2, 1) == 291.7
    assert round(sd, 2) == 17.08
    assert round(sd, 1) == 17.1
    assert round(sd**2) == 292


def test_dice_tail_matches_the_page() -> None:
    assert round(scene.z_of(DICE, 370.5), 4) == 1.2004
    assert round(scene.tail(scene.z_of(DICE, 370.5)), 4) == 0.1150
    assert round(scene.exact_above(DICE, 370), 4) == 0.1152
    assert round(scene.z_of(DICE, 370), 2) == 1.17
    assert round(scene.tail(scene.z_of(DICE, 370)), 4) == 0.1208
    assert all(s in PAGE for s in ("0.1150", "0.1152", "0.1208", "370.5", "1.2004", "350", "291.7", "17.08"))
    assert all(s in PAGE for s in ("0.0179", "0.0228", "3,458", "18{,}000", "9.95", "9.85"))
    assert all(s in PAGE for s in ("0.370", "0.366", "0.264", "0.308", "0.473", "0.480"))


def test_even_odd_game_matches_the_page() -> None:
    game = scene.binom_dist(100, 0.5)
    assert scene.moments(game) == pytest.approx((50, 5))
    assert round(scene.z_of(game, 39.5), 1) == -2.1
    assert round(scene.tail(2.1), 4) == 0.0179
    assert round(scene.exact_below(game, 40), 4) == 0.0176
    assert scene.z_of(game, 40) == pytest.approx(-2)
    assert round(scene.tail(2), 4) == 0.0228
    assert pytest.approx(1.3, abs=0.03) == 0.0228 / 0.0176


def test_sample_size_matches_the_page() -> None:
    assert round(scene.trades(0.30, 0.01), 1) == 3457.4
    assert int(scene.trades(0.30, 0.01)) + 1 == 3458
    assert round(scene.trades(0.30, 0.01, 0.05)) == 18000
    assert scene.trades(0.30, 0.005) == pytest.approx(4 * scene.trades(0.30, 0.01))


def test_lumpy_strategy_matches_the_page() -> None:
    one, hundred, many = (scene.lumpy_dist(n) for n in (1, 100, 10_000))
    mean, sd = scene.moments(one)
    assert round(mean, 9) == 0
    assert round(sd**2) == 99
    assert round(sd, 2) == 9.95
    assert round(scene.skewness(one), 2) == -9.85
    assert round(scene.skewness(hundred), 2) == -0.98
    assert round(scene.skewness(many), 3) == -0.098
    assert [round(hundred[1][k], 3) for k in (1, 0)] == [0.370, 0.366]
    assert round(scene.exact_below(hundred, 0), 3) == 0.264
    assert round(scene.tail(-scene.z_of(hundred, -50)), 3) == 0.308
    assert round(scene.exact_below(many, 0), 3) == 0.473
    assert round(scene.tail(-scene.z_of(many, -50)), 3) == 0.480


def test_script_has_the_six_lesson_sections() -> None:
    headings = [x for x in (HERE / "script.md").read_text().splitlines() if x.startswith("## ")]
    names = [h.split(". ", 1)[1] for h in headings]
    assert names == [
        "The question",
        "Intuition",
        "Derivation",
        "Demonstration",
        "Back to the question",
        "Recap",
    ]
    assert all(len(line.split()) <= 40 for line in script_lines(HERE))


def test_scene_uses_only_the_palette_and_is_short() -> None:
    source = (HERE / "scene.py").read_text()
    assert off_palette(source) == []
    assert sum(1 for x in source.splitlines() if x.strip() and not x.strip().startswith("#")) <= 300
    assert "import manim as mn" in source
