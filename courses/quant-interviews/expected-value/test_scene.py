from fractions import Fraction
from itertools import product
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_three_d4_sum_is_fifteen_halves() -> None:
    assert 3 * scene.e_die(4) == Fraction(15, 2)
    rolls = list(product(range(1, 5), repeat=3))
    assert Fraction(sum(map(sum, rolls)), len(rolls)) == Fraction(15, 2)


def test_two_dice_average_five_by_cells_and_by_parts() -> None:
    assert scene.e_two_dice() == 5 == 2 * scene.e_die(4)
    assert scene.e_two_dice() / 2 == scene.e_die(4) == Fraction(5, 2)


def test_highest_of_three_d4_is_fifty_five_sixteenths() -> None:
    assert [scene.tail_count(k) for k in range(1, 5)] == [64, 63, 56, 37]
    assert scene.e_highest_by_tail() == Fraction(55, 16) == Fraction(220, 64)
    assert float(scene.e_highest_by_tail()) == 3.4375


def test_listing_all_sixty_four_outcomes_agrees() -> None:
    assert [scene.count_highest(k) for k in range(1, 5)] == [1, 7, 19, 37]
    assert scene.e_highest_by_listing() == scene.e_highest_by_tail()


def test_exactly_k_is_k_cubed_minus_k_minus_one_cubed() -> None:
    assert [k**3 - (k - 1) ** 3 for k in range(1, 5)] == [scene.count_highest(k) for k in range(1, 5)]


def test_tail_sum_of_one_fair_die_is_seven_halves() -> None:
    assert scene.e_die_by_tail() == scene.e_die(6) == Fraction(7, 2)
    assert 2 * scene.e_die(6) + 1 == 8


def test_die_paying_one_over_the_face_beats_one_over_the_mean() -> None:
    assert scene.e_reciprocal() == Fraction(49, 120)
    assert round(float(scene.e_reciprocal()), 3) == 0.408
    assert 1 / scene.e_die(6) == Fraction(2, 7)
    assert round(float(1 / scene.e_die(6)), 3) == 0.286
    assert scene.e_reciprocal() != 1 / scene.e_die(6)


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
    assert len(script_lines(HERE)) == 53


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_page_states_what_the_video_says() -> None:
    page = " ".join((HERE / "page.mdx").read_text().split())
    assert "the highest is exactly $k$ in $k^3 - (k-1)^3$ of them, so 1, 7, 19 and 37 outcomes" in page
    assert "A whole-number payout $X$" in page
    assert "LOTUS, the law of the unconscious statistician" in page
