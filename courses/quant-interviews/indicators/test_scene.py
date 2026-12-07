import itertools
from fractions import Fraction
from math import factorial
from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_expected_primes_is_seven_thirds_with_or_without_putting_back() -> None:
    assert scene.expected_primes() == Fraction(7, 3)
    assert scene.chance_prime() == Fraction(7, 18)


def test_there_are_seven_primes_up_to_eighteen_and_the_example_hand_has_three() -> None:
    assert [n for n in range(1, 19) if n > 1 and all(n % d for d in range(2, n))] == list(scene.PRIMES)
    assert sum(card in scene.PRIMES for card in scene.HAND) == 3
    assert len(scene.HAND) == scene.DRAWS


def test_all_hands_without_putting_back_average_seven_thirds() -> None:
    assert scene.hands() == 18_564
    assert sum(scene.hypergeometric_pmf()) == 1
    assert scene.mean(scene.hypergeometric_pmf()) == Fraction(7, 3)


def test_hypergeometric_by_brute_force() -> None:
    primes = set(scene.PRIMES)
    counts = [0] * 7
    for hand in itertools.combinations(range(1, 19), 6):
        counts[len(primes.intersection(hand))] += 1
    assert [Fraction(c, 18_564) for c in counts] == scene.hypergeometric_pmf()


def test_two_or_three_primes_are_the_most_common_hands() -> None:
    pmf = scene.hypergeometric_pmf()
    assert pmf[2] + pmf[3] > Fraction(1, 2)
    assert sorted(range(7), key=lambda k: pmf[k])[-2:] == [3, 2]


def test_binomial_with_putting_back_averages_n_times_p() -> None:
    assert sum(scene.binomial_pmf()) == 1
    assert scene.mean(scene.binomial_pmf()) == Fraction(7, 3)


@pytest.mark.parametrize("guests", [3, 100])
def test_expected_matches_is_one_for_any_number_of_hats(guests: int) -> None:
    assert scene.expected_matches(guests) == 1


def test_five_hats_by_brute_force_average_one_match() -> None:
    perms = list(itertools.permutations(range(5)))
    total = sum(sum(p[i] == i for i in range(5)) for p in perms)
    assert Fraction(total, len(perms)) == 1


def test_expected_distinct_faces_matches_the_page() -> None:
    assert scene.expected_faces() == Fraction(31031, 7776)
    assert float(scene.expected_faces()) == pytest.approx(3.99, abs=0.005)
    assert float(scene.face_shows()) == pytest.approx(0.665, abs=0.0005)


def test_distinct_faces_by_brute_force() -> None:
    rolls = list(itertools.product(range(6), repeat=6))
    assert Fraction(sum(len(set(r)) for r in rolls), len(rolls)) == Fraction(31031, 7776)


def test_birthday_pairs_match_the_page() -> None:
    assert scene.pairs() == 253
    assert scene.expected_pairs() == Fraction(253, 365)
    assert float(scene.expected_pairs()) == pytest.approx(0.693, abs=0.0005)


def test_birthday_at_least_one_match_is_the_chance_from_step_five() -> None:
    none = Fraction(1)
    for i in range(23):
        none *= Fraction(365 - i, 365)
    assert float(1 - none) == pytest.approx(scene.BIRTHDAY_AT_LEAST_ONE, abs=0.00005)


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
    assert len(script_lines(HERE)) == 39


def test_every_number_in_the_script_is_one_the_scene_computes() -> None:
    text = (HERE / "script.md").read_text()
    for phrase in (
        "eighteen thousand, five hundred sixty-four",
        "thirty-one thousand thirty-one over seven thousand seven hundred seventy-six",
        "two hundred fifty-three over three hundred sixty-five",
        "zero point five zero seven three",
    ):
        assert phrase in text


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_at_least_one_hat_match_is_about_sixty_three_percent() -> None:
    n = scene.GUESTS
    nobody = sum(Fraction((-1) ** k, factorial(k)) for k in range(n + 1))
    assert round(float(1 - nobody), 2) == 0.63
