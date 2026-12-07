from fractions import Fraction as Fr
from math import comb
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = " ".join(script_lines(HERE))
d = scene.d


def test_a_and_b_have_the_same_mean_and_variance() -> None:
    for dist in (scene.A_DIST, scene.B_DIST):
        assert sum(dist.values()) == 1
        assert sum(x * p for x, p in dist.items()) == 0
        assert scene.central(dist, 2) == 1
    assert "mean 0 and variance 1" in PAGE


def test_skewness_and_kurtosis_match_the_page() -> None:
    assert scene.central(scene.A_DIST, 3) == 0
    assert scene.central(scene.A_DIST, 4) == 1
    assert scene.central(scene.B_DIST, 3) == Fr(-8, 3)
    assert scene.central(scene.B_DIST, 4) == Fr(73, 9)
    assert d(float(scene.kurtosis(scene.B_DIST)), 1) == "8.1"
    assert float(Fr(46, 9)) == scene.EXCESS_B
    for text in ("-\\frac{8}{3}", "\\frac{73}{9}", "\\frac{46}{9}", "8.1"):
        assert text in PAGE


def test_normal_moments_from_the_series() -> None:
    series = {2: Fr(1, 2), 4: Fr(1, 8), 6: Fr(1, 48)}  # coefficients of t^k in e^(t^2/2)
    fact = {4: 24, 6: 720}
    assert fact[4] * series[4] == 3
    assert fact[6] * series[6] == 15
    assert "E[Z^4] = 4! \\cdot \\frac{1}{8} = 3" in PAGE
    assert "E[Z^6] = 6! \\cdot \\frac{1}{48} = 15" in PAGE


def test_three_sigma_days() -> None:
    assert Fr(1, 10) * 250 == 25
    assert d(scene.outside(3), 4) == "0.0027"
    assert d(scene.big_phi(-3), 5) == "0.00135"
    assert d(250 * 0.00135, 4) == "0.3375"
    assert d(250 * scene.big_phi(-3), 4) == "0.3375"
    assert "0.3375" in PAGE
    assert "0.00135" in PAGE


def binom_central(n: int, k_moment: int) -> float:
    p = 0.1
    mean = n * p
    return sum(
        comb(n, k) * p**k * (1 - p) ** (n - k) * (-10 * (k - mean) / 3) ** k_moment for k in range(n + 1)
    )


def test_hundred_days_of_b() -> None:
    n = 100  # the total is 100/3 - (10/3) L, L binomial(100, 1/10)
    var, m3, m4 = (binom_central(n, k) for k in (2, 3, 4))
    sd = var**0.5
    assert abs(sd - 10) < 1e-9
    skew, excess = m3 / sd**3, m4 / var**2 - 3
    assert d(skew) == d(scene.sum_skewness(scene.skewness(scene.B_DIST), n)) == "-0.267"
    assert d(excess) == d(scene.sum_excess(scene.EXCESS_B, n)) == "0.051"
    assert abs(skew - scene.sum_skewness(-8 / 3, n)) < 1e-9
    assert abs(excess - 46 / 900) < 1e-9
    assert "-0.267" in PAGE
    assert "0.051" in PAGE


def test_sum_rule_for_the_fourth_moment() -> None:
    one = scene.B_DIST  # n = 2: the rule n m4 + 3 n (n - 1) sigma^4, checked exactly
    two: dict[Fr, Fr] = {}
    for x, p in one.items():
        for y, q in one.items():
            two[x + y] = two.get(x + y, 0) + p * q
    assert scene.central(two, 4) == 2 * scene.central(one, 4) + 3 * 2 * 1 * 1
    assert scene.central(two, 3) == 2 * scene.central(one, 3)


def test_a_mix_of_volatilities() -> None:
    var, fourth, kurt = scene.CALM_WILD
    assert (var, fourth, kurt) == (Fr(9, 5), Fr(27), Fr(25, 3))
    assert d(float(kurt), 1) == "8.3"
    assert kurt - 3 == Fr(16, 3)
    assert Fr(9, 10) * 3 + Fr(1, 10) * 3 * 81 == 27
    assert 3 * 81 == 243
    assert "\\frac{25}{3}" in PAGE
    assert "\\frac{16}{3}" in PAGE


def test_a_moment_that_does_not_exist() -> None:
    a = Fr(3, 2)
    assert scene.pareto_moment(a, 1) == 3
    assert scene.pareto_moment(a, 2) is None
    assert scene.pareto_moment(Fr(6), 2) == Fr(3, 2)
    assert "is 3" in PAGE
    assert "infinite" in PAGE


def test_the_script_says_what_the_scene_shows() -> None:
    for phrase in (
        "minus eight thirds",
        "seventy-three ninths",
        "zero point three three seven five",
        "twenty-five thirds",
    ):
        assert phrase in SCRIPT
    assert len(script_lines(HERE)) == len(scene.panels()) + 5


def test_scene_uses_only_palette_colours() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_page_has_the_interview_numbers() -> None:
    assert "0.0027" in PAGE
    assert "74 times" in PAGE
    assert "243" in PAGE
    assert round(25 / (250 * scene.big_phi(-3))) == 74
    assert d(scene.outside(3), 4) == "0.0027"
