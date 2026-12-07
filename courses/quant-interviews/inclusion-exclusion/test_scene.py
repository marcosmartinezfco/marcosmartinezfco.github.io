from fractions import Fraction
from itertools import permutations
from math import e, factorial
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())


def test_no_match_counts_match_the_page() -> None:
    assert [scene.no_match_orders(n) for n in range(1, 6)] == [0, 1, 2, 9, 44]
    assert [scene.p_none(n) for n in (4, 5)] == [Fraction(9, 24), Fraction(11, 30)]
    assert float(scene.p_none(4)) == 0.375


def test_counts_agree_with_brute_force() -> None:
    for n in (4, 5):
        fixed = sum(all(p[i] != i for i in range(n)) for p in permutations(range(n)))
        assert fixed == scene.no_match_orders(n)


def test_every_term_is_one_over_k_factorial() -> None:
    for n in range(1, 9):
        assert all(scene.match_term(n, k) == Fraction(1, factorial(k)) for k in range(1, n + 1))
    assert [scene.match_term(4, k) for k in (1, 2, 3, 4)] == [
        1,
        Fraction(1, 2),
        Fraction(1, 6),
        Fraction(1, 24),
    ]
    assert scene.p_at_least_one(4) == Fraction(15, 24)
    assert scene.over(scene.p_at_least_one(4), 4) == r"\tfrac{15}{24}"
    assert scene.over(scene.p_none(4), 4) == r"\tfrac{9}{24}"


def test_limit_matches_the_page() -> None:
    assert f"{e**-1:.4f}" == "0.3679"
    assert f"{1 - e**-1:.4f}" == "0.6321"
    assert [scene.dec(float(scene.p_none(n))) for n in (2, 3, 4, 5)] == ["0.500", "0.333", "0.375", "0.367"]
    assert f"{1 - e**-1:.2f}" == "0.63"
    assert f"{e**-1:.2f}" == "0.37"


def test_divisibility_matches_the_page() -> None:
    totals = scene.divisible_totals(100, (2, 3, 5))
    assert totals == [[50, 33, 20], [16, 10, 6], [3]]
    assert [sum(r) for r in totals] == [103, 32, 3]
    assert scene.divisible_count(100, (2, 3, 5)) == 103 - 32 + 3 == 74
    assert 100 - 74 == 26
    assert sum(all(n % d for d in (2, 3, 5)) for n in range(1, 101)) == 26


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
    assert len(script_lines(HERE)) == 37


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_numbers_on_screen_are_on_the_page() -> None:
    n4 = scene.p_at_least_one(4)
    assert scene.over(n4, 4) == r"\tfrac{15}{24}"
    assert r"= \frac{15}{24}" in PAGE
    assert r"\frac{9}{24} = \frac{3}{8} = 0.375" in PAGE
    chances = [scene.p_none(n) for n in (2, 3, 4, 5)]
    assert ", ".join(rf"\frac{{{c.numerator}}}{{{c.denominator}}}" for c in chances) in PAGE
    assert ", ".join(scene.dec(float(c)) for c in chances[:3]) + f", {scene.dec(float(chances[3]))}" in PAGE
    assert r"\frac{44}{120} = \frac{11}{30}" in PAGE
    assert "From five guests on it is about 1 over e" in PAGE
    assert r"50 + 33 + 20 - 16 - 10 - 6 + 3 = 74" in PAGE
