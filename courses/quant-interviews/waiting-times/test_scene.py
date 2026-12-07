from fractions import Fraction
from itertools import product
from math import comb, exp, factorial
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = " ".join(script_lines(HERE))
SIXTH = Fraction(1, 6)


def poisson(lam: float, k: int) -> float:
    return exp(-lam) * lam**k / factorial(k)


def binomial(n: int, p: float, k: int) -> float:
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def test_die_coupon_collector_matches_the_page() -> None:
    assert scene.stage_waits(6) == [Fraction(6, 6), Fraction(6, 5), Fraction(6, 4), Fraction(6, 3), 3, 6]
    assert scene.coupon(6) == Fraction(147, 10)
    assert "\\frac{147}{10} = 14.7" in PAGE
    assert sum(scene.stage_waits(6)) == Fraction(147, 10) == 6 * sum(Fraction(1, k) for k in range(1, 7))


def test_geometric_mean_three_ways() -> None:
    assert 1 / SIXTH == 6
    assert 3 / SIXTH == 18
    p = Fraction(1, 4)
    restart = 1 / p  # E = 1 + (1 - p) E  =>  E = 1 / p
    assert restart == 1 + (1 - p) * restart
    tail = sum(((1 - p) ** (k - 1) for k in range(1, 200)), Fraction(0))
    assert abs(tail - restart) < Fraction(1, 10**9)


def test_variants_match_the_page() -> None:
    assert scene.coupon(10) == Fraction(7381, 252)
    assert scene.decimal(scene.coupon(10), 2) == "29.29"
    assert "\\frac{7381}{252} \\approx 29.29" in PAGE
    assert scene.coupon(4) == Fraction(25, 3)
    assert scene.decimal(scene.coupon(4), 2) == "8.33"
    assert "\\frac{25}{3}" in PAGE
    seven_tenths = Fraction(7, 10)
    assert scene.pair_chance(seven_tenths) == Fraction(21, 50)
    assert scene.fair_from_biased(seven_tenths) == Fraction(100, 21)
    assert scene.fair_from_biased(seven_tenths) == 1 / (seven_tenths * (1 - seven_tenths))
    assert scene.decimal(scene.fair_from_biased(seven_tenths), 2) == "4.76"
    assert "\\frac{100}{21} \\approx 4.76" in PAGE


def test_fair_from_biased_pairs_are_fair() -> None:
    p = Fraction(7, 10)
    chances = {
        flips: p ** flips.count("H") * (1 - p) ** flips.count("T")
        for flips in map("".join, product("HT", repeat=2))
    }
    assert chances["HT"] == chances["TH"] == Fraction(21, 100)
    assert chances["HT"] + chances["TH"] == scene.pair_chance(p)


def test_simulation_lands_within_a_tenth() -> None:
    assert abs(scene.simulated_mean() - 14.7) < 0.1
    assert f"{scene.simulated_mean():.1f}" == "14.7"
    assert "seeded simulation" in PAGE
    assert "within 0.1" in PAGE


def test_run_shown_on_screen() -> None:
    rolls = scene.roll_until_all(scene.rng(scene.SEED))
    assert len(rolls) == 15
    ends = scene.stage_ends(rolls)
    assert len(ends) == 6
    assert ends[0] == 0
    lengths = [b - a for a, b in zip([-1, *ends], ends, strict=False)]
    assert lengths[0] == 1
    assert lengths[-1] == max(lengths)
    assert "This run took fifteen rolls" in SCRIPT


def test_poisson_matches_the_page() -> None:
    assert scene.decimal((1 - 0.003) ** 1000, 5) == "0.04956"
    assert scene.decimal(poisson(3, 0)) == "0.0498"
    assert abs(binomial(1000, 0.003, 0) - 0.04956) < 1e-5
    assert 1000 * 0.003 == 3
    assert 1000 * 0.005 == 5
    assert scene.decimal(poisson(5, 2)) == "0.0842"
    assert scene.decimal(binomial(1000, 0.005, 2)) == "0.0839"
    assert sum(k * poisson(3, k) for k in range(80)) - 3 < 1e-9
    for text in ("0.04956", "0.0498", "0.0839", "0.0842", "\\frac{25}{2}e^{-5}"):
        assert text in PAGE


def test_paradigm_matches_the_page() -> None:
    assert scene.decimal(exp(-1)) == "0.3679"
    assert scene.decimal(44 / 120) == "0.3667"
    mean = Fraction(253, 365)
    assert 23 * 22 // 2 == 253
    assert scene.decimal(exp(-mean)) == "0.5000"
    assert scene.decimal(1 - exp(-mean)) == "0.5000"
    assert scene.decimal(scene.birthday_match(23)) == "0.5073"
    for text in ("e^{-1} = 0.3679", "\\frac{44}{120} = 0.3667", "e^{-253/365} = 0.5000", "exact 0.5073"):
        assert text in PAGE.replace("\\approx ", "").replace("against the ", "")


def test_harmonic_sum_is_named_on_the_page() -> None:
    assert "H_n = 1 + \\frac{1}{2} + \\dots + \\frac{1}{n}" in PAGE
    assert "written H n" in SCRIPT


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
    assert len(lines) == len(scene.panels()) + 5 == 56  # five recap lines are the closing cards
    assert max(scene.OPTIONS) < len(scene.panels())


def test_spoken_numbers_are_the_shown_ones() -> None:
    for spoken in (
        "fourteen point seven",
        "one hundred forty-seven over ten",
        "twenty-nine point two nine",
        "four point seven six",
        "zero point zero four nine five six",
        "zero point zero four nine eight",
        "zero point three six seven nine",
        "zero point three six six seven",
        "zero point five zero seven three",
    ):
        assert spoken in SCRIPT


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
