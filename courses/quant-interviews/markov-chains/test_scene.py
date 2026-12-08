from fractions import Fraction
from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
F = Fraction


def test_lumping_is_legitimate_on_the_real_cube() -> None:
    # every corner at a distance has the same move chances as its class
    for v in range(8):
        d = scene.distance(v)
        if d:
            rep = min(w for w in range(8) if scene.distance(w) == d)
            assert scene.move_chances(v) == scene.move_chances(rep)
    assert sorted(scene.distance(v) for v in range(8)) == [0, 1, 1, 1, 2, 2, 2, 3]


def test_ant_chain_matches_the_page() -> None:
    q = scene.ANT_Q
    assert q == [[0, 1, 0], [F(1, 3), 0, F(2, 3)], [0, F(2, 3), 0]]
    assert "E_3 &= 1 + E_2" in PAGE
    assert "E_2 &= 1 + \\tfrac{2}{3}E_1 + \\tfrac{1}{3}E_3" in PAGE
    assert "E_1 &= 1 + \\tfrac{2}{3}E_2" in PAGE
    assert scene.hitting(q) == [10, 9, 7]
    assert "h = (10, 9, 7)" in PAGE
    assert "&= 2 + \\tfrac{7}{9}E_2" in PAGE
    assert (1 - F(7, 9)) * 9 == 2  # two ninths of E_2 is two
    assert [row[-1] for row in scene.ant_p()] == [0, 0, F(1, 3), 1]
    assert [sum(row) for row in scene.ant_p()] == [1, 1, 1, 1]
    assert -F(10, 3) + 9 - F(14, 3) == 1 == 9 - 8


def test_simulation_on_all_eight_corners_settles_near_ten() -> None:
    lengths = scene.walk_lengths()
    assert len(lengths) == scene.WALKS == 2000
    assert f"{sum(lengths) / len(lengths):.1f}" == "10.0"


def test_coin_wait_matches_the_page() -> None:
    assert scene.hitting(scene.COIN_Q) == [6, 4]
    assert "Its solution is 6 from the start and 4 after one head" in PAGE
    assert F(1, 2) * 6 - F(1, 2) * 4 == 1 == 4 - F(1, 2) * 6


def test_regime_two_steps_matches_the_page() -> None:
    p = scene.REGIME_P
    assert scene.matmul(p, p) == [[F(21, 25), F(4, 25)], [F(12, 25), F(13, 25)]]
    assert "\\frac{4}{25} = 0.16" in PAGE
    assert "\\frac{13}{25} = 0.52" in PAGE
    assert F(9, 100) + F(7, 100) == F(16, 100) == F(4, 25)
    assert p[0][0] * p[0][1] + p[0][1] * p[1][1] == F(4, 25) == F("0.16")
    assert (p[0][0], p[1][1]) == (F("0.9"), F("0.7"))


def test_win_by_two_matches_the_page() -> None:
    win, points = scene.deuce(F(3, 5))
    assert (win[0], points) == (F(9, 13), F(50, 13))
    assert "\\frac{9}{13}$ and $\\frac{50}{13}" in PAGE
    assert win[1:] == [F(57, 65), F(27, 65)]  # not on the page
    assert -F(2, 5) * win[0] + win[1] == F(3, 5)
    assert -F(18, 65) + F(57, 65) == F(39, 65) == F(3, 5)
    p = F(3, 5)
    assert (p * p, (1 - p) ** 2, 2 * p * (1 - p)) == (F(9, 25), F(4, 25), F(12, 25))
    assert p * p + (1 - p) ** 2 == F(13, 25) == 1 - F(12, 25)
    assert round(float(points), 1) == 3.8
    assert scene.deuce(F(1, 2))[0][0] == F(1, 2)
    assert scene.deuce(F(1, 2))[1] == 4
    assert "fair points, $\\frac{1}{2}$ and 4" in PAGE


def test_bug_on_a_line_matches_the_page() -> None:
    assert scene.hitting(scene.bug_q(4)) == [16, 15, 12, 7]
    assert scene.hitting(scene.bug_q(6))[0] == 36
    assert "16 = 4^2" in PAGE
    assert "36 = 6^2" in PAGE
    assert [sum(r) for r in scene.bug_q(4)] == [1, 1, 1, F(1, 2)]
    assert 16 - 15 == 1


def test_deck_counts_match_the_page() -> None:
    assert scene.deck_counts() == (15, 10, 6, 6, 3)
    assert F(6, 10) == F(3, 5)
    assert F(3, 6) == F(1, 2)
    assert "$\\frac{3}{5}$ given that the second is red, but $\\frac{1}{2}$" in PAGE


def test_script_has_the_six_lesson_sections() -> None:
    headings = [line for line in (HERE / "script.md").read_text().splitlines() if line.startswith("## ")]
    assert [h.split(". ", 1)[1] for h in headings] == [
        "The question",
        "What a state must remember",
        "The equations, then one matrix",
        "Demonstration",
        "Back to the question",
        "Recap",
    ]


def test_lines_are_short_and_on_palette() -> None:
    assert all(len(line.split()) <= 40 for line in script_lines(HERE))
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_scene_file_is_small_and_uses_manim_alias() -> None:
    source = (HERE / "scene.py").read_text()
    assert len([ln for ln in source.splitlines() if ln.strip() and not ln.strip().startswith("#")]) <= 300
    assert "import manim as mn" in source
    assert "import *" not in source


def test_numbers_new_to_the_page_are_on_it() -> None:
    for text in (
        "2,000 walks on the real cube averages 10.0 steps (10.04)",
        "\\frac{57}{65} - \\frac{18}{65} = \\frac{39}{65} = \\frac{3}{5}",
        "\\frac{9}{25} + \\frac{4}{25}",
        "returns with $\\frac{12}{25}$",
        "is about 3.8 points",
        "15 orders; 10 have a red second card, and 6 of those a red third, $\\frac{6}{10}$",
        "6 have red first and second, and 3 of those a red third, $\\frac{3}{6}$",
        "$h = (16, 15, 12, 7)$ from positions 0 to 3, and the first row checks: $16 - 15 = 1$",
        "\\frac{27}{65}",
        "= \\frac{9}{100}$",
        "= \\frac{7}{100}$, together $\\frac{16}{100}$",
        "\\frac{1}{2} \\cdot 6 - \\frac{1}{2} \\cdot 4 = 1$ and $4 - \\frac{1}{2} \\cdot 6 = 1",
    ):
        assert text in PAGE
    assert sum(scene.walk_lengths()) / scene.WALKS == pytest.approx(10.04, abs=0.005)
