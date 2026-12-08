from fractions import Fraction
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())


def test_chip_game_matches_the_page() -> None:
    mean, var, sd = scene.chip_game()
    assert (mean, var, sd) == (50, 625, 25)
    assert scene.chebyshev(2) == Fraction(625, 2500) == Fraction(1, 4)


def test_exact_chance_of_ending_behind() -> None:
    exact = scene.behind_exact()
    assert round(float(exact), 4) == 0.0176
    assert round(scene.chebyshev(2) / exact) == 14
    assert round(1 / float(exact)) == 57


def test_markov_numbers() -> None:
    assert scene.markov(2, 10) == Fraction(1, 5)
    assert 1 - scene.markov(2, 10) == Fraction(4, 5)
    assert scene.markov(scene.DIE_MEAN, 6) == Fraction(7, 12)
    assert Fraction(1, 6) < Fraction(7, 12)
    assert scene.markov(1, 3) == Fraction(1, 3) < Fraction(1, 2)
    assert Fraction(1, 2) * 3 == Fraction(3, 2)


def test_chebyshev_is_reached_by_the_three_point_variable() -> None:
    mean, var, tail = scene.three_point()
    assert (mean, var, tail) == (0, 1, Fraction(1, 4))
    assert tail == scene.chebyshev(2)
    assert 1 - scene.chebyshev(2) == Fraction(3, 4)  # mean 10, variance 4: within 2 sd of 2


def test_normal_tails_against_chebyshev() -> None:
    assert [scene.chebyshev(k) for k in (2, 3, 4)] == [Fraction(1, 4), Fraction(1, 9), Fraction(1, 16)]
    assert [f"{scene.normal_tail(k):.{4 if k < 4 else 6}f}" for k in (2, 3, 4)] == [
        "0.0455",
        "0.0027",
        "0.000063",
    ]


def test_lines_are_short_and_on_palette() -> None:
    lines = script_lines(HERE)
    assert max(len(line.split()) for line in lines) <= 40
    assert not off_palette((HERE / "scene.py").read_text())


def test_scene_file_is_small_and_uses_manim_alias() -> None:
    source = (HERE / "scene.py").read_text()
    assert len([ln for ln in source.splitlines() if ln.strip()]) <= 300
    assert "import manim as mn" in source
    assert "import *" not in source


def test_numbers_said_are_on_the_page() -> None:
    needed = (
        "50", "25", "0.0176", "fourteen", "57", r"\frac{7}{12}", r"\frac{1}{6}", r"\frac{1}{5}",
        r"\frac{4}{5}", r"\frac{3}{4}", "1 over 3", "3 over 2", r"\frac{1}{8}", r"\frac{1}{9}",
        r"\frac{1}{16}", "0.0455", "0.0027", "0.000063",
    )  # fmt: skip
    for item in needed:
        assert item in PAGE, item
