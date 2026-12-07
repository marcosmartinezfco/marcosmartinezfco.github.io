from fractions import Fraction
from itertools import permutations
from math import comb
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())


def test_two_hearts_match_the_page() -> None:
    chance = scene.hyper(13, 39, 5, 2)
    assert chance == Fraction(9139, 33320)
    assert "\\frac{9139}{33320} \\approx 0.2743" in PAGE
    assert scene.decimal(chance) == "0.2743"
    assert comb(13, 2) * comb(39, 3) == 712842 == 78 * 9139
    assert comb(52, 5) == 2598960 == 78 * 33320


def test_put_back_matches_the_page() -> None:
    chance = scene.binomial(5, Fraction(1, 4), 2)
    assert chance == Fraction(135, 512)
    assert "\\frac{135}{512} \\approx 0.2637" in PAGE
    assert scene.decimal(chance) == "0.2637"


def test_pmf_adds_to_one_by_vandermonde() -> None:
    counts = scene.hand_counts()
    assert counts[2] == 712842
    assert sum(counts) == comb(52, 5) == 2598960
    assert sum(scene.hyper(13, 39, 5, k) for k in range(6)) == 1
    assert sum(comb(13, k) * comb(39, 5 - k) for k in range(6)) == comb(13 + 39, 5)


def test_roles_swap() -> None:
    for k in range(6):
        swapped = Fraction(comb(5, k) * comb(47, 13 - k), comb(52, 13))
        assert swapped == scene.hyper(13, 39, 5, k)


def test_second_ace_is_not_the_first() -> None:
    assert Fraction(3, 51) == scene.SECOND_ACE
    assert scene.TENTH_ACE == Fraction(4, 52) == Fraction(1, 13)
    assert "\\frac{3}{51}" in PAGE
    assert "\\frac{4}{52}" in PAGE


def test_two_desks_match_the_page() -> None:
    chance = scene.hyper(10, 10, 8, 5)
    assert chance == Fraction(1008, 4199)
    assert "\\frac{1008}{4199} \\approx 0.2401" in PAGE
    assert scene.decimal(chance) == "0.2401"
    for p in (Fraction(1, 2), Fraction(1, 10), Fraction(7, 10)):
        assert scene.desks_direct(p) == chance


def test_tenth_card_by_enumeration() -> None:
    deck = "AAxxx"  # two aces among five cards: every position holds an ace with chance 2/5
    orders = list(permutations(deck))
    for position in range(5):
        assert Fraction(sum(o[position] == "A" for o in orders), len(orders)) == Fraction(2, 5)


def test_red_against_black_matches_the_page() -> None:
    chance = scene.hyper(26, 26, 10, 5)
    assert chance == Fraction(65780, 240499)
    assert "\\frac{65780}{240499} \\approx 0.2735" in PAGE
    assert scene.decimal(chance) == "0.2735"
    replaced = Fraction(comb(10, 5), 2**10)
    assert replaced == Fraction(63, 256)
    assert "\\frac{63}{256} \\approx 0.2461" in PAGE
    assert scene.decimal(replaced) == "0.2461"
    assert chance > replaced


def test_bridge_hand_matches_the_page() -> None:
    chance = scene.hyper(4, 48, 13, 0)
    assert chance == Fraction(6327, 20825) == Fraction(comb(48, 13), comb(52, 13))
    assert "\\frac{6327}{20825} \\approx 0.3038" in PAGE
    assert scene.decimal(chance) == "0.3038"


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
    assert len(script_lines(HERE)) == 54


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_counts_match_the_page() -> None:
    counts = scene.hand_counts()
    for text in (
        "\\binom{13}{2} = 78",
        "\\binom{39}{3} = 9139",
        "78 \\times 9139 = 712{,}842",
        "\\binom{52}{5} = 2{,}598{,}960",
        " + ".join(f"{n:,}" for n in counts) + f" = {sum(counts):,}",
    ):
        assert text in PAGE
