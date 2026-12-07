from fractions import Fraction
from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = (HERE / "page.mdx").read_text()


def test_host_table_matches_the_page() -> None:
    assert scene.joint("knowing") == (Fraction(1, 6), Fraction(1, 3), Fraction(0))
    assert scene.opens_three("knowing") == Fraction(1, 2)
    assert scene.posterior("knowing") == (Fraction(1, 3), Fraction(2, 3), Fraction(0))
    for tex in (r"\frac{1}{6}", r"\frac{1}{2}", r"\frac{1/6}{1/2}", r"\frac{2}{3}"):
        assert tex in PAGE


def test_always_door_three_host_gives_one_half() -> None:
    assert scene.opens_three("always3") == Fraction(2, 3)
    assert scene.posterior("always3")[0] == Fraction(1, 2)
    assert r"\frac{1}{3} + \frac{1}{3} = \frac{2}{3}" in PAGE
    assert r"\frac{1/3}{2/3}" in PAGE
    assert "answer would be $\\frac{1}{2}$" in PAGE


def test_monty_fall_gives_one_half() -> None:
    assert scene.fall_split() == (Fraction(1, 3), Fraction(1, 3))
    assert scene.fall_switch() == Fraction(1, 2)
    assert "is $\\frac{1}{2}$" in PAGE


def test_hundred_doors_match_the_page() -> None:
    assert scene.many_doors(100) == (Fraction(1, 100), Fraction(99, 100))
    assert scene.many_doors(3) == (Fraction(1, 3), Fraction(2, 3))
    assert r"\frac{99}{100}" in PAGE


def test_simpson_numbers_match_the_page() -> None:
    assert [scene.rate("A", r)[:2] for r in (0, 1)] == [(9, 10), (30, 100)]
    assert [scene.rate("B", r)[:2] for r in (0, 1)] == [(80, 100), (2, 10)]
    for r in (0, 1):
        assert scene.rate("A", r)[2] > scene.rate("B", r)[2]
    (wa, na, ra), (wb, nb, rb) = scene.rate("A"), scene.rate("B")
    assert (wa, na, wb, nb) == (39, 110, 82, 110)
    assert f"{ra * 100:.1f}%" == "35.5%"
    assert f"{rb * 100:.1f}%" == "74.5%"
    assert ra < rb
    for text in ("39 of 110", "82 of 110", "(90%)", "(80%)", "(30%)", "(20%)", "35.5%"):
        assert text in PAGE
    assert "74.5%" in PAGE


def test_pairwise_independence_coins() -> None:
    half = scene.chance("A")
    assert half == scene.chance("B") == scene.chance("C") == Fraction(1, 2)
    for pair in (("A", "B"), ("A", "C"), ("B", "C")):
        assert scene.chance(*pair) == Fraction(1, 4) == half * half
    assert scene.chance("A", "B", "C") == Fraction(1, 4) != half**3
    assert half**3 == Fraction(1, 8)
    assert r"\frac{1}{8}" in PAGE
    assert r"\frac{1}{4}" in PAGE


@pytest.mark.parametrize(("value", "text"), [(Fraction(1, 6), r"\tfrac{1}{6}"), (Fraction(1), "1")])
def test_tex(value: Fraction, text: str) -> None:
    assert scene.tex(value) == text


def test_script_has_every_line_the_scene_says() -> None:
    assert len(script_lines(HERE)) == 52


def test_scene_uses_only_palette_colours() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
