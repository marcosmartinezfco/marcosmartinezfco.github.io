from fractions import Fraction
from math import sqrt
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())


def test_count_and_fraction_spread_match_the_page() -> None:
    assert [scene.count_sd(n) for n in scene.SIZES] == [5, 50, 500]
    assert [round(scene.fraction_sd(n), 6) for n in scene.SIZES] == [0.05, 0.005, 0.0005]
    # a hundred times the flips: the count's gap ten times bigger, the fraction's ten times smaller
    assert scene.count_sd(10_000) / scene.count_sd(100) == 10
    assert scene.fraction_sd(100) / scene.fraction_sd(10_000) == 10


def test_numbers_are_on_the_page() -> None:
    for number in ("0.00164", "50{,}000", "0.505", "0.0025", "0.0001", "800", "0.0005", "0.005", "0.05"):
        assert number in PAGE or number.replace("{,}", ",") in PAGE, number
    for count in ("5 at", "50 at", "500 at"):
        assert count in PAGE, count
    assert round(0.01**2, 6) == 0.0001
    assert round(0.05**2, 6) == 0.0025
    assert 2 / 0.0025 == 800


def test_one_flip_has_variance_one_quarter() -> None:
    assert Fraction(1, 2) - Fraction(1, 2) ** 2 == Fraction(1, 4)


def test_streak_is_diluted_not_cancelled() -> None:
    assert scene.diluted_fraction() == Fraction(505, 1000)
    assert float(scene.diluted_fraction()) == 0.505
    assert scene.diluted_fraction() * 1000 - 500 == 5


def test_scale_of_an_average() -> None:
    assert sqrt(4) == 2  # four times the data halves sigma over root n
    assert sqrt(100) == 10  # a hundred times gives one more digit


def test_guaranteed_sample_size_is_fifty_thousand() -> None:
    assert round(scene.sample_size()) == 50_000


def test_dart_estimate_error() -> None:
    assert round(scene.dart_sd(1_000_000), 5) == 0.00164
    assert round(scene.dart_sd(100_000_000) / scene.dart_sd(1_000_000), 6) == 0.1


def test_volatility_days() -> None:
    assert round(scene.volatility_days()) == 800
    assert 3 * 1 - 1**2 == 2  # the square's variance, in units of sigma to the fourth


def test_cauchy_one_draw_and_averages_within_one_is_a_half() -> None:
    assert round(scene.cauchy_within_one(), 12) == 0.5
    assert all(abs(scene.cauchy_share(n) - 0.5) < 0.04 for n in (1, 10, 1000))


def test_the_run_shown_has_a_growing_count_gap_and_a_settled_fraction() -> None:
    n, gap = scene.coin_run()
    early = gap[abs(n - 100).argmin()]
    assert abs(gap[-1]) > abs(early) > 0  # the gap at ten thousand flips beats the gap at a hundred
    assert abs(gap[-1] / n[-1]) < 0.01  # the fraction sits within 0.01 of one half
    assert n[-1] == 10_000


def test_cauchy_running_average_jumps() -> None:
    _, running = scene.cauchy_running()
    assert 10 < abs(running).max() < 25  # large, yet inside the plotted range
    assert abs(running[-1] - running[-40]) > 1  # still moving after ten thousand draws


def test_script_sections_and_line_length() -> None:
    headings = [x for x in (HERE / "script.md").read_text().splitlines() if x.startswith("## ")]
    assert [h.split(". ", 1)[1] for h in headings] == [
        "The question",
        "Count against fraction",
        "The law of large numbers",
        "How fast, and how many",
        "Where it fails",
        "A volatility estimate",
        "Back to the question",
        "Recap",
    ]
    assert all(len(line.split()) <= 40 for line in script_lines(HERE))


def test_scene_follows_the_code_rules() -> None:
    source = (HERE / "scene.py").read_text()
    assert off_palette(source) == []
    assert "import manim as mn" in source
    assert "import *" not in source
    code = [x for x in source.splitlines() if x.strip() and not x.strip().startswith("#")]
    assert len(code) <= 300
