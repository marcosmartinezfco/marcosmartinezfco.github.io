from fractions import Fraction
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_six_sided_values_match_the_page() -> None:
    assert [scene.value(k, 6) for k in (1, 2, 3)] == [Fraction(7, 2), Fraction(17, 4), Fraction(14, 3)]
    assert round(float(scene.value(3, 6)), 3) == 4.667
    assert (3 * Fraction(7, 2) + 15) / 6 == Fraction(51, 12) == Fraction(17, 4)


def test_twenty_sided_values_match_the_page() -> None:
    assert [scene.value(k, 20) for k in (1, 2, 3, 4)] == [
        Fraction(21, 2),
        Fraction(13),
        Fraction(72, 5),
        Fraction(1533, 100),
    ]


def test_keep_rules_and_sums_match_the_page() -> None:
    assert [scene.lowest_kept(k, 6) for k in (2, 3)] == [4, 5]
    assert (scene.kept_sum(2, 20), scene.kept_sum(3, 20)) == (155, 119)
    assert scene.average(2, 6) == r"\frac{3 \cdot \tfrac{7}{2} + 15}{6}"


def test_pirates_match_the_page() -> None:
    splits = [scene.pirate_split(n) for n in range(1, 6)]
    assert splits == [[100], [100, 0], [99, 0, 1], [99, 0, 1, 0], [98, 0, 1, 0, 1]]
    assert all(sum(s) == 100 for s in splits)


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
    assert len(script_lines(HERE)) == 37


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_every_number_said_is_on_screen() -> None:
    assert scene.numerator(2, 6) == Fraction(51, 2) == Fraction(255, 10)  # "twenty-five and a half over six"
    assert scene.numerator(2, 6) / 6 == scene.value(2, 6)
    assert scene.numerator(3, 6) == 28
    assert Fraction(28, 6) == scene.value(3, 6)
    assert scene.average(2, 6, spell=True) == r"\frac{3 \cdot \tfrac{7}{2} + 4 + 5 + 6}{6}"
    assert scene.average(3, 6, spell=True) == r"\frac{4 \cdot \tfrac{17}{4} + 5 + 6}{6}"
    assert scene.worked(3, 6) == r"= \frac{28}{6} = \tfrac{14}{3} \approx 4.667"
    assert scene.worked(2, 6) == r"= \frac{25.5}{6} = \tfrac{17}{4} = 4.25"
    assert scene.equals(scene.value(4, 20)) == r"\tfrac{1533}{100} = 15.33"
