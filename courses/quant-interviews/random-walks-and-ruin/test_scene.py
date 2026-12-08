from fractions import Fraction
from pathlib import Path

import numpy as np
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
HALF = Fraction(1, 2)


def test_the_opening_game_matches_the_page() -> None:
    assert scene.ruin(HALF, 8, 20) == (Fraction(2, 5), 96)
    assert 400 * Fraction(2, 5) == 160
    assert 160 - 64 == 96 == 8 * 12
    h, t = scene.inner_solve()
    assert np.allclose(h, [i / 20 for i in range(1, 20)])
    assert (round(h[7], 9), round(t[7], 6)) == (0.4, 96)
    assert Fraction(h[7]).limit_denominator(100) == Fraction(2, 5)
    assert 2 * 20 == 40
    for text in (
        r"$\frac{2}{5}$ and 96 flips",
        "19 inner states",
        "$2^{-20}$",
        "$c = 2N$",
        r"h_i = \frac{i}{20}",
        r"i\,(N - i)",
        r"$8 \times 12$",
        r"E[S_T] = 8",
        r"20\,w",
        r"S_n^2 - n",
        r"E[(S + X)^2 \mid S] = S^2 + 1",
        r"T \wedge n",
        r"r = \frac{q}{p}",
        r"r^{S_n}",
    ):
        assert text in PAGE, text


def test_the_bug_squares() -> None:
    assert (scene.ruin(HALF, 4, 8)[1], scene.ruin(HALF, 6, 12)[1]) == (16, 36)
    for text in ("n^2", "|S_n|", "16", "36"):
        assert text in PAGE


def test_the_exact_spread_confirms_it() -> None:
    snaps, tail = scene.spread()
    assert 0.011 < snaps[10][0] < 0.012
    assert snaps[10][20] == 0
    assert 0.18 < 1 - snaps[150][0] - snaps[150][20] < 0.19
    assert (round(snaps[150][0], 3), round(snaps[150][20], 3)) == (0.506, 0.306)
    for text in (
        "after 10 flips about 1 percent has reached the zero wall",
        "0.506 at 0 and 0.306 at 20",
        "shift up by 5: start 5, walls 0 and 10",
        "ruin has probability 1",
    ):
        assert text in PAGE, text
    assert abs(snaps[1000][20] - 0.4) < 1e-3
    assert abs(snaps[1000][0] - 0.6) < 1e-3
    assert round(tail, 1) == 96.0
    assert sum(snaps[0]) == 1.0
    assert snaps[0][8] == 1.0


def test_the_variants_match_the_page() -> None:
    assert scene.ruin(Fraction(2, 3), 2, 4) == (Fraction(4, 5), Fraction(18, 5))
    assert scene.ruin(HALF, 2, 4) == (HALF, 4)
    assert scene.ruin(HALF, 5, 10) == (HALF, 25)
    assert r"and each wall comes first with chance $\frac{1}{2}$" in PAGE
    assert scene.ruin(HALF, 3, 10) == (Fraction(3, 10), 21)
    assert scene.ruin(HALF, 10, 11) == (Fraction(10, 11), 10)
    assert scene.ruin_chance(Fraction(3, 5), 3) == Fraction(8, 27)
    assert scene.ruin_chance(Fraction(2, 5), 3) == 1
    assert (Fraction(1, 2) ** 2, Fraction(1, 2) ** 4) == (Fraction(1, 4), Fraction(1, 16))
    assert (1 - Fraction(2, 5)) / Fraction(2, 5) == Fraction(3, 2)
    for text in (
        r"\frac{4}{5}",
        r"\frac{18}{5}",
        "= 25",
        r"3 \times 7 = 21",
        r"\frac{3}{10}",
        r"\frac{10}{11}",
        r"\frac{8}{27}",
        r"r = \frac{1}{2}",
        r"w = \frac{1 - r^i}{1 - r^N}",
        r"E[T] = \dfrac{N w - i}{p - q}",
        r"\frac{N}{N+1}",
        r"10 \times 1 = 10",
        r"E[T] \le 20 \cdot 2^{20}",
        "160 - 64",
        "c = 2N = 40",
        "0.400",
        "0.600",
        "96.0",
    ):
        assert text in PAGE, text


def test_script_has_the_six_lesson_sections() -> None:
    headings = [h for h in (HERE / "script.md").read_text().splitlines() if h.startswith("## ")]
    assert [h.split(". ", 1)[1] for h in headings] == [
        "The question",
        "Intuition",
        "Derivation",
        "Demonstration",
        "Back to the question",
        "Recap",
    ]
    lines = script_lines(HERE)
    assert len(lines) == 4 + 6 + 34 + 29 + 4 + 7
    assert max(len(line.split()) for line in lines) <= 40


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
