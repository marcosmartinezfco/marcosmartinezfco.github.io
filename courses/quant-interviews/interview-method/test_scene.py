from fractions import Fraction
from itertools import product
from pathlib import Path

import numpy as np
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_hh_first_chance_matches_the_page() -> None:
    assert scene.hh_first_chance() == Fraction(1, 4)
    assert 1 - scene.hh_first_chance() == Fraction(3, 4)


def test_first_pattern_reads_a_flip_sequence() -> None:
    assert scene.first_pattern("HH") == "HH"
    assert scene.first_pattern("THH") == "TH"
    assert scene.first_pattern("HTH") == "TH"
    assert scene.first_pattern("HT") is None


def test_exhaustive_race_over_twelve_flips_gives_a_quarter() -> None:
    wins = sum(scene.first_pattern("".join(seq)) == "HH" for seq in product("HT", repeat=12))
    assert Fraction(wins, 2**12) == Fraction(1, 4)


def test_a_tails_in_the_first_two_flips_means_tails_heads_wins() -> None:
    for leaf in ("HT", "TH", "TT"):
        ends = {scene.first_pattern(leaf + "".join(rest)) for rest in product("HT", repeat=8)}
        assert ends <= {"TH", None}
        assert scene.leaf_winner(leaf) == "TH"


def test_simulated_races_land_near_a_quarter() -> None:
    winners = scene.simulated_races()
    assert len(winners) == 800
    assert abs(winners.count("HH") / 800 - 0.25) < 0.03


def test_stick_triangle_chance_matches_the_page() -> None:
    assert scene.triangle_chance() == Fraction(1, 4)
    assert scene.triangle_chance() / 2 == Fraction(1, 8)
    pieces = np.sort(np.random.default_rng(1).random((20000, 2)), axis=1)
    sides = np.stack([pieces[:, 0], pieces[:, 1] - pieces[:, 0], 1 - pieces[:, 1]], axis=1)
    assert abs(float(np.mean(sides.max(axis=1) < 0.5)) - 0.25) < 0.01


def test_duel_matches_the_page() -> None:
    now, other, restart = scene.duel_split()
    assert (now, other, restart) == (Fraction(1, 6), Fraction(5, 36), Fraction(25, 36))
    assert scene.alice_chance() == Fraction(6, 11)
    assert round(float(scene.alice_chance()), 3) == 0.545


def test_duel_with_two_dice_for_bob_matches_the_page() -> None:
    now, bob, restart = scene.duel_split(2)
    assert now + bob + restart == 1
    assert restart == Fraction(5, 6) * Fraction(25, 36)
    assert scene.alice_chance(2) == Fraction(36, 91)
    assert round(float(scene.alice_chance(2)), 3) == 0.396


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
    assert len(script_lines(HERE)) == 31


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
