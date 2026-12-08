from fractions import Fraction
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent


def test_pmf_of_the_larger_matches_the_page() -> None:
    assert [scene.count_max(k) for k in range(1, 7)] == [1, 3, 5, 7, 9, 11]
    assert all(scene.chance(scene.count_max(k)) == Fraction(2 * k - 1, 36) for k in range(1, 7))
    assert sum(scene.chance(scene.count_max(k)) for k in range(1, 7)) == 1


def test_cdf_shortcut_agrees_with_counting() -> None:
    assert all(
        scene.cdf_max(k)
        == sum(scene.chance(scene.count_max(j)) for j in range(1, k + 1))
        == Fraction(k * k, 36)
        for k in range(1, 7)
    )
    assert scene.cdf_max(4) == Fraction(16, 36)
    assert 1 - scene.cdf_max(4) == Fraction(20, 36) == Fraction(5, 9)


def test_smaller_die_is_the_larger_reversed() -> None:
    assert [scene.count_min(k) for k in range(1, 7)] == [11, 9, 7, 5, 3, 1]
    assert all(scene.chance(scene.count_min(k)) == scene.chance(scene.count_max(7 - k)) for k in range(1, 7))
    assert sum(scene.count_min(j) for j in range(4, 7)) == 9


def test_payoff_game() -> None:
    assert scene.payoff_pmf(1) == {3: Fraction(1, 2), -2: Fraction(1, 2)}
    assert scene.payoff_pmf(2) == {6: Fraction(1, 4), 1: Fraction(1, 2), -4: Fraction(1, 4)}
    assert scene.p_ahead(2) == Fraction(3, 4)


def test_larger_and_smaller_are_dependent() -> None:
    assert scene.chance(scene.joint_cells()) == Fraction(1, 18) == Fraction(2, 36)
    assert scene.chance(scene.count_max(6)) * scene.chance(scene.count_min(1)) == Fraction(121, 1296)
    assert scene.chance(scene.joint_cells()) != scene.chance(scene.count_max(6)) * scene.chance(
        scene.count_min(1)
    )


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
    assert len(script_lines(HERE)) == 33


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_smaller_die_matches_the_page() -> None:
    page = " ".join((HERE / "page.mdx").read_text().split())
    assert "Each die is at least $k$ on $7 - k$ faces" in page
    assert r"for $k = 4$ it is $\left(\frac{3}{6}\right)^2 = \frac{9}{36}$" in page
