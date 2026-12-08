from fractions import Fraction
from pathlib import Path

import numpy as np
import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
F = Fraction


def test_the_price_matches_the_page() -> None:
    assert scene.price() == F(593, 72)
    assert scene.tail_sum() == [36, 35, 32, 27, 20, 11]
    assert F(sum(scene.tail_sum()), 36) == F(161, 36)
    assert scene.lower_cells() == [11, 9, 7, 5, 3, 1]
    assert sum(scene.lower_cells()) == 36
    assert sum(scene.lower_cells()[:3]) == 27
    assert scene.low_part() == F(271, 72)
    assert F(161, 36) + F(271, 72) == F(593, 72)
    assert round(float(scene.price()), 2) == 8.24
    for text in (
        r"\frac{593}{72}",
        r"\frac{161}{36}",
        r"\frac{271}{72}",
        r"\frac{13 - 2k}{36}",
        "21}{8}",
        "41}{36}",
    ):
        assert text in PAGE, text


def test_the_rule_and_the_pmf_agree_with_the_price() -> None:
    assert sum(k * p for k, p in scene.payout_pmf().items()) == scene.price()
    for kw, worth, threshold in (({}, F(7, 2), 3), ({"cost": 1}, F(5, 2), 2), ({"sides": 8}, F(9, 2), 4)):
        sides = kw.get("sides", 6)
        assert F(sides + 1, 2) - kw.get("cost", 0) == worth
        rerolled = [lo for lo in range(1, sides + 1) if scene.best(lo, sides, **kw) > lo + sides]
        assert max(rerolled) == threshold
    assert round(161 / 36, 2) == 4.47
    assert round(float(scene.price()), 3) == 8.236
    for text in (
        r"P(\max \le k) = \frac{k^2}{36}",
        "36+35+32+27+20+11",
        "the corners below hold 0, 1, 4, 9, 16, 25 cells",
        "$13 - 2k$ pairs: 11, 9, 7, 5, 3, 1",
        "upper 1% point, 2.326",
        "1.645 for 5%",
        r"2.2577 \times 10 = 22.58",
        r"\frac{7}{2} + \frac{7}{2} = 7",
        r"6 + \frac{17}{4} = \frac{41}{4}",
        "0.9914",
        r"\frac{161}{36} \approx 4.47",
        "8.236",
        "within half a percentage point",
    ):
        assert text in PAGE, text


def test_the_walk_matches_the_page() -> None:
    spots, first, steps = {0: 1.0}, 0.0, 0
    exit_by = {}
    while sum(spots.values()) > 1e-12 and steps < 5000:
        nxt: dict[int, float] = {}
        for x, m in spots.items():
            for y in (x - 1, x + 1):
                if abs(y) == scene.WALL:
                    first += m / 2 * (y > 0)
                    exit_by[steps + 1] = exit_by.get(steps + 1, 0) + m / 2
                else:
                    nxt[y] = nxt.get(y, 0) + m / 2
        spots, steps = nxt, steps + 1
    assert first == pytest.approx(0.5)
    assert sum(t * m for t, m in exit_by.items()) == pytest.approx(scene.WALL**2)
    assert sum(m for t, m in exit_by.items() if t <= 100) == pytest.approx(float(scene.walk_exit()))
    assert round(float(scene.walk_exit()), 4) == 0.9914


def test_the_simulation_is_close() -> None:
    rng = np.random.default_rng(2026)
    a, b = rng.integers(1, 7, size=(2, 1_000_000))
    lo, hi = np.minimum(a, b), np.maximum(a, b)
    total = hi + np.where(lo <= 3, rng.integers(1, 7, size=a.size), lo)
    assert abs(total.mean() - float(scene.price())) < 0.01


def test_the_swing_matches_the_page() -> None:
    assert scene.variance() == F(26423, 5184)
    assert round(float(scene.variance()), 2) == 5.10
    assert round(scene.sigma(), 2) == 2.26
    assert round(35 / 6, 2) == 5.83
    assert scene.price() - 7 == F(89, 72)
    assert round(float(scene.price() - 7), 2) == 1.24
    for text in (r"\frac{26423}{5184}", r"\frac{35}{6}", r"\frac{89}{72}"):
        assert text in PAGE, text


def test_the_market_matches_the_page() -> None:
    assert round(scene.sigma() * 10, 2) == 22.58
    assert round(scene.sigma(), 4) == 2.2577
    assert round(scene.loss_chance(), 4) == 0.0134
    assert 0.5 * 10 / scene.sigma() == pytest.approx(2.2147, abs=1e-4)
    assert round(scene.half_width(), 3) == 0.525
    for text in ("22.58", "0.0134", "2.2147", "0.525", "2.326", "2.2577", "20,000"):
        assert text in PAGE, text


def test_the_simulated_sessions_agree() -> None:
    rng = np.random.default_rng(7)
    pmf = scene.payout_pmf()
    values, probs = np.array(list(pmf)), np.array([float(p) for p in pmf.values()])
    pay = rng.choice(values, p=probs, size=(20_000, 100))
    side = rng.choice([-1, 1], size=pay.shape)
    net = (0.5 + side * (float(scene.price()) - pay)).sum(axis=1)
    assert abs((net < 0).mean() - 0.0134) < 0.005


def test_the_requotes_match_the_page() -> None:
    assert [scene.requote(x) for x in range(1, 7)] == [7, F(43, 6), F(15, 2), F(33, 4), F(37, 4), F(41, 4)]
    assert sum(scene.requote(x) for x in range(1, 7)) / 6 == scene.price()
    assert scene.requote(6) - scene.price() == F(145, 72)
    assert 6 + F(17, 4) == scene.requote(6)
    assert round(float(scene.requote(6) - scene.price()), 2) == 2.01
    assert [scene.informed_loss(h) for h in (F(1, 2), F(1), F(3, 2))] == [F(257, 432), F(2, 9), F(37, 432)]
    assert scene.informed_loss(F(145, 72)) == 0
    assert scene.WALL**2 == 25
    for text in (
        r"\frac{43}{6}",
        r"\frac{145}{72}",
        r"\frac{257}{432}",
        r"\frac{37}{432}",
        r"5 \times 5 = 25",
    ):
        assert text in PAGE, text


def test_the_rule_changes_match_the_page() -> None:
    assert scene.price(cost=1) == F(91, 12)
    assert scene.price(sides=8) == F(341, 32)
    assert scene.price(rerolls=2) == F(1295, 144)
    assert [round(float(v), 2) for v in (F(91, 12), F(341, 32), F(1295, 144))] == [7.58, 10.66, 8.99]
    for text in (r"\frac{91}{12}", r"\frac{341}{32}", r"\frac{1295}{144}", "7.58", "10.66", "8.99"):
        assert text in PAGE, text


def test_script_has_the_four_project_sections() -> None:
    headings = [h for h in (HERE / "script.md").read_text().splitlines() if h.startswith("## ")]
    assert [h.split(". ", 1)[1] for h in headings] == ["Goal", "Method", "Result", "What it means"]
    lines = script_lines(HERE)
    assert len(lines) == 69
    assert max(len(line.split()) for line in lines) <= 40


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
