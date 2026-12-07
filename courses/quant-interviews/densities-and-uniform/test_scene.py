import math
from fractions import Fraction
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())


def test_density_two_x_has_area_one_and_cdf_x_squared() -> None:
    assert scene.triangle(Fraction(1), Fraction(2)) == 1
    assert scene.triangle(Fraction(1, 2), Fraction(1)) == Fraction(1, 4)
    assert all(scene.triangle(x, 2 * x) == x * x for x in (Fraction(1, 2), Fraction(3, 5), Fraction(1)))


def test_square_root_of_a_quarter_is_a_half() -> None:
    assert math.sqrt(0.25) == 0.5


def test_disk_trap_half_against_quarter() -> None:
    assert scene.inside_half("wrong") == 20 == scene.DRAWS // 2
    assert scene.inside_half("right") == 10 == scene.DRAWS // 4


def test_exponential_tail() -> None:
    assert round(scene.exp_tail(), 4) == 0.1353 == round(math.exp(-2), 4)
    assert math.isclose(-math.log(scene.exp_tail()) / scene.LAM, 1)  # P(X > 1) = P(U < e^-2) at lam = 2


def test_meeting_is_seven_sixteenths() -> None:
    assert scene.p_miss() == Fraction(9, 16)
    assert 1 - scene.p_miss() == Fraction(7, 16)


def test_each_digit_costs_a_hundred_times_the_points() -> None:
    assert scene.DIGIT_COST == 10**2


def test_script_numbers_match_the_scene() -> None:
    text = (HERE / "script.md").read_text()
    for said in ("seven sixteenths", "nine sixteenths", "zero point one three five three", "a hundred times"):
        assert said in text


def test_script_has_a_line_per_say() -> None:
    assert len(script_lines(HERE)) == 47


def test_scene_uses_only_palette_colours() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_numbers_match_the_page() -> None:
    meet, miss = 1 - scene.p_miss(), scene.p_miss()
    for shown in (
        "F(x) = x^2",
        f"P(X > 1) = e^{{-2}} = {scene.exp_tail():.4f}",
        rf"= \frac{{{miss.numerator}}}{{{miss.denominator}}}",
        rf"= \frac{{{meet.numerator}}}{{{meet.denominator}}}",
        r"P(R \le \tfrac{1}{2}) = \tfrac{1}{4}",
        r"the wrong recipe gives $\tfrac{1}{2}$",
        f"costs {scene.DIGIT_COST} times the points",
    ):
        assert shown in PAGE
