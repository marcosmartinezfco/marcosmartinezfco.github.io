import math
from fractions import Fraction
from pathlib import Path

import numpy as np
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
SCRIPT = (HERE / "script.md").read_text().lower()
F = Fraction
T = scene.facts()


def test_the_triangle() -> None:
    assert [scene.tri(s) for s in (0, 0.5, 1, 1.5, 2)] == [0, 0.5, 1, 0.5, 0]
    assert scene.corner_above(F(3, 2)) == F(1, 8)
    steps = 100_000
    area = sum(scene.tri(2 * (i + 0.5) / steps) for i in range(steps)) * 2 / steps
    assert abs(area - 1) < 1e-6
    tail = sum(scene.tri(1.5 + 0.5 * (i + 0.5) / steps) for i in range(steps)) * 0.5 / steps
    assert abs(tail - 1 / 8) < 1e-6


def test_sum_of_n_uniforms() -> None:
    steps = 20_000
    for n in range(1, 6):
        grid = [(i + 0.5) / steps for i in range(steps)]
        assert abs(sum(scene.density_n(n, s) for s in grid) / steps - 1 / math.factorial(n)) < 1e-6
        for s in (0.3, 0.8, 1):  # the induction step: integrating the old density gives the new one
            integral = sum(scene.density_n(n, x * s) for x in grid) * s / steps
            assert abs(integral - scene.density_n(n + 1, s)) < 1e-6
            assert abs(integral - s**n / math.factorial(n)) < 1e-6
    assert [scene.p_wait_exceeds(n) for n in range(6)] == [1, 1, F(1, 2), F(1, 6), F(1, 24), F(1, 120)]
    assert (str(scene.p_wait_exceeds(2)), str(scene.p_wait_exceeds(3))) == ("1/2", "1/6")  # picture labels
    assert T["chances"] == r"1,\ \frac{1}{2},\ \frac{1}{6},\ \frac{1}{24},\ \frac{1}{120}"


def test_e_and_the_simulation() -> None:
    assert round(scene.mean_wait(), 4) == 2.7183 == round(math.e, 4)
    assert abs(scene.mean_wait() - math.e) < 1e-12
    assert abs(float(scene.waits().mean()) - math.e) < 0.01
    assert round(float(scene.waits().mean()), 2) == 2.72
    assert T["e"] == r"e \approx 2.7183"
    assert T["sim"] == r"\approx 2.72"


def test_the_example_run() -> None:
    draws = scene.example_run()
    assert len(draws) == 3
    assert sum(draws[:2]) <= 1 < sum(draws)


def test_poisson_desks() -> None:
    for n in range(12):
        assert abs(scene.total_by_sum(n) - scene.pois(4, n)) < 1e-12
    assert round(scene.pois(4, 0), 4) == 0.0183
    assert scene.p_a_given_total(1, 3) == F(225, 512)
    assert round(float(scene.p_a_given_total(1, 3)), 4) == 0.4395
    assert sum(scene.p_a_given_total(k, 3) for k in range(4)) == 1
    for k in range(4):  # the conditional is both counts over the total
        both = scene.pois(1.5, k) * scene.pois(2.5, 3 - k)
        assert abs(both / scene.pois(4, 3) - float(scene.p_a_given_total(k, 3))) < 1e-12
    assert T["none"] == r"e^{-4} \approx 0.0183"
    assert T["cond"].endswith(r"\frac{225}{512} \approx 0.4395")


