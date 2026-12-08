from bisect import bisect_right
from fractions import Fraction
from itertools import pairwise
from math import exp
from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = " ".join(script_lines(HERE))
TENTH = Fraction(1, 10)


def integral(f, upper: float = 400.0, steps: int = 400_000) -> float:
    h = upper / steps
    return sum(f((k + 0.5) * h) for k in range(steps)) * h


def test_exponential_tail_comes_from_the_slices() -> None:
    for h, tolerance in ((0.5, 0.05), (0.01, 0.001), (0.0001, 0.0001)):  # rate 1/10, no bus for 30 minutes
        assert abs((1 - 0.1 * h) ** (30 / h) - exp(-3)) < tolerance
    assert "P(T > t) &= e^{-\\lambda t}" in PAGE
    assert "e^{-3t}" in PAGE  # step 15's fills: for t minutes, no fill has chance e^{-3t}


def test_mean_is_the_tail_integral() -> None:
    assert abs(integral(lambda t: exp(-t / 10)) - 10) < 1e-3
    assert 1 / TENTH == 10
    assert "\\frac{1}{\\lambda}" in PAGE


def test_no_memory() -> None:
    s, t = 7.0, 13.0
    assert abs(exp(-(s + t) / 10) / exp(-s / 10) - exp(-t / 10)) < 1e-12
    assert "P(T > s + t \\mid T > s) = P(T > t)" in PAGE


def test_the_bus_answer_is_ten_ten_twenty_against_five() -> None:
    same = scene.expected_wait(2 / scene.RATE**2, 1 / scene.RATE)
    assert (same, 2 * same) == (10, 20)
    assert abs(integral(lambda t: t * t * exp(-t / 10) / 10) - 200) < 0.1  # E[G^2] = 2 / rate^2 = 200
    assert scene.expected_wait(Fraction(100), Fraction(10)) == 5
    assert "E[G^2] = \\frac{2}{\\lambda^2}" in PAGE
    assert "\\frac{E[G^2]}{2\\,E[G]}" in PAGE
    assert "\\frac{100}{20} = 5" in PAGE
    assert "the gap you landed in is 20 minutes" in PAGE.replace("So the", "the")


def test_length_bias_formula_on_a_small_example() -> None:
    gaps = [5, 5, 10, 20]  # a moment lands in a gap in proportion to its length, then evenly inside it
    landed = sum(g * g for g in gaps) / sum(gaps)
    wait = sum(g * (g / 2) for g in gaps) / sum(gaps)
    n = len(gaps)
    assert wait == landed / 2
    assert wait == scene.expected_wait(Fraction(sum(g * g for g in gaps), n), Fraction(sum(gaps), n))


def test_simulation_agrees_with_the_algebra() -> None:
    wait, since = scene.simulate()
    assert abs(wait - 10) < 0.2
    assert abs(since - 10) < 0.2
    assert abs(wait + since - 20) < 0.3
    assert f"{wait:.0f}" == f"{since:.0f}" == "10"


def test_picture_run() -> None:
    buses = scene.picture_run()
    assert len(buses) == 10
    gaps = [b - a for a, b in pairwise(buses)]
    i = bisect_right(buses, scene.YOU)
    assert gaps[i - 1] == max(gaps) >= 20
    assert buses[0] < max(gaps)
    assert scene.WINDOW - buses[-1] < max(gaps)
    assert scene.YOU - buses[i - 1] >= 9
    assert buses[i] - scene.YOU >= 9
    assert 50 < scene.YOU < 60  # the timetable row: the last bus at 50, the next at 60


def test_race_matches_the_page() -> None:
    rate, win = scene.race(TENTH, Fraction(1, 15))
    assert (rate, 1 / rate, win) == (Fraction(1, 6), 6, Fraction(3, 5))
    assert abs(integral(lambda t: exp(-t / 10) * exp(-t / 15)) - 6) < 1e-3  # the product of tails
    assert abs(integral(lambda t: 0.1 * exp(-t / 10) * exp(-t / 15)) - 0.6) < 1e-3  # A first
    assert "\\frac{1/10}{1/10 + 1/15} = \\frac{3}{5}" in PAGE
    assert "its mean wait is 6 minutes" in PAGE


def test_race_picture_has_a_first_bus_from_line_a() -> None:
    a, b = scene.race_run()
    assert (len(a), len(b)) == (11, 5)
    assert a[0] < b[0]


def test_larger_of_two_waits() -> None:
    assert scene.expected_max(Fraction(1)) == Fraction(3, 2) == Fraction(1, 2) + 1
    assert abs(integral(lambda t: 1 - (1 - exp(-t)) ** 2) - 1.5) < 1e-3
    assert "\\frac{1}{2} + 1 = \\frac{3}{2}" in PAGE


def test_every_line_has_a_panel_and_every_value_is_filled(monkeypatch: pytest.MonkeyPatch) -> None:
    # Plain strings stand in for the TeX and text objects, so the test needs no LaTeX install.
    monkeypatch.setattr(scene, "m", lambda text, *_: text)
    monkeypatch.setattr(scene, "t", lambda text, *_: text)
    lines = script_lines(HERE)
    assert len(lines) == len(scene.PANELS) == 45
    fills = scene.values()
    for spec in scene.PANELS:
        where, items = scene.parse(spec, fills)
        assert items
        assert not any("<" in x for x in items)
        assert set(where) <= {"y", "px", "w"}
    assert max([*scene.SHOW, *scene.HIDE, *scene.FLASH]) < len(lines)


def test_spoken_numbers_are_the_shown_ones() -> None:
    fills = scene.values()
    assert (fills["mean"], fills["gap"], fills["table"], fills["first"]) == ("10", "20", "5", "6")
    assert (fills["win_n"], fills["win_d"], fills["max_n"], fills["max_d"]) == ("3", "5", "3", "2")
    for spoken in (
        "three fifths",
        "three halves",
        "one over lambda",
    ):
        assert spoken in SCRIPT


def test_step_claims_name_the_right_lessons() -> None:
    for claim in ("step fifteen", "step thirteen", "step seven", "step nine"):
        assert claim in SCRIPT
    assert "step sixteen sampled" in SCRIPT
    assert "step seventeen" not in SCRIPT
    assert "notebook" not in SCRIPT


def test_script_has_the_six_lesson_sections() -> None:
    headings = [x for x in (HERE / "script.md").read_text().splitlines() if x.startswith("## ")]
    assert [h.split(". ", 1)[1] for h in headings] == [
        "The question",
        "Intuition",
        "Derivation",
        "Demonstration",
        "Back to the question",
        "Recap",
    ]


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
