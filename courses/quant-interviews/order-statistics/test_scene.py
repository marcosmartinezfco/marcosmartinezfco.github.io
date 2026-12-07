import re
from fractions import Fraction
from itertools import pairwise
from math import comb, factorial, sqrt
from pathlib import Path

import yaml
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = " ".join(script_lines(HERE))
F = Fraction
STEPS = {
    "random-variables": "ten",
    "expected-value": "thirteen",
    "densities-and-uniform": "sixteen",
    "iid-symmetry": "seventeen",
    "exponential-and-waiting": "eighteen",
    "multinomial-counts": "twenty-five",
    "gamma-and-beta": "twenty-nine",
    "interview-method": "one",
}
SPELLED = {
    10: "ten",
    13: "thirteen",
    16: "sixteen",
    17: "seventeen",
    18: "eighteen",
    25: "twenty-five",
    29: "twenty-nine",
}


def integral(f, a: float = 0.0, b: float = 1.0, steps: int = 20000) -> float:
    return sum(f(a + (i + 0.5) * (b - a) / steps) for i in range(steps)) * (b - a) / steps


def test_steps_named_in_the_script_follow_the_course_order() -> None:
    course = yaml.safe_load((HERE.parent / "course.yaml").read_text())
    order = [lesson for part in course["parts"] for lesson in part["lessons"] if "drill" not in lesson]
    for lesson, word in STEPS.items():
        if lesson != "interview-method":
            assert SPELLED[order.index(lesson) + 1] == word, lesson
            assert f"step {word}" in SCRIPT, lesson
    assert order.index("order-statistics") + 1 == 30


def test_four_uniforms_the_opening_answer() -> None:
    assert scene.N == 4
    assert [scene.mean_kth(k, 4) for k in (4, 3, 1)] == [F(4, 5), F(3, 5), F(1, 5)]
    for text in ("\\frac{4}{5}", "\\frac{3}{5}", "\\frac{1}{5}"):
        assert text in PAGE
    assert (
        "four fifths, three fifths and one fifth" in SCRIPT
        or "four fifths, second largest three fifths" in SCRIPT
    )


def test_largest_by_the_cdf_and_the_mirror() -> None:
    area_under = F(1, 5)  # the integral of x^4 on (0, 1)
    assert abs(integral(lambda x: x**4) - float(area_under)) < 1e-6
    assert 1 - area_under == scene.mean_kth(4, 4) == F(4, 5)
    assert 1 - scene.mean_kth(4, 4) == scene.mean_kth(1, 4)  # the mirror: min = 1 - max
    assert "P(\\max \\le x) = x^n" in PAGE
    assert "P(\\min > x) = (1 - x)^n" in PAGE
    assert all(
        abs(scene.FUNCS["x4"](x) - x**4) + abs(scene.FUNCS["m4"](x) - (1 - x) ** 4) < 1e-12
        for x in (0.3, 0.9)
    )


def test_densities_are_the_betas_and_have_the_right_means() -> None:
    for k in range(1, 5):
        assert abs(integral(lambda x, k=k: x * scene.density(k, 4, x)) - k / 5) < 1e-6
        assert abs(integral(lambda x, k=k: scene.density(k, 4, x)) - 1) < 1e-6
    assert factorial(4) // (factorial(2) * factorial(1) * factorial(1)) == 12 == comb(4, 1) * comb(3, 2)
    assert abs(scene.density(3, 4, 0.5) - 12 * 0.25 * 0.5) < 1e-12  # 12 x^2 (1 - x)
    assert "\\frac{n!}{(k - 1)!\\,(n - k)!}" in PAGE
    assert "\\frac{4!}{1!\\,2!\\,1!} = 12$ ways, so the density is" in PAGE
    assert "so the density is $12x^2(1 - x)$." in PAGE


