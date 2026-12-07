from math import erf, pi, sqrt
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = " ".join(script_lines(HERE))
d = scene.decimal


def exact_point(p: float) -> float:
    low, high = -10.0, 10.0
    for _ in range(80):
        mid = (low + high) / 2
        low, high = (mid, high) if 0.5 * (1 + erf(mid / sqrt(2))) < p else (low, mid)
    return low


def test_the_one_integral_matches_the_page() -> None:
    assert d(scene.phi(0)) == d(1 / sqrt(2 * pi)) == "0.3989"
    assert d(2 * scene.phi(0)) == "0.7979"
    assert d(2 * scene.phi(0), 1) == "0.8"
    for text in ("0.3989", "0.7979", "0.399\\,\\sigma", "E|Z| = 2\\varphi(0) = 0.7979", "$0.4\\,S"):
        assert text in PAGE


def test_the_integral_is_phi_of_zero() -> None:
    step = 1e-4  # a midpoint sum of z phi(z) over (0, 10)
    total = sum((k + 0.5) * step * scene.phi((k + 0.5) * step) * step for k in range(100000))
    assert abs(total - scene.phi(0)) < 1e-6
    z, h = 0.7, 1e-6  # phi'(z) = -z phi(z)
    assert abs((scene.phi(z + h) - scene.phi(z - h)) / (2 * h) + z * scene.phi(z)) < 1e-8


def test_values_to_know_match_the_page() -> None:
    assert d(scene.big_phi(1)) == "0.8413"
    assert [d(exact_point(p)) for p in (0.95, 0.975, 0.995)] == ["1.6449", "1.9600", "2.5758"]
    assert [round(exact_point(p), 3) for p in (0.95, 0.975, 0.995)] == [1.645, 1.96, 2.576]
    assert [d(100 * scene.within(k), 1) for k in (1, 2, 3)] == ["68.3", "95.4", "99.7"]
    assert [d(100 * scene.within(k), n) for k, n in ((1, 0), (2, 0), (3, 1))] == ["68", "95", "99.7"]
    assert d(1 - scene.within(2)) == "0.0455"
    assert round(1 / (1 - scene.within(2))) == 22
    for text in (
        "0.8413",
        "1.6449, 1.9600 and 2.5758",
        "0.0455",
        "about 1 in 22",
        "68%, 95% and 99.7%",
        "1.645",
    ):
        assert text in PAGE


def test_five_day_sum_matches_the_page() -> None:
    assert d(scene.FIVE_DAY_SD, 1) == "223.6"
    assert 5 * 100 == 500  # the trap
    z = -300 / scene.FIVE_DAY_SD
    assert d(z, 3) == "-1.342"
    assert d(scene.big_phi(z)) == "0.0899"
    for text in ("223.6", "\\Phi(-1.342) = 0.0899", "0.0899"):
        assert text in PAGE


def test_the_rule_is_on_the_page() -> None:
    assert "0.4\\,S\\,\\sigma_{\\text{vol}}\\sqrt{T}" in PAGE
    assert "Black-Scholes" in PAGE
    assert "first order" in PAGE
    assert "short-dated" in PAGE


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
    assert len(lines) == len(scene.panels()) + 6 == 44  # six recap lines are the closing cards
    assert max(scene.SHOW) < len(scene.panels())
    assert len(scene.CARDS) == 6


def test_spoken_numbers_are_the_shown_ones() -> None:
    for spoken in (
        "zero point three nine eight nine",
        "zero point seven nine seven nine",
        "zero point eight four one three",
        "about sixty-eight percent",
        "about ninety-five percent",
        "about ninety-nine point seven percent",
        "zero point zero four five five",
        "one point six four five",
        "one point nine six",
        "two point five seven six",
        "two hundred twenty-three point six",
        "minus one point three four two",
        "zero point zero eight nine nine",
    ):
        assert spoken in SCRIPT


def test_prior_steps_are_cited_correctly() -> None:
    assert "step thirteen's LOTUS" in SCRIPT
    assert "nearly agree" in SCRIPT
    assert "One more follow-up you will get: sums." in SCRIPT
    assert "chapter six develops it" in SCRIPT
    assert "proof in chapter eight" in SCRIPT
    assert "chapter ten" in SCRIPT
    assert "chapter drill" in SCRIPT


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
