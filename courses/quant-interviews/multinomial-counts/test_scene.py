from fractions import Fraction
from math import comb, factorial, sqrt
from pathlib import Path

import numpy as np
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
F = Fraction
N = scene.numbers()
P = F(1, 6)


def test_one_count_and_the_covariance() -> None:
    assert (N["mean"], N["var"]) == ("10", r"\frac{25}{3}")
    assert scene.count_var(60, P) == F(25, 3)
    assert (N["pair"], N["cov"], N["rho"]) == (r"-\frac{1}{36}", r"-\frac{5}{3}", r"-\frac{1}{5}")
    assert scene.count_cov(60, P, P) == F(-5, 3) == 60 * (0 - P * P)
    assert scene.count_cov(60, P, P) / scene.count_var(60, P) == F(-1, 5)


def test_general_correlation() -> None:
    assert abs(scene.correlation(P, P) + 0.2) < 1e-12
    for p in (F(1, 5), F(1, 3), F(7, 10)):
        assert abs(scene.correlation(p, 1 - p) + 1) < 1e-12


def test_every_face_twice() -> None:
    assert scene.choices([2] * 6) == [66, 45, 28, 15, 6, 1]
    assert [N[f"c{i}"] for i in range(6)] == ["66", "45", "28", "15", "6", "1"]
    assert N["arr"] == "7{,}484{,}400"
    assert scene.multinomial([2] * 6, [P] * 6) == F(1925, 559872)
    assert factorial(12) // 2**6 == 7_484_400 == factorial(12) // factorial(2) ** 6
    assert 6**12 == 2_176_782_336
    assert N["pmf"] == "0.003438"


def test_trading_days() -> None:
    probs = scene.TRADE
    assert (N["arr2"], N["ptrade"], N["ctrade"], N["share"]) == ("2520", "0.08505", "0.6547", "0.8")
    assert factorial(10) // (factorial(5) * factorial(3) * factorial(2)) == 2520
    assert abs(2520 * 0.5**5 * 0.3**3 * 0.2**2 - 0.08505) < 1e-12
    assert abs(float(scene.multinomial([5, 3, 2], probs)) - 0.08505) < 1e-12
    assert abs(sqrt(0.5 * 0.3 / (0.5 * 0.7)) - 0.6547) < 5e-5
    assert probs[0] + probs[1] == F(4, 5)


def test_sixes_minus_ones() -> None:
    assert (N["v12"], N["c12"], N["d4"], N["sd"], N["d3"]) == (
        r"\frac{5}{3}",
        r"-\frac{1}{3}",
        "4",
        "2",
        r"\frac{1}{3}",
    )
    assert F(5, 3) + F(5, 3) + F(2, 3) == 4 == 12 * F(1, 3)
    assert F(1, 6) + F(1, 6) == F(1, 3)


def test_given_twenty_sixes() -> None:
    assert (N["m8"], N["v64"]) == ("8", "6.4")
    assert F(40, 5) == 8
    assert float(scene.count_var(40, F(1, 5))) == 6.4
    assert F(60 - 20, 5) == 8


def test_seeded_runs() -> None:
    runs = scene.runs()
    assert runs.shape == (200_000, 6)
    assert set(runs.sum(axis=1)) == {60}
    cov, corr = scene.sample_stats()
    assert (N["scov"], N["scorr"]) == ("-1.67", "-0.20")
    assert abs(cov + 5 / 3) < 0.05
    assert abs(corr + 0.2) < 0.01
    means = scene.slice_means()
    assert all(abs(v - (60 - m) / 5) < 0.2 for m, v in means.items())
    assert int(scene.cloud().sum()) > 199_000


def test_the_illustrated_run() -> None:
    rolls = np.random.default_rng(scene.STRIP_SEED).integers(1, 7, size=60)
    assert len(rolls) == 60
    assert (int((rolls == 6).sum()), int((rolls == 1).sum())) == (15, 7)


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
    assert len(script_lines(HERE)) == 72
    assert comb(12, 2) * comb(10, 2) == 66 * 45


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_page_strings() -> None:
    page = " ".join((HERE / "page.mdx").read_text().split())
    assert r"\frac{12!}{(2!)^6} = 7{,}484{,}400" in page
    assert r"66 \times 45 \times 28 \times 15 \times 6 \times 1" in page
    assert "Up and down together take 0.8 of the days, against $\\frac{1}{3}$ for sixes and ones" in page
    assert r"with mean $\frac{n - m}{5}$" in page
    assert (
        "A seeded simulation of 200,000 runs of 60 rolls gives sample covariance $-1.67$ and "
        "correlation $-0.20$" in page
    )
    assert (N["sharef"], N["third"]) == (r"\frac{4}{5}", r"\frac{1}{3}")
