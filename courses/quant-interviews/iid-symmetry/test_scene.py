from collections.abc import Callable
from fractions import Fraction
from itertools import permutations
from math import log
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = " ".join(script_lines(HERE))


def count_orderings(n: int, test: Callable[[tuple[int, ...]], bool]) -> tuple[int, int]:
    """How many of the n! orderings (tuples of ranks, 0 the smallest) pass `test`, out of all."""
    orderings = list(permutations(range(n)))
    return sum(test(p) for p in orderings), len(orderings)


def first_is_largest(p: tuple[int, ...]) -> bool:
    return p[0] == len(p) - 1


def first_largest_second_smallest(p: tuple[int, ...]) -> bool:
    return p[0] == len(p) - 1 and p[1] == 0


def largest_before_smallest(p: tuple[int, ...]) -> bool:
    return p.index(len(p) - 1) < p.index(0)


def test_symmetry_gives_one_over_n_by_listing() -> None:
    for n in range(2, 8):
        hits, total = count_orderings(n, first_is_largest)
        assert Fraction(hits, total) == Fraction(1, n)
    assert count_orderings(3, first_is_largest) == (2, 6)
    assert "P(T > n) = \\frac{1}{n}" in PAGE


def test_the_tail_sum_is_one_plus_the_harmonic_sum() -> None:
    chances = [Fraction(1), Fraction(1), Fraction(1, 2), Fraction(1, 3)]  # P(T >= k), k = 1..4
    assert chances == [Fraction(1), *(Fraction(1, n) for n in range(1, 4))]
    assert "E[T] &= \\sum_{n \\ge 0} P(T > n)" in PAGE
    assert "1 + \\sum_{n \\ge 1} \\frac{1}{n} = \\infty" in PAGE


def test_grouped_terms_pass_one_half() -> None:
    assert Fraction(1, 4) * 2 == Fraction(1, 2)
    assert 4 * Fraction(1, 8) == Fraction(1, 2)
    for j in range(1, 12):
        assert scene.block_sum(2**j + 1, 2 ** (j + 1)) >= Fraction(2**j, 2 ** (j + 1))


def test_partial_sum_matches_the_page() -> None:
    total = scene.harmonic_float(10**6)
    assert scene.decimal(total, 2) == "14.39"
    assert abs(total - (log(10**6) + 0.5772)) < 0.001
    assert "14.39" in PAGE
    assert "fourteen point three nine" in SCRIPT


def test_five_draws_and_six_orderings() -> None:
    assert count_orderings(5, first_largest_second_smallest) == (6, 120)
    assert Fraction(1, 5) * Fraction(1, 4) == Fraction(1, 20) == Fraction(6, 120)
    assert "\\frac{1}{5} \\times \\frac{1}{4} = \\frac{1}{20}" in PAGE
    assert "6 of them" in PAGE


def test_records_match_the_page() -> None:
    assert scene.block_sum(1, 10) == Fraction(7381, 2520)
    assert scene.decimal(scene.block_sum(1, 10)) == "2.929"
    assert "H_{10} = \\frac{7381}{2520} = 2.929" in PAGE
    assert "seven thousand three hundred eighty-one over two thousand five hundred twenty" in SCRIPT
    assert "about two point nine two nine" in SCRIPT


def test_records_by_listing_match_h7() -> None:
    orderings = list(permutations(range(7)))
    records = sum(sum(all(p[i] > p[j] for j in range(i)) for i in range(7)) for p in orderings)
    assert Fraction(records, len(orderings)) == scene.block_sum(1, 7)
    assert "matches $H_7$" in PAGE
    for position in range(3):
        assert count_orderings(3, lambda p, i=position: p[i] == 2) == (2, 6)


def test_largest_before_smallest() -> None:
    assert count_orderings(6, largest_before_smallest) == (360, 720)
    for n in range(2, 7):
        hits, total = count_orderings(n, largest_before_smallest)
        assert Fraction(hits, total) == Fraction(1, 2)
    assert "360 of the 720 orderings" in PAGE


def test_the_run_on_screen() -> None:
    draws = scene.beat_first_run(scene.RUN_SEED)
    assert len(draws) == 6
    assert all(x < draws[0] for x in draws[1:-1])
    assert draws[-1] > draws[0]
    assert draws[0] > max(draws[1:4])  # still going after four draws: first tallest of four
    assert "This run took six draws" in SCRIPT
    records = scene.record_positions(scene.records_run(scene.REC_SEED))
    assert records[0] == 0
    assert records[3] == 5
    assert scene.records_run(scene.REC_SEED)[records[2]] == max(scene.records_run(scene.REC_SEED)[:4])


def test_simulation_matches_one_over_n() -> None:
    waits = scene.simulate_waits(scene.SIM_SEED)
    assert min(waits) == 2
    for n in range(1, scene.SHOWN + 1):
        assert abs(sum(w > n for w in waits) / scene.RUNS - 1 / n) < 0.01
    assert abs(sum(w == 2 for w in waits) / scene.RUNS - 0.5) < 0.01  # half stop at draw 2
    assert max(waits) > 1000
    assert "one run here took thousands of draws" in SCRIPT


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


def test_every_line_has_a_panel() -> None:
    lines = script_lines(HERE)
    assert len(lines) == len(scene.panels()) + 4 == 48  # four recap lines are the closing cards
    assert max(scene.OPTIONS) < len(scene.panels())


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
