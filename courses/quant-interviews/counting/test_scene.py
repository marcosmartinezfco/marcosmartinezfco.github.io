from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())


def test_robot_counts_match_the_page() -> None:
    assert scene.routes(4, 4) == 70
    assert scene.ordered_picks(8, 4) == 1680
    assert scene.ordered_picks(8, 4) // factorial(4) == 70 == comb(8, 4)
    assert scene.routes(2, 2) ** 2 == 36
    assert scene.routes(4, 4) - scene.routes(2, 2) ** 2 == 34


def test_grid_fill_matches_the_choose_counts() -> None:
    counts = scene.grid_counts()
    assert counts[4, 4] == 70
    assert counts[2, 2] == 6 == comb(4, 2)
    assert all(counts[i, j] == comb(i + j, i) for i in range(5) for j in range(5))
    assert all(counts[i, 0] == counts[0, i] == 1 for i in range(5))


def test_sampling_table_matches_the_page() -> None:
    listed = scene.sampling_counts(5, 3)
    assert listed == scene.sampling_formulas(5, 3)
    assert list(listed.values()) == [125, 60, 10, 35]
    assert scene.ordered_picks(5, 3) // factorial(3) == 10


def test_multisets_are_not_equally_likely() -> None:
    chances = scene.multiset_chances()
    assert len(chances) == 10
    assert chances[0, 0, 0] == Fraction(1, 27)
    assert chances[0, 0, 1] == Fraction(3, 27)
    assert chances[0, 1, 2] == Fraction(6, 27)
    assert sum(chances.values()) == 1
    assert scene.chance_classes() == [(3, 1), (6, 3), (1, 6)]
    assert 3 * 1 + 6 * 3 + 1 * 6 == 27


def test_story_proofs_match_the_page() -> None:
    assert comb(8, 5) == comb(8, 3) == 56
    assert comb(8, 4) == comb(7, 4) + comb(7, 3)


def test_vandermonde_matches_the_page() -> None:
    terms = scene.vandermonde_terms(5, 7, 4)
    assert terms == [35, 175, 210, 70, 5]
    assert sum(terms) == comb(12, 4) == 495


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
    assert len(script_lines(HERE)) == 49


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_numbers_said_appear_on_the_page() -> None:
    ordered, orders = scene.ordered_picks(8, 4), factorial(4)
    assert rf"\frac{{8 \cdot 7 \cdot 6 \cdot 5}}{{4!}} = \frac{{{ordered}}}{{{orders}}} = 70" in PAGE
    assert f"$3! = {factorial(3)}$ orders of each set:" in PAGE
    assert "$60 / 6 = 10$" in PAGE
    assert rf"\binom{{8}}{{5}} = \binom{{8}}{{3}} = {comb(8, 5)}" in PAGE
    assert "$3^3 = 27$ equally likely ordered outcomes" in PAGE
    assert r"\frac{3 + 18 + 6}{27} = 1" in PAGE
    assert scene.check_tex().startswith(
        r"\frac{3\cdot 1 + 6\cdot 3 + 6}{27}"
    )  # the same sum, with its counts
    assert " + ".join(map(str, scene.vandermonde_terms(5, 7, 4))) + " = 495" in PAGE


def test_five_r_word_has_five_r_and_three_u() -> None:
    assert (scene.FIVE_R.count("R"), scene.FIVE_R.count("U"), len(scene.FIVE_R)) == (5, 3, 8)
    assert (scene.WORD.count("R"), scene.WORD.count("U")) == (4, 4)