def test_the_median_of_three() -> None:
    assert abs(scene.density(2, 3, 0.3) - 6 * 0.3 * 0.7) < 1e-12
    q = F(1, 4)
    assert 6 * (q**2 / 2 - q**3 / 3) == F(5, 32) == 6 * (F(1, 32) - F(1, 192))
    assert "\\frac{5}{32}" in PAGE
    assert scene.mean_kth(2, 3) == F(1, 2)


def test_auction_range_and_offers() -> None:
    price, top = scene.mean_kth(6, 7), scene.mean_kth(7, 7)
    assert (price, top, top - price) == (F(3, 4), F(7, 8), F(1, 8))
    assert scene.mean_kth(10, 10) - scene.mean_kth(1, 10) == F(9, 11)
    assert scene.fills()["offers"] == "106.67"
    assert "106.67" in PAGE
    assert 90 + 20 * scene.mean_kth(5, 5) == F(320, 3)
    for text in ("\\frac{3}{4}", "\\frac{7}{8}", "\\frac{1}{8}", "\\frac{9}{11}"):
        assert text in PAGE


def test_poisson_arrivals_and_the_longest_piece() -> None:
    assert [60 * scene.mean_kth(k, 3) for k in (1, 2, 3)] == [15, 30, 45]
    assert "minutes 15, 30 and 45" in PAGE
    assert scene.harmonic(4) == F(25, 12)
    assert scene.harmonic(4) / 4 == F(25, 48)
    assert scene.fills()["longest"] == "0.52"
    assert "0.5208" in PAGE
    assert "\\frac{25}{48}" in PAGE
    stages = [F(1, 4), F(1, 3), F(1, 2), F(1)]
    assert sum(stages) == F(25, 12)
    cuts = [sum(scene.EXPS[: j + 1]) / sum(scene.EXPS) for j in range(3)]
    lengths = [b - a for a, b in zip([0, *cuts], [*cuts, 1], strict=True)]
    assert lengths.index(max(lengths)) == 2  # the piece labelled "longest" is the third


def test_largest_of_ten_under_three_laws() -> None:
    values = scene.fills()
    assert (values["u10"], values["e10"], values["n10"]) == ("0.91", "2.93", "1.54")
    assert scene.harmonic(10) == F(7381, 2520)
    assert "+1.54" in PAGE
    assert "\\frac{10}{11} = 0.91" in PAGE
    assert "= 2.93" in PAGE
    assert abs(scene.normal_max_mean(10) - 1.5388) < 1e-3


def test_simulation_agrees_with_the_fifths() -> None:
    values = scene.fills()
    assert [values[f"m{i}"] for i in range(1, 5)] == ["0.20", "0.40", "0.60", "0.80"]
    for seed, n, gap in ((44, 4, 0.1), (94, 4, 0.1), (48, 7, 0.05), (3, 3, 0.12)):
        cuts = [0, *scene.draws(seed, n), 1]
        assert min(b - a for a, b in pairwise(cuts)) > gap
    assert "20,000 sets of four puts the averages near 0.2, 0.4, 0.6 and 0.8" in PAGE
    assert abs(sqrt(F(1, 12)) - 0.2887) < 1e-4  # the page's spread of one uniform, not used on screen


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


def test_every_line_has_a_panel_or_a_card() -> None:
    assert len(script_lines(HERE)) == len(scene.PANELS) + len(scene.CARDS) == 61
    assert max(scene.PICS) < len(scene.PANELS)
    assert not re.search(r"@\w+@", " ".join(scene.fill(p) for p in [*scene.PANELS, *scene.PICS.values()]))


def test_script_says_the_figures_the_scene_shows() -> None:
    spoken = [
        "twenty thousand", "twelve ways", "five thirty-seconds", "one hundred and six point six seven",
        "twenty-five forty-eighths", "point five two", "two point nine three", "one point five four",
        "point nine one", "nine elevenths", "minutes fifteen, thirty and forty-five",
    ]  # fmt: skip
    for words in spoken:
        assert words in SCRIPT, words


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
