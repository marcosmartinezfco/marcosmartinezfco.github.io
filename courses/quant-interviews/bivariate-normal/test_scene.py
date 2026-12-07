from math import acos, asin, degrees, pi, sqrt
from pathlib import Path

import numpy as np
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = " ".join(script_lines(HERE))
d = scene.decimal


def test_both_up_matches_the_page() -> None:
    assert scene.both_up(0.5) == 1 / 4 + asin(0.5) / (2 * pi)
    assert abs(scene.both_up(0.5) - 1 / 3) < 1e-12
    assert d(scene.both_up(0)) == "0.2500"
    assert d(scene.both_up(1)) == "0.5000"
    assert d(scene.both_up(0.8)) == "0.3976"
    assert abs(scene.wedge_degrees(0.5) - 120) < 1e-9
    assert round(degrees(acos(0.5))) == 60
    assert abs(scene.wedge_degrees(0.8) - degrees(pi / 2 + asin(0.8))) < 1e-9
    assert round(degrees(asin(0.8))) == 53
    assert round(scene.wedge_degrees(0.8)) == 143
    for text in ("\\frac{1}{3}", "0.3976", "0.3333", "\\frac{\\pi - \\arccos \\rho}{2\\pi}"):
        assert text in PAGE


def test_simulation_agrees_with_the_formula() -> None:
    share = scene.simulated_share()
    assert abs(share - 1 / 3) < 0.002
    assert d(share, 3) == "0.333"
    assert abs(scene.simulated_share(0.8) - scene.both_up(0.8)) < 0.002


def test_the_build_has_unit_variance_and_correlation_rho() -> None:
    x, z, y = scene.pair(0.5, 10**6, 3)
    assert abs(float(y.var()) - 1) < 0.005
    assert abs(float((x * y).mean()) - 0.5) < 0.005
    assert abs(0.5**2 + sqrt(0.75) ** 2 - 1) < 1e-12
    assert d(sqrt(0.75), 3) == "0.866"
    assert abs(float(z @ x) / len(x)) < 0.005


def test_conditional_matches_the_page() -> None:
    assert d(scene.cond_sd(0.6), 1) == "0.8"
    assert 0.6 * -2 == -1.2
    assert d(scene.p_below_zero_given(0.6, -2)) == "0.9332"
    for text in ("\\Phi(1.5) = 0.9332", "mean $-1.2$ and standard deviation 0.8"):
        assert text in PAGE


def test_sum_matches_the_page() -> None:
    assert scene.sum_variance(0.5) == 3
    assert scene.sum_variance(0) == 2
    assert 1.5**2 + 0.75 == 3
    assert d(sqrt(0.75), 3) == "0.866"
    assert d(2 / sqrt(3), 3) == "1.155"
    assert d(sqrt(3), 3) == "1.732"
    assert d(scene.p_sum_above(0.5)) == "0.1241"
    assert d(scene.p_sum_above(0)) == "0.0786"
    assert "0.1241" in PAGE
    assert "7.9 percent" in PAGE


def test_max_matches_the_page() -> None:
    assert d(scene.expected_max(0.5)) == "0.3989" == d(1 / sqrt(2 * pi))
    assert d(scene.expected_max(0)) == "0.5642"
    assert d(scene.expected_max(0.5)) == d(scene.phi(0))
    assert d(2 * scene.phi(0)) == "0.7979"
    x, _, y = scene.pair(0.5, 10**6, 4)
    larger = x * (x > y) + y * (x <= y)
    assert float(abs((x + y) / 2 + abs(x - y) / 2 - larger).max()) < 1e-9
    assert abs(float(larger.mean()) - scene.expected_max(0.5)) < 0.003
    assert float((x - y).var()) - (2 - 2 * 0.5) < 0.01
    assert "0.3989" in PAGE


def test_dice_counterexample_matches_the_page() -> None:
    rolls = [(a, b) for a in range(1, 7) for b in range(1, 7)]
    s_d = [(a + b, a - b) for a, b in rolls]
    mean_s, mean_d = sum(s for s, _ in s_d) / 36, sum(v for _, v in s_d) / 36
    assert sum(s * v for s, v in s_d) / 36 - mean_s * mean_d == 0  # covariance
    assert sum(1 for s, v in s_d if (s, v) == (2, 0)) == 1
    assert sum(1 for s, _ in s_d if s == 2) == 1
    assert sum(1 for _, v in s_d if v == 0) == 6
    assert (1 / 36) * (6 / 36) == 1 / 216
    for text in ("\\frac{1}{216}", "\\frac{1}{36} \\cdot \\frac{6}{36}"):
        assert text in PAGE


def test_sign_flip_trap() -> None:
    x, _, _ = scene.pair(0, 10**6, 9)
    s = np.where(np.random.default_rng(10).random(len(x)) < 0.5, -1.0, 1.0)
    y = s * x
    assert abs(float((x * y).mean())) < 0.005
    assert abs(float(y.std()) - 1) < 0.005
    assert abs(float(np.mean(x + y == 0)) - 0.5) < 0.002
    assert "but for a jointly normal pair it does; $Y = SX$ is the trap" in PAGE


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


def test_every_line_has_a_panel() -> None:
    lines = script_lines(HERE)
    assert len(lines) == len(scene.panels()) + 5 == 61  # five recap lines are the closing cards
    assert max(scene.SHOW) < len(scene.panels())
    assert not any("@" in text for items in scene.panels() for text, _, _ in items)
    assert len(scene.CARDS) == 5


def test_spoken_numbers_are_the_shown_ones() -> None:
    for spoken in (
        "point three three three",
        "point three nine seven six",
        "point nine three three two",
        "one point one five five",
        "one point seven three two",
        "point one two four one",
        "point zero seven eight six",
        "point three nine eight nine",
        "point seven nine seven nine",
        "point five six four two",
        "one in two hundred sixteen",
        "zero point eight six six",
    ):
        assert spoken in SCRIPT or spoken.removeprefix("zero ") in SCRIPT


def test_prior_steps_are_cited_correctly() -> None:
    for text in (
        "from step twenty-four",
        "from step nineteen",
        "from step twenty,",
        "the rule of step twenty-four",
    ):
        assert text in SCRIPT
    assert "chapter seven drill" in SCRIPT


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
