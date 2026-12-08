from fractions import Fraction
from itertools import product
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
F = Fraction


def test_cards_match_the_page() -> None:
    assert scene.card_mean() == 7
    assert 4 * scene.card_mean() == scene.PRICE == 28
    assert scene.rest_mean(12) == F(79, 12)
    assert scene.quote(12) == F(127, 4)
    assert scene.mean_quote() == 28


def test_quote_formula_is_three_x_plus_ninety_one_over_four() -> None:
    assert all(scene.quote(x) == F(3 * x + 91, 4) for x in scene.RANKS)
    assert [scene.quote(x) for x in (1, 7, 13)] == [F(47, 2), 28, F(65, 2)]


def test_every_deal_agrees_with_the_formula() -> None:
    averages = scene.deal_averages()
    assert all(averages[x] == scene.quote(x) for x in scene.RANKS)
    assert sum(averages.values()) / 13 == 28
    assert 13 * 12 * 11 * 10 == 17160
    assert 17160 // 13 == 1320


def test_variants_match_the_page() -> None:
    assert scene.heads_mean() == F(7, 4)
    assert F(7, 2) == scene.FACE_MEAN
    assert scene.three_dice_mean() == F(14, 3)
    assert sum(1 for r in product(range(1, 7), repeat=3) if sum(r) == 14) == 15
    assert scene.wait_mean() == F(49, 20)
    assert [scene.wait_given(k) for k in range(1, 7)] == [1, F(6, 5), F(3, 2), 2, 3, 6]
    assert sum(scene.wait_given(k) for k in range(1, 7)) == F(147, 10)


def test_slope_label_and_step_one_equation_match_the_page() -> None:
    averages = scene.deal_averages()
    assert all(averages[x + 1] - averages[x] == F(3, 4) for x in range(1, 13))
    assert float(scene.quote(12)) == 31.75
    now, bob, restart = scene.duel_terms()
    assert now / (1 - restart) == F(6, 11)
    assert now * 1 + bob * 0 + restart * F(6, 11) == F(6, 11)


def test_wait_given_first_roll_is_a_geometric_mean() -> None:
    for k in range(1, 7):
        chance = 1 - (k - 1) / 6
        assert abs(sum(chance * (1 - chance) ** j * (j + 1) for j in range(2000)) - 1 / chance) < 1e-9
        assert scene.wait_given(k) == F(1) / F(7 - k, 6)


def test_step_one_terms_match_its_video() -> None:
    now, bob, restart = scene.duel_terms()
    assert (now, bob, restart) == (F(1, 6), F(5, 36), F(25, 36))
    assert now + bob + restart == 1
    assert now / (1 - restart) == F(6, 11)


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
    assert len(script_lines(HERE)) == 46


def test_no_line_is_over_forty_words() -> None:
    assert max(len(line.split()) for line in script_lines(HERE)) <= 40


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_numbers_are_on_the_page() -> None:
    for value in (
        "17,160 ordered deals, 1,320 for each first card",
        r"raises it by $\frac{3}{4}$",
        r"\frac{25}{36}\,a$",
        r"so $a = \frac{6}{11}$",
        r"the waits are 1, $\frac{6}{5}$, $\frac{3}{2}$, 2, 3 and 6, which sum to 14.7",
        r"$\frac{14.7}{6} = 2.45$",
        r"\frac{49}{20}",
        r"\frac{127}{4} = 31.75",
    ):
        assert value in PAGE
