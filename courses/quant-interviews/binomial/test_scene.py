from fractions import Fraction
from math import comb
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_seven_primes_in_eighteen() -> None:
    assert scene.PRIMES == [2, 3, 5, 7, 11, 13, 17]
    assert Fraction(7, 18) == scene.P_PRIME
    assert Fraction(11, 18) == 1 - scene.P_PRIME


def test_exactly_two_primes_matches_the_page() -> None:
    assert comb(6, 2) == 15
    assert len(scene.patterns(6, 2)) == 15
    chance = scene.pmf(6, 2, scene.P_PRIME)
    assert chance == Fraction(3587045, 11337408)
    assert scene.places(chance) == "0.3164"
    assert chance == 15 * Fraction(7, 18) ** 2 * Fraction(11, 18) ** 4


def test_pmf_adds_to_one_and_peaks_at_two() -> None:
    values = [scene.pmf(6, k, scene.P_PRIME) for k in range(7)]
    assert sum(values) == 1
    assert values.index(max(values)) == 2


def test_counts_add() -> None:
    p = scene.P_PRIME
    assert [scene.counts_add(6, 6, k, p) for k in range(13)] == [scene.pmf(12, k, p) for k in range(13)]


def test_failures_are_binomial() -> None:
    p = scene.P_PRIME
    assert scene.pmf(6, 4, 1 - p) == scene.pmf(6, 2, p)
    assert comb(6, 4) == comb(6, 2) == 15


def test_series_matches_the_page() -> None:
    terms = scene.series_terms(Fraction(3, 5), 7, 4)
    assert terms[0] == Fraction(4536, 15625)
    assert [scene.places(t) for t in terms] == ["0.2903", "0.2613", "0.1306", "0.0280"]
    total = sum(terms, Fraction(0))
    assert total == Fraction(11097, 15625)
    assert scene.places(total) == "0.7102"


def test_play_all_the_games_agrees_with_stopping_early() -> None:
    def first_to(p: Fraction, a: int, b: int) -> Fraction:
        """The chance our team wins when it needs `a` more wins and the other needs `b` more."""
        if a == 0:
            return Fraction(1)
        if b == 0:
            return Fraction(0)
        return p * first_to(p, a - 1, b) + (1 - p) * first_to(p, a, b - 1)

    assert first_to(Fraction(3, 5), 4, 4) == sum(scene.series_terms(Fraction(3, 5), 7, 4), Fraction(0))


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
    assert len(script_lines(HERE)) == 52


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