def test_normal_sums() -> None:
    xs = np.linspace(-10, 10, 20001)
    for s in (-1.5, 0, 0.7, 2):
        by_convolution = float(np.trapezoid(scene.phi(xs) * scene.phi(s - xs), xs))
        assert abs(by_convolution - scene.phi(s, 2)) < 1e-9
        for x in (-1, 0.3, 2.2):
            gap = x * x / 2 + (s - x) ** 2 / 2 - ((x - s / 2) ** 2 + s * s / 4)
            assert abs(gap) < 1e-12
    mgf = lambda m, v, t: math.exp(m * t + v * t * t / 2)  # noqa: E731
    for t in (-0.5, 0.3, 1):
        assert abs(mgf(1, 4, t) * mgf(-2, 9, t) - mgf(-1, 13, t)) < 1e-12
        assert abs(mgf(0, 1, t) ** 2 - mgf(0, 2, t)) < 1e-12
    assert round(scene.p_normal_sum_above(2), 4) == 0.0786
    assert T["norm"] == r"1 - \Phi(\sqrt{2}) \approx 0.0786"


def test_two_exponentials() -> None:
    steps = 200_000
    for s in (0.5, 1, 3):
        by_integral = sum(
            math.exp(-x) * math.exp(-(s - x)) for x in ((i + 0.5) * s / steps for i in range(steps))
        )
        assert abs(by_integral * s / steps - scene.conv_exp(s)) < 1e-6
    top = 40
    tail = sum(scene.conv_exp(3 + (i + 0.5) * top / steps) for i in range(steps)) * top / steps
    assert abs(tail - scene.tail_exp_sum(3)) < 1e-6
    assert round(scene.tail_exp_sum(3), 4) == 0.1991
    assert abs(scene.tail_exp_sum(3) - 4 * math.exp(-3)) < 1e-12
    assert T["exp"] == r"4e^{-3} \approx 0.1991"
    assert T["eighth"].endswith(r"\frac{1}{8}")


def test_script_numbers_match_the_scene() -> None:
    for said in (
        "about two point seven one eight three",
        "two point seven two, within one hundredth of e",
        "one eighth",
        "zero point zero one eight three",
        "two hundred twenty-five over five hundred twelve, zero point four three nine five",
        "zero point zero seven eight six",
        "standard deviation root two",
        "zero point one nine nine one",
        "one, a half, a sixth, a twenty-fourth, a hundred twentieth",
        "chance one and a half over four, three eighths",
    ):
        assert said in SCRIPT


def test_numbers_match_the_page() -> None:
    for shown in (
        r"f_S(s) = \int f_X(x)\,f_Y(s - x)\,dx",
        r"\frac{s^{n-1}}{(n-1)!}",
        r"\int_0^s \frac{t^{n-1}}{(n-1)!}\,dt = \frac{s^n}{n!}",
        r"P(S_n \le 1) = \frac{1}{n!}",
        "$e = 2.7183$",
        "averages 2.72, within 0.01 of it",
        r"in three dimensions the corner of the cube has volume $\frac{1}{6}$",
        r"the antiderivative of $s\,e^{-s}$ is $-(1+s)e^{-s}$",
        "within 0.01 of it",
        r"1 + 1 + \frac{1}{2} + \frac{1}{6} + \cdots",
        r"area $\frac{1}{2}\left(\frac{1}{2}\right)^2 = \frac{1}{8}$",
        "rate 1.5 a minute and desk B at 2.5",
        r"e^{-4} = 0.0183",
        r"\frac{225}{512} = 0.4395",
        r"\frac{e^{-4}\,4^n}{n!}",
        r"\frac{x^2}{2} + \frac{(s - x)^2}{2} = \left(x - \frac{s}{2}\right)^2 + \frac{s^2}{4}",
        r"e^{(m_1 + m_2)\,t + (s_1^2 + s_2^2)\,t^2/2}",
        r"e^{\mu t + \sigma^2 t^2/2}",
        r"1 - \Phi(\sqrt{2}) = 0.0786",
        r"\int_0^s e^{-x}\,e^{-(s - x)}\,dx = s\,e^{-s}",
        r"$P(X + Y > 3) = 4\,e^{-3} = 0.1991$",
    ):
        assert shown in PAGE or shown.replace("$", "") in PAGE


def test_script_has_a_line_per_say() -> None:
    assert len(script_lines(HERE)) == 61


def test_scene_uses_only_palette_colours() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
