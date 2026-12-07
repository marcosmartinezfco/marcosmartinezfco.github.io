from fractions import Fraction
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = (HERE / "page.mdx").read_text()


def test_six_seconds_each() -> None:
    assert scene.seconds_each() == 6
    assert "80 questions in 8 minutes" in PAGE or "80 questions in 8" in PAGE


def test_17_times_19_around_eighteen() -> None:
    assert scene.around_middle(17, 19) == (18, 1, 323)
    assert 17 * 19 == 323
    assert "$17 \\times 19 = 18^2 - 1 = 323$" in PAGE


def test_square_strips() -> None:
    assert scene.square_strips() == (18, 17, 1)
    assert 18**2 == 324


def test_round_and_adjust() -> None:
    assert scene.round_adjust(47, 8, 50) == (400, 24, 376)
    assert "$47 \\times 8 = 400 - 24 = 376$" in PAGE


def test_powers_of_two() -> None:
    assert scene.power_of_two_square() == (256, 16, 65536)
    assert "65{,}536" in PAGE


def test_shift_the_decimal() -> None:
    half, product, near = scene.shift_decimal()
    assert half == Fraction(73, 2)
    assert 36 * 37 + Fraction(1, 4) == near == product
    assert Fraction(365) * Fraction("3.65") == product == Fraction("1332.25")
    assert "1332.25" in PAGE


def test_one_over_thirteen() -> None:
    hundred, exact, rounded, three, excess = scene.one_over()
    assert (hundred, rounded, three, excess) == (104, 0.08, 0.077, 0.04)
    flat = " ".join(PAGE.split())
    for text in ("324 - 1 = 323", "36 \\cdot 37 + 0.25", "4% under", "0.077"):
        assert text in flat
    assert round(exact, 4) == 0.0769
    assert "0.0769" in PAGE


def test_break_even_line() -> None:
    assert [scene.break_even(k) for k in (0, 1, 3)] == [0, Fraction(1, 2), Fraction(3, 4)]
    assert scene.guess_value(0.75, 3) == 0
    assert scene.guess_value(0.8, 3) > 0 > scene.guess_value(0.7, 3)
    assert "$p > \\tfrac{k}{k+1}$" in PAGE


def test_logs_match_the_page() -> None:
    for cells in (scene.LOG_HEAD, scene.LOG_ROW, scene.MISS_HEAD, scene.MISS_ROW):
        assert all(cell in PAGE for cell in cells)
    assert "| 2026-12-07 | Zetamac, 2 minutes | 32 | 1 | 50 | slow on two-digit times tables |" in PAGE
    assert "| 2026-12-07 | 17 \u00d7 19 | Flow sample | tool | 2026-12-08 | no |" in PAGE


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
    assert len(script_lines(HERE)) == 38


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_numbers_said_are_on_the_page() -> None:
    flat = " ".join(PAGE.split())
    assert scene.PASS_MARK == 54
    assert "about 54" in flat
    assert scene.FLOW_RUN in flat
    assert scene.TARGETS == (30, 50, 65, 75)
    assert "30, 50, 65 and 75" in flat
    assert scene.PREP in flat
    assert scene.DAILY == 25
    assert "About 25 minutes" in flat
    assert scene.COLD in flat
    assert "techinterview.org" in flat
