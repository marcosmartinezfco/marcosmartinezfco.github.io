from fractions import Fraction
from math import erf, sqrt
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
F = Fraction
N = scene.numbers()
PAGE = (HERE / "page.mdx").read_text()


def test_the_question() -> None:
    w = scene.best_weight()
    assert w == F(3, 4)
    assert scene.port_var(w) == F(27, 800)
    assert N["var"] == "0.03375"
    assert N["vol"] == "18.37"
    assert scene.port_var(F(1, 2)) == F(1, 25)
    assert N["even"] == "20"
    assert (N["sx2"], N["sy2"], N["cov"], N["top"], N["bot"]) == ("0.04", "0.09", "0.015", "0.075", "0.1")
    assert (N["w"], N["w1"]) == (r"\frac{3}{4}", r"\frac{1}{4}")


def test_weights_in_the_variance() -> None:
    w = F(3, 4)
    assert (w * w, (1 - w) ** 2, 2 * w * (1 - w)) == (F(9, 16), F(1, 16), F(6, 16))
    assert w * F(1, 25) + (1 - w) * F(3, 200) == F(27, 800)


def test_covariances_with_the_portfolio_agree_with_the_variance() -> None:
    w = scene.best_weight()
    cx, cy = scene.covs_with_portfolio(w)
    assert cx == cy == scene.port_var(w) == F(27, 800)
    assert w * cx + (1 - w) * cy == scene.port_var(w)
    assert (N["cx"], N["cy"]) == ("0.03375", "0.03375")


def test_the_sanity_checks() -> None:
    sx, sy = scene.SX, scene.SY
    assert sx / sy == F(2, 3)
    assert N["ratio"] == r"\frac{2}{3}"

    def best(r: F, a: F, b: F) -> F:
        return (b * b - r * a * b) / (a * a + b * b - 2 * r * a * b)

    assert best(F(2, 3), sx, sy) == 1
    assert best(F(9, 10), sx, sy) > 1
    assert best(F(1, 5), F(3, 10), F(3, 10)) == F(1, 2)
    assert best(F(0), sx, sy) == (sy**2) / (sx**2 + sy**2)


def test_the_simulation_lands_on_the_bowl() -> None:
    vols = scene.sim_vols()
    assert N["sim"] == "18.4"
    assert min(vols) == vols[3]
    assert abs(vols[3] - sqrt(27 / 800)) < 0.002
    assert abs(vols[2] - 0.2) < 0.003


def test_five_correlated_days() -> None:
    assert scene.days_var(5, F(1, 5)) == 9 * 100**2
    assert N["sd"] == "300"
    assert scene.days_var(5, F(0)) == 5 * 100**2
    assert N["isd"] == "223.6"
    assert round(0.5 * (1 + erf(-1 / sqrt(2))), 4) == 0.1587
    assert round(0.5 * (1 + erf(-300 / sqrt(5 * 100**2) / sqrt(2))), 4) == 0.0899


def test_the_diversification_floor() -> None:
    assert N["v20"] == "0.335"
    assert scene.variance_ratio(20, F(3, 10)) == F(67, 200)
    assert N["v20p"] == "11.58"
    assert N["floor"] == "10.95"
    assert scene.variance_ratio(10**6, F(3, 10)) - F(3, 10) < F(1, 10**5)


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
    assert len(script_lines(HERE)) == 86


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_the_page_has_what_the_video_says() -> None:
    for text in (
        "lowest\nat $w = \\frac{3}{4}$, volatility 18.4%",
        "with $b = -1$, $\\text{Var}(X - Y) = \\text{Var}(X) + \\text{Var}(Y) - 2\\,\\text{Cov}(X, Y)$",
        "linear in its second slot as well as its first",
        "The days are jointly normal, so the total\nis normal",
        "= 0.335$ of one asset's",
        "$\\frac{27}{800} = 0.03375$",
        "volatility is 18.37%",
        "0.1587",
        "0.62",
    ):
        assert text.replace("\n", " ") in PAGE.replace("\n", " "), text
