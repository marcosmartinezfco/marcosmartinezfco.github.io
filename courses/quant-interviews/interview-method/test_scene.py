from fractions import Fraction
from itertools import product
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
F = Fraction


def test_hh_first_chance_matches_the_page() -> None:
    assert scene.hh_first_chance() == F(1, 4)
    assert 1 - scene.hh_first_chance() == F(3, 4)


def test_first_pattern_reads_a_flip_sequence() -> None:
    assert scene.first_pattern("HH") == "HH"
    assert scene.first_pattern("THH") == "TH"
    assert scene.first_pattern("HTH") == "TH"
    assert scene.first_pattern("HT") is None


def test_exhaustive_race_over_twelve_flips_gives_a_quarter() -> None:
    wins = sum(scene.first_pattern("".join(seq)) == "HH" for seq in product("HT", repeat=12))
    assert F(wins, 2**12) == F(1, 4)


def test_a_tails_in_the_first_two_flips_means_tails_heads_wins() -> None:
    for leaf in ("HT", "TH", "TT"):
        ends = {scene.first_pattern(leaf + "".join(rest)) for rest in product("HT", repeat=8)}
        assert ends <= {"TH", None}
        assert scene.leaf_winner(leaf) == "TH"
    assert scene.leaf_winner("HH") == "HH"


def test_every_number_said_is_computed() -> None:
    assert F(1, 2) * F(1, 2) == F(1, 4)  # each outcome: a half times a half
    assert 3 * F(1, 4) == F(3, 4)  # the other three outcomes
    winners = scene.simulated_races()
    assert len(winners) == scene.RACES == 800
    share = winners.count("HH") / scene.RACES
    assert abs(share - 0.25) < 0.03  # "about a quarter of them, not a half"


def test_the_routine_has_seven_moves_and_the_race_uses_five() -> None:
    assert scene.MOVES == ("Restate", "Guess", "Small case", "Draw it", "Symmetry", "Work backwards", "Check")
    assert [scene.MOVES[i] for i in scene.USED] == ["Restate", "Guess", "Small case", "Draw it", "Check"]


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
    assert len(script_lines(HERE)) == 29
    assert scene.CHAPTERS == ("The coin race", "Small case", "Check", "The routine")


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []
