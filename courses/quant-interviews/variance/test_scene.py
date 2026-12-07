from fractions import Fraction
from math import comb
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
F = Fraction
N = scene.numbers()
GAME, DIE, ODD = scene.GAME, scene.DIE, scene.ODD_LOSES_3
PAGE = " ".join((HERE / "page.mdx").read_text().split())


def test_one_roll_of_the_game() -> None:
    assert scene.mean(GAME) == F(1, 2)
    assert scene.second_moment(GAME) == F(13, 2)
    assert scene.variance(GAME) == F(25, 4)
    assert 3 - scene.mean(GAME) == F(5, 2)
    assert -2 - scene.mean(GAME) == F(-5, 2)
    assert F(5, 2) ** 2 == F(25, 4)
    assert (N["m"], N["e"], N["v"], N["d"], N["q"]) == (
        r"\frac{1}{2}",
        r"\frac{13}{2}",
        r"\frac{25}{4}",
        r"\frac{5}{2}",
        r"\frac{1}{4}",
    )
    assert N["per"] == "50"


def test_hundred_rolls() -> None:
    assert (N["v100"], N["sd100"], N["sds"]) == ("625", "25", "2")


def test_behind_chance() -> None:
    assert (N["behind"], N["one"]) == ("0.0176", "57")
    assert scene.behind_exact() == sum(comb(100, k) for k in range(40)) / 2**100


def test_seeded_games() -> None:
    totals = scene.totals()
    assert len(totals) == 2000
    assert round(float(totals.mean())) == 50
    assert round(float(totals.std())) == 25
    assert int((totals < 0).sum()) == 34
    assert round(100 * 34 / 2000, 1) == 1.7
    assert set((totals + 200) % 5) == {0}


def test_dice_and_the_trap() -> None:
    assert (N["de"], N["dm"], N["dv"]) == (r"\frac{91}{6}", r"\frac{49}{4}", r"\frac{35}{12}")
    assert (N["d2"], N["d4"]) == (r"\frac{35}{6}", r"\frac{35}{3}")
    assert N["d2m"] == "7"
    assert F(6**2 - 1, 12) == scene.variance(DIE)
    assert scene.variance(DIE) * 2 == F(35, 6)
    assert scene.variance(DIE) * 4 == F(35, 3)


def test_the_rule_change() -> None:
    assert scene.mean(ODD) == 0
    assert (N["ov"], N["ozd"], N["o100"]) == ("9", "3", "30")


def test_five_coins() -> None:
    score = scene.five_coins()
    assert scene.mean(score) == 0
    assert (N["c1"], N["c3"], N["c5"], N["num5"], N["five"]) == ("20", "10", "2", "160", "5")
    assert scene.variance(score) == 5
    assert N["sd5"] == "2.24"
    assert (N["vb"], 4 * F(5, 4)) == (r"\frac{5}{4}", 5)


def test_counts_and_waits() -> None:
    assert (N["bin"], N["pois"], N["sl"], N["fill"], N["nofill"]) == ("2.991", "3", "1000", "0.003", "0.997")
    assert (N["w"], N["c13"], N["m2"], N["w36"], N["vt"]) == ("6", "13", "66", "36", "30")
    p = F(1, 6)
    assert (1 - p) / p**2 == 30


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
    assert len(script_lines(HERE)) == 92


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_numbers_added_to_the_page() -> None:
    assert (
        "A seeded run of 2000 such games gave a mean near 50, a standard deviation near 25, "
        "and 34 games (1.7 percent) ending behind" in PAGE
    )
    assert r"\frac{91}{6} - \frac{49}{4} = \frac{35}{12}" in PAGE
    assert r"since $I^2 = I$ gives $E[I^2] = p$" in PAGE
    assert r"\frac{160}{32} = 5" in PAGE
