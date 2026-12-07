import random
from fractions import Fraction
from math import comb
from pathlib import Path

from video_style import lesson_scene, line_seconds, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = " ".join(script_lines(HERE))


def on_page(*texts: str) -> None:
    for text in texts:
        assert text in PAGE, text


def test_the_opener_matches_the_page() -> None:
    assert scene.beta_mean(8, 4) == Fraction(2, 3)
    assert scene.below_count(11, 7) == 1816
    assert Fraction(227, 256) == scene.TAIL
    assert round(float(scene.TAIL), 4) == 0.8867
    assert comb(11, 8) + comb(11, 9) + comb(11, 10) + comb(11, 11) == scene.EIGHT_UP == 232
    on_page("\\frac{227}{256} = 0.8867", "\\frac{1816}{2048}", "Beta(8, 4)", "\\frac{8}{12} = \\frac{2}{3}")


def test_the_two_mean_checks() -> None:
    assert scene.beta_mean(1, 1) == Fraction(1, 2)
    assert scene.beta_mean(2, 1) == Fraction(2, 3)
    steps = 100_000  # the mean of the curve 2x on (0, 1): the integral of x * 2x, by midpoints
    assert abs(sum(2 * ((k + 0.5) / steps) ** 2 for k in range(steps)) / steps - 2 / 3) < 1e-6


def test_the_beta_curves_are_densities_and_the_peak_is_seven_tenths() -> None:
    steps = 20_000
    for a, b in ((1, 1), (2, 1), (8, 4), (4, 3), (5, 3), (2, 2)):
        assert abs(sum(scene.beta_pdf(a, b, (k + 0.5) / steps) for k in range(steps)) / steps - 1) < 1e-4
    assert max(range(1, 1000), key=lambda k: scene.beta_pdf(8, 4, k / 1000)) == 700
    assert scene.beta_mean(8, 4) < Fraction(7, 10)


def test_variants_match_the_page() -> None:
    assert scene.beta_mean(5, 3) == Fraction(5, 8)
    assert scene.beta_mean(4, 2) == Fraction(2, 3)
    assert Fraction(5, 14) == scene.two_in_a_row()
    assert round(float(scene.two_in_a_row()), 4) == 0.3571
    assert round(scene.poisson_below(3, 3), 4) == 0.4232
    assert scene.SEC == 20
    on_page(
        "Beta(5, 3)",
        "0.625",
        "Beta(4, 2)",
        "\\frac{5}{14} = 0.3571",
        "0.4232",
        "165 + 55 + 11 + 1 = 232",
        "2000 seeded pairs give a mean share near 0.40",
        "a share-total correlation near 0",
        "50 \\cdot \\frac{2}{5}",
    )


def test_poisson_tail_is_the_gamma_tail() -> None:
    gen = random.Random(1)  # noqa: S311 - seeded on purpose
    runs = 200_000
    later = sum(sum(gen.expovariate(0.1) for _ in range(3)) > 30 for _ in range(runs)) / runs
    assert abs(later - scene.poisson_below(3, 3)) < 0.005


def test_beta_gamma_simulation_matches_what_is_said() -> None:
    assert abs(scene.MEAN_SHARE - 0.4) < 0.01  # "about zero point four"
    assert abs(scene.CORR) < 0.05  # "about zero"
    assert len(scene.PTS) == 2000


def test_the_pictures_are_what_the_lines_say() -> None:
    pts = scene.uniform_points()
    assert len(pts) == 11
    assert sum(p < 0.5 for p in pts) == 7
    assert pts[7] > 0.5  # the eighth is above a half
    assert scene.N30 == 2
    assert scene.BUSES[2] > 30  # two buses in 30 minutes, so the third is later
    assert scene.FLIPS.count("H") == 7
    assert scene.FLIPS.count("T") == 3


def test_script_numbers_are_the_computed_ones() -> None:
    for words in (
        "zero point four two three two",
        "zero point eight eight six seven",
        "five fourteenths, zero point three five seven one",
        "two hundred twenty-seven over two hundred fifty-six",
        "one thousand eight hundred sixteen over two thousand forty-eight",
        "two hundred thirty-two",
        "one hundred sixty-five, fifty-five, eleven and one",
        "zero point four",
        "on average it is twenty",
    ):
        assert words in SCRIPT


def test_every_line_has_its_time_and_the_table_fits() -> None:
    lines = script_lines(HERE)
    assert len(lines) == len(scene.LINES) == 67
    assert all(line_seconds(line) > 0 for line in lines)
    assert set(scene.ROWS) <= set(range(1, 68))


def test_palette_only() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
