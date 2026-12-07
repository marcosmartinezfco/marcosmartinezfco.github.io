from fractions import Fraction
from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = (HERE / "page.mdx").read_text()


def test_three_coins_match_the_page() -> None:
    assert len(scene.OUTCOMES) == 8
    assert scene.chance(scene.at_least_one) == Fraction(7, 8)
    assert scene.given(scene.all_heads, scene.at_least_one) == Fraction(1, 7)
    assert scene.definition(scene.all_heads, scene.at_least_one) == Fraction(1, 7)
    assert [scene.OUTCOMES[i] for i in range(8) if i not in scene.kept(scene.at_least_one)] == ["TTT"]
    assert r"\frac{1}{7}" in PAGE
    assert r"P(B) = \frac{7}{8}" in PAGE
    assert r"P(A \text{ and } B) = \frac{1}{8}" in PAGE


@pytest.mark.parametrize(
    ("evidence", "remaining", "answer"),
    [
        (scene.first_heads, ["HHH", "HHT", "HTH", "HTT"], Fraction(1, 4)),
        (scene.at_least_two, ["HHH", "HHT", "HTH", "THH"], Fraction(1, 4)),
    ],
)
def test_other_evidence_matches_the_page(evidence, remaining: list[str], answer: Fraction) -> None:
    assert [scene.OUTCOMES[i] for i in scene.kept(evidence)] == remaining
    assert scene.given(scene.all_heads, evidence) == scene.definition(scene.all_heads, evidence) == answer
    assert f"({', '.join(remaining)})" in PAGE


def test_at_least_one_keeps_more_so_answers_less() -> None:
    assert len(scene.kept(scene.at_least_one)) > len(scene.kept(scene.first_heads))
    assert scene.given(scene.all_heads, scene.at_least_one) < scene.given(scene.all_heads, scene.first_heads)


def test_three_hearts_match_the_page() -> None:
    factors, value = scene.hearts_chain()
    assert factors == [(13, 52), (12, 51), (11, 50)]
    assert value == Fraction(11, 850)
    assert round(float(value) * 100, 1) == 1.3
    assert "about 1.3%" in PAGE
    assert r"\frac{13}{52} \times \frac{12}{51} \times \frac{11}{50} = \frac{11}{850}" in PAGE


def test_two_dice_match_the_page() -> None:
    assert scene.dice_with_six() == (36, 25, 11, Fraction(1, 11))
    assert "twenty-five have no six, so eleven have one" in PAGE
    assert r"\frac{1}{11}" in PAGE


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
    assert len(script_lines(HERE)) == 30


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
