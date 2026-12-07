from fractions import Fraction
from pathlib import Path

import pytest
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
F = Fraction


@pytest.mark.parametrize(
    ("tape", "beliefs"),
    [("BBBB", [F(3, 5), F(9, 13), F(27, 35), F(81, 97)]), ("BBS", [F(3, 5), F(9, 13), F(3, 5)])],
)
def test_beliefs_match_the_page(tape: str, beliefs: list[Fraction]) -> None:
    assert scene.beliefs(tape) == beliefs
    for belief in beliefs:
        assert rf"\frac{{{belief.numerator}}}{{{belief.denominator}}}" in PAGE


@pytest.mark.parametrize("tape", ["BSB", "SBB"])
def test_only_the_net_buys_matter(tape: str) -> None:
    assert scene.beliefs(tape)[-1] == F(3, 5)


def test_three_buys_are_twenty_seven_to_eight() -> None:
    odds = scene.to_odds(scene.HALF) * scene.ratio("B") ** 3
    assert odds == F(27, 8)
    assert scene.to_prob(odds) == F(27, 35) == scene.beliefs("BBB")[2]
    assert scene.ratio("B") == F(3, 2)
    assert scene.ratio("S") == F(2, 3)
    assert r"\frac{27}{35} = 0.7714" in PAGE
    assert round(27 / 35, 4) == 0.7714


def test_direct_count_matches_the_page() -> None:
    up, down = scene.BUY_UP**3, scene.BUY_DOWN**3
    assert (float(up), float(down)) == (0.216, 0.064)
    assert up / (up + down) == F(27, 35)
    assert "0.216" in PAGE
    assert "0.064" in PAGE


def test_first_update_matches_the_count_of_a_thousand_days() -> None:
    up_days, down_days = 500, 500
    buys_up, buys_down = int(up_days * scene.BUY_UP), int(down_days * scene.BUY_DOWN)
    assert (buys_up, buys_down) == (300, 200)
    assert F(buys_up, buys_up + buys_down) == scene.posterior(scene.HALF, "B") == F(3, 5)
    assert scene.to_odds(F(3, 5)) == F(3, 2)


def test_posterior_agrees_with_bayes_rule_written_out() -> None:
    prior = F(1, 2)
    evidence = scene.BUY_UP * prior + scene.BUY_DOWN * (1 - prior)
    assert scene.BUY_UP * prior / evidence == scene.posterior(prior, "B")


def test_second_buy_and_total_probability() -> None:
    first = F(3, 5)
    assert (first * scene.BUY_UP, (1 - first) * scene.BUY_DOWN) == (F(36, 100), F(16, 100))
    assert scene.posterior(first, "B") == F(9, 13)
    assert F(1, 2) == scene.BUY_UP * scene.HALF + scene.BUY_DOWN * (1 - scene.HALF)
    assert F(3, 10) == scene.BUY_UP * scene.HALF


def test_one_buy_and_second_buy_match_the_page() -> None:
    assert F(3, 10) / F(1, 2) == F(3, 5)
    assert (F(3, 5) * F(6, 10), F(2, 5) * F(4, 10)) == (F(36, 100), F(16, 100))
    assert F(36, 100) / (F(36, 100) + F(16, 100)) == F(9, 13)
    assert (500 * F(6, 10), 500 * F(4, 10)) == (300, 200)
    for value in (
        r"0.6 \times \frac{1}{2} + 0.4 \times \frac{1}{2} = \frac{1}{2}",
        r"\frac{0.3}{0.5} = \frac{3}{5}",
        "300 of the 500 up days and 200 of the 500 down days",
        r"\frac{3}{5} \times 0.6 = 0.36",
        r"\frac{2}{5} \times 0.4 = 0.16",
        r"\frac{0.36}{0.36 + 0.16} = \frac{9}{13}",
    ):
        assert value in PAGE


def test_rare_ratios_and_counts_match_the_page() -> None:
    one, nine = F(99, 100), F(9, 10)
    assert scene.counts(one, one) == (100, 9900, 99, 99)
    assert scene.counts(nine, nine) == (100, 9900, 90, 990)
    assert one / (1 - one) == 99
    assert nine / (1 - nine) == 9
    for value in (
        "100 are sick and 9,900 are healthy",
        "1% of 9,900",
        r"\frac{0.99}{0.01} = 99",
        "10% of 9,900",
        r"\frac{0.9}{0.1} = 9",
        r"\frac{1}{99} \times 9 = \frac{1}{11}",
    ):
        assert value in PAGE


def test_rare_test_counts_and_odds_match_the_page() -> None:
    one, nine = F(99, 100), F(9, 10)
    assert scene.counts(one, one) == (100, 9900, 99, 99)
    assert scene.to_prob(scene.rare_odds(one, one)) == F(1, 2)
    assert scene.counts(nine, nine) == (100, 9900, 90, 990)
    assert scene.rare_odds(nine, nine) == F(1, 11)
    assert scene.to_prob(F(1, 11)) == F(1, 12)
    assert scene.rare_odds(one, one, 2) == 99
    assert scene.to_prob(F(99)) == F(99, 100)
    for value in (r"\frac{1}{2}", r"\frac{1}{12}", r"\frac{99}{100}", r"\frac{1}{11}"):
        assert value in PAGE


def test_rare_odds_are_shown_with_colons() -> None:
    assert scene.odds_tex(F(99, 100), F(99, 100)) == r"1 : 99 \times 99 = 1 : 1 \Rightarrow \tfrac{1}{2}"
    assert scene.odds_tex(F(9, 10), F(9, 10)) == r"1 : 99 \times 9 = 1 : 11 \Rightarrow \tfrac{1}{12}"


def test_second_positive_odds() -> None:
    two = scene.rare_odds(F(99, 100), F(99, 100), 2)
    assert (two, scene.to_prob(two)) == (99, F(99, 100))
    assert r"1 : 1 \times 99 = {two} : 1" in (HERE / "scene.py").read_text()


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
    assert len(script_lines(HERE)) == 44


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
