from fractions import Fraction
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())


def test_red_share_is_a_fair_game() -> None:
    assert scene.share(scene.shuffled(), 0) == Fraction(1, 2)
    red, black = scene.next_share(26, 52, True), scene.next_share(26, 52, False)
    assert (red, black) == (Fraction(25, 51), Fraction(26, 51))
    assert (red + black) / 2 == Fraction(1, 2)
    for r, n in (
        (26, 52),
        (10, 17),
        (3, 9),
    ):  # the page's algebra: r/N * (r-1)/(N-1) + (N-r)/N * r/(N-1) = r/N
        mean = Fraction(r, n) * scene.next_share(r, n, True) + Fraction(n - r, n) * scene.next_share(
            r, n, False
        )
        assert mean == Fraction(r, n)


def test_small_deck_rule_wins_half() -> None:
    assert len(scene.small_orders()) == 6
    assert sum(scene.small_wins()) == 3


def test_ahead_game_matches_the_page() -> None:
    win, behind, avg = scene.ahead_game()
    assert (win, behind, avg) == (Fraction(193, 256), Fraction(63, 256), Fraction(-193, 63))
    assert behind * 1024 == 252
    assert win + behind * avg == 0


def test_doubling_matches_the_page() -> None:
    wiped, loss, profit = scene.doubling()
    assert (wiped, loss, profit) == (Fraction(1, 1024), 1023, 0)
    assert sum(2**i for i in range(10)) == 1023
    assert 1 / Fraction(1, 2) == 2


def test_quotes_match_the_page() -> None:
    assert scene.quote(12, 1) == Fraction(127, 4)
    assert scene.quote(13, 2) == Fraction(299, 11)
    assert all(scene.quote(s, 2) == Fraction(9 * s + 182, 11) for s in range(3, 26))
    seconds = scene.second_quotes()
    assert len(seconds) == 12
    assert sum(seconds) / 12 == Fraction(127, 4)
    thirds = [q for _, q in scene.third_quotes()]
    assert len(thirds) == 11
    assert sum(thirds) / 11 == Fraction(299, 11)
    assert scene.moves() == (5, Fraction(918, 275), 6, Fraction(153, 55))


def test_stopping_deck_values_match_the_page() -> None:
    assert (scene.value(1, 1), scene.value(2, 2)) == (Fraction(1, 2), Fraction(2, 3))
    assert round(float(scene.value(26, 26)), 4) == 2.6245


def test_script_has_the_six_lesson_sections() -> None:
    headings = [h for h in (HERE / "script.md").read_text().splitlines() if h.startswith("## ")]
    assert [h.split(". ", 1)[1] for h in headings] == [
        "The question",
        "Intuition",
        "Derivation",
        "Demonstration",
        "Back to the question",
        "Recap",
    ]
    lines = script_lines(HERE)
    assert len(lines) == 61
    assert max(len(line.split()) for line in lines) <= 40


def test_scene_uses_only_the_palette() -> None:
    assert off_palette((HERE / "scene.py").read_text()) == []


def test_numbers_are_on_the_page() -> None:
    for value in (
        r"\frac{193}{256} - \frac{63}{256} \cdot \frac{193}{63} = 0",
        r"-\frac{193}{63}",
        "252 of the 1024 paths",
        "3 of the 6 orders",
        r"\frac{9s + 182}{11}",
        r"\frac{91 - s}{11}",
        r"\frac{127}{4}",
        r"\frac{299}{11}",
        r"\frac{25}{51}",
        r"\frac{26}{51}",
        r"\frac{26}{52}",
        "918 over 275",
        "153 over 55",
        "1 over 1024 times 1023",
        "1,023",
        r"V(0, b) = 0",
        r"V(r, 0) = r",
        r"V = \frac{1}{2}",
        r"V = \frac{2}{3}",
        "2.6245",
    ):
        assert value in PAGE
