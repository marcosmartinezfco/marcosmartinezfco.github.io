from fractions import Fraction
from pathlib import Path

import numpy as np
from video_style import PEACH, lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_counts_match_the_page() -> None:
    assert scene.counts() == (100, 9900, 99, 99)
    assert scene.posterior() == Fraction(1, 2)


def test_weaker_test_gives_about_one_in_twelve() -> None:
    weak = Fraction(9, 10)
    assert scene.counts(weak, weak) == (100, 9900, 90, 990)
    assert scene.posterior(weak, weak) == Fraction(1, 12)


def test_bayes_rule_agrees_with_counting() -> None:
    assert scene.bayes(Fraction(1, 100), Fraction(99, 100), Fraction(1, 100)) == Fraction(1, 2)
    assert scene.bayes(Fraction(1, 100), Fraction(9, 10), Fraction(1, 10)) == Fraction(1, 12)


def test_each_positive_multiplies_the_odds_by_99() -> None:
    assert scene.after_positives(0) == Fraction(1, 100)
    assert scene.after_positives(1) == Fraction(1, 2)
    assert scene.after_positives(2) == Fraction(99, 100)


def test_pictures_show_the_counts() -> None:
    peach = scene.rgba(PEACH)
    everyone = scene.people_image(3)
    assert everyone.shape == (100, 100, 4)
    assert (everyone == peach).all(axis=2).sum() == 99
    left = scene.people_image(4)
    assert (left[:, :, 3] > 0).sum() == 198
    block = scene.positives_image(99, 99)
    assert (block == peach).all(axis=2).sum() == 99
    assert np.count_nonzero(block[:, :, 3]) == 198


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
