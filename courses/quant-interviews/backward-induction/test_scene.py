from fractions import Fraction
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
F = Fraction


def test_six_sided_values_match_the_page() -> None:
    assert [scene.value(k, 6) for k in (1, 2, 3)] == [F(7, 2), F(17, 4), F(14, 3)]
    assert round(float(scene.value(3, 6)), 3) == 4.667


def test_twenty_sided_values_match_the_page() -> None:
    assert [scene.value(k, 20) for k in (1, 2, 3, 4)] == [F(21, 2), F(13), F(72, 5), F(1533, 100)]
    kept = [sum(x for x in range(1, 21) if x > scene.value(k, 20)) for k in (1, 2)]
    assert kept == [155, 119]


def test_worth_columns_are_the_row_averages_of_every_outcome() -> None:
    assert scene.worth(2) == [F(7, 2)] * 3 + [F(4), F(5), F(6)]
    assert scene.worth(3) == [F(17, 4)] * 4 + [F(5), F(6)]
    grid = [list(range(1, 7)) if x < 4 else [x] * 6 for x in range(1, 7)]  # re-roll pays the 2nd roll
    assert [F(sum(row), 6) for row in grid] == scene.worth(2)
    assert F(sum(map(sum, grid)), 36) == scene.value(2)


def test_every_number_said_is_computed() -> None:
    assert F(21, 6) == F(7, 2)
    assert (3 * F(7, 2), F(4 + 5 + 6)) == (F(21, 2), F(15))  # ten and a half, fifteen
    assert F(51, 2) / 6 == scene.value(2) == F(17, 4)  # twenty-five and a half over six
    assert (4 * F(17, 4), F(5 + 6)) == (F(17), F(11))  # seventeen, eleven
    assert F(28, 6) == scene.value(3)
    assert round(float(F(28, 6)), 2) == 4.67
    assert scene.value(2) - scene.value(1) == F(3, 4)  # three quarters
    assert scene.value(3) - scene.value(2) == F(5, 12)
    assert round(5 / 12, 2) == 0.42
    assert [F(7, 2) - x for x in (1, 2, 3)] == [F(5, 2), F(3, 2), F(1, 2)]  # the +2.5, +1.5, +0.5 gains
    assert round(float(scene.running_average()[-1]), 1) == 3.5  # ten thousand rolls sit at 3.5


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
    assert len(script_lines(HERE)) == 48
    assert len(scene.CHAPTERS) == 4


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
