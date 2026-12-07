from math import exp, log, sqrt
from pathlib import Path

import numpy as np
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = " ".join(script_lines(HERE))
d = scene.decimal
SEED = np.random.default_rng(8)


def test_lognormal_answers_match_the_page() -> None:
    assert d(scene.mean_price()) == "1.0202"
    assert d(exp(0.02)) == "1.0202"
    assert d(log(1.3)) == "0.2624"
    assert d(scene.gain_z()) == "1.3118"
    assert d(scene.gain_prob()) == "0.0948"
    for text in ("e^{0.02} = 1.0202", "\\text{median}(S) &= 1", "P(S > 1.3) &= 0.0948", "\\ln 1.3 = 0.2624"):
        assert text in PAGE
    assert "1.3118" in PAGE


def test_simulation_agrees_with_the_answers() -> None:
    s = np.exp(SEED.normal(0, scene.SIGMA, 10**6))
    assert abs(s.mean() - scene.mean_price()) < 0.002
    assert abs(float(np.median(s)) - 1) < 0.002
    assert abs(float(np.mean(s > 1.3)) - scene.gain_prob()) < 0.002
    assert abs(float(np.mean(1 / s)) - scene.mean_price()) < 0.002


def test_price_density_is_the_return_density_over_s() -> None:
    ss = np.linspace(0.2, 6, 20001)
    dens = np.array([scene.f_price(x) for x in ss])
    assert abs(float(np.trapezoid(dens, ss)) - 1) < 1e-3
    assert abs(float(np.trapezoid(ss * dens, ss)) - scene.mean_price()) < 1e-3
    cdf_at_one = float(np.trapezoid(dens[ss <= 1], ss[ss <= 1]))
    assert abs(cdf_at_one - 0.5) < 1e-3
    for s in (0.7, 1.0, 1.4):
        assert abs(scene.f_price(s) - scene.f_return(log(s)) / s) < 1e-12


def test_slices_and_steps_in_the_intuition() -> None:
    assert d(exp(-0.2), 2) == "0.82"
    assert d(1 - exp(-0.2), 2) == "0.18"
    assert d(exp(0.2), 2) == "1.22"
    assert d(exp(0.2) - 1, 2) == "0.22"
    s = exp(0.2)
    assert abs(scene.f_price(s) * s - scene.f_return(0.2)) < 1e-12  # the slice keeps its area


def test_completing_the_square() -> None:
    sigma = 0.2
    for z in (-1.5, 0.0, 0.7, 2.0):
        assert abs((sigma * z - z * z / 2) - (sigma**2 / 2 - (z - sigma) ** 2 / 2)) < 1e-12
    zs = np.linspace(-9, 9, 40001)
    integrand = np.exp(sigma * zs) * np.exp(-(zs**2) / 2) / sqrt(2 * np.pi)
    assert abs(float(np.trapezoid(integrand, zs)) - exp(sigma**2 / 2)) < 1e-9


def test_siegel_paradox_one_over_s_has_the_law_of_s() -> None:
    for t in (0.6, 0.9, 1.0, 1.3, 1.8):
        assert abs(scene.f_recip(t) - scene.f_price(t)) < 1e-12
    assert "\\frac{1}{S} = e^{-R}" in PAGE
    assert "1.0202" in PAGE


def test_square_of_a_uniform() -> None:
    assert scene.square_cdf(0.25) == 0.5
    assert d(scene.square_cdf(0.25), 1) == "0.5"
    x = SEED.uniform(-1, 1, 10**6)
    assert abs(float(np.mean(x**2 < 0.25)) - 0.5) < 0.002
    assert abs(float(np.mean(x**2 < 0.09)) - scene.square_cdf(0.09)) < 0.002
    assert "f_Y(y) &= 2 \\cdot \\frac{1}{2} \\cdot \\frac{1}{2\\sqrt{y}}" in PAGE
    assert "P(Y < \\tfrac{1}{4}) = P(|X| < \\tfrac{1}{2}) = \\frac{1}{2}" in PAGE


def test_reciprocal_of_a_uniform() -> None:
    assert d(scene.recip_above(10), 1) == "0.1"
    u = SEED.uniform(0, 1, 10**6)
    assert abs(float(np.mean(1 / u > 10)) - 0.1) < 0.002
    ys = np.linspace(1, 10**4, 10**6)
    assert abs(float(np.trapezoid(1 / ys**2, ys)) - (1 - 1e-4)) < 1e-4  # the density 1/y^2 on (1, inf)
    tails = [log(y) for y in (10**2, 10**4, 10**6)]
    assert tails[0] < tails[1] < tails[2]  # the tail integral has no bound
    assert tails[2] > 13
    assert "tail integral" in PAGE
    assert "\\frac{1}{y^2}" in PAGE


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
    assert script_lines(HERE)[0].startswith("A stock's log return over a year is normal")


def test_spoken_numbers_are_the_shown_ones() -> None:
    for spoken in (
        "one point zero two zero two",
        "point two six two four",
        "one point three one one eight",
        "point zero nine four eight",
        "point eight two",
        "point one eight",
        "one point two two",
        "point two two",
    ):
        assert spoken in SCRIPT


def test_earlier_steps_are_cited_as_the_course_orders_them() -> None:
    for text in (
        "step sixteen's square root of U",
        "Step thirteen's LOTUS",
        "step nineteen",
        "Step twenty-one stated",
        "step twenty-three's tail rule",
        "step seventeen's beat-the-first wait",
    ):
        assert text in SCRIPT
    assert "Chapter eight's drill, section one" in SCRIPT


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_bracket_values_match_the_page() -> None:
    above_one, above_1645 = 1 - scene.big_phi(1), 1 - scene.big_phi(1.645)
    assert d(above_one) == "0.1587"
    assert f"{100 * above_one:.0f}" == "16"
    assert d(above_1645, 2) == "0.05"
    assert f"{100 * above_1645:.0f}" == "5"
    assert above_1645 < scene.gain_prob() < above_one
    assert (
        "$\\Phi(1) = 0.8413$, so 16 percent of the normal lies above 1, and 5 percent lies above 1.645"
        in PAGE
    )
    assert "e^{-0.2} = 0.82$ (down 0.18) and $e^{0.2} = 1.22$ (up 0.22)" in PAGE


def test_the_new_spoken_numbers() -> None:
    for spoken in (
        "point eight four one three",
        "sixteen percent lie above one",
        "five percent lie above one point six four five",
        "two root y",
        "log b",
    ):
        assert spoken in SCRIPT
    assert d(scene.big_phi(1), 4) == "0.8413"
    assert d(2 * sqrt(0.09), 1) == "0.6"  # the second box: X within root y of zero, length two root y
    assert scene.square_cdf(0.09) == sqrt(0.09)
