from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
FACES = range(1, 7)
SIXTH = Fraction(1, 6)


def moments(dist: dict[int, Fraction]) -> tuple[Fraction, Fraction]:
    mean = sum(s * p for s, p in dist.items())
    return mean, sum(s * s * p for s, p in dist.items()) - mean**2


def dice_total() -> dict[int, Fraction]:
    """Exact chances of the total when a die decides how many dice are added."""
    total: dict[int, Fraction] = {}
    run = {0: Fraction(1)}
    for _ in FACES:
        nxt: dict[int, Fraction] = {}
        for s, p in run.items():
            for f in FACES:
                nxt[s + f] = nxt.get(s + f, 0) + p * SIXTH
        run = nxt
        for s, p in run.items():
            total[s] = total.get(s, 0) + p * SIXTH
    return total


def coin_heads() -> dict[int, Fraction]:
    return {h: sum(SIXTH * Fraction(comb(n, h), 2**n) for n in FACES if h <= n) for h in range(7)}


def test_die_mean_and_variance() -> None:
    assert scene.die_mean() == Fraction(7, 2)
    assert scene.die_variance() == Fraction(35, 12)


def test_walk_cases_average_zero_with_variance_n() -> None:
    assert [scene.walk_case(n) for n in FACES] == [(0, n) for n in FACES]


def test_eve_gives_seven_halves_and_matches_the_direct_variance() -> None:
    mean, inside, between = scene.eve(scene.walk_cases())
    assert (mean, inside, between) == (0, Fraction(7, 2), 0)
    # direct: position distribution over the die and every path
    squares = sum(SIXTH * Fraction(sum(sum(p) ** 2 for p in product((1, -1), repeat=n)), 2**n) for n in FACES)
    assert squares == Fraction(7, 2)


def test_eve_matches_the_listed_dice_total() -> None:
    assert scene.random_sum_mean(scene.die_mean()) == Fraction(49, 4)
    inside, between = scene.random_sum_variance(scene.die_mean(), scene.die_variance())
    assert inside + between == Fraction(735, 16)
    assert r"\frac{7}{2} \cdot \frac{35}{12} \approx 10.2" in PAGE
    assert r"\frac{35}{12} \cdot \frac{49}{4} \approx 35.7" in PAGE
    assert round(float(inside), 1) == 10.2
    assert round(float(between), 1) == 35.7
    assert moments(dice_total()) == (Fraction(49, 4), Fraction(735, 16))
    mean, i2, b2 = scene.eve([(SIXTH, n * scene.die_mean(), n * scene.die_variance()) for n in FACES])
    assert mean == Fraction(49, 4)
    assert i2 + b2 == Fraction(735, 16)


def test_coins_game_matches_the_listing() -> None:
    mu, sigma2 = Fraction(1, 2), Fraction(1, 4)
    assert scene.random_sum_mean(mu) == Fraction(7, 4)
    inside, between = scene.random_sum_variance(mu, sigma2)
    assert (inside, between, inside + between) == (Fraction(7, 8), Fraction(35, 48), Fraction(77, 48))
    assert inside == Fraction(42, 48)
    assert round(float(inside + between), 1) == 1.6
    sentence = r"In 48ths: $\frac{7}{8} = \frac{42}{48}$, "
    sentence += r"so $\frac{42}{48} + \frac{35}{48} = \frac{77}{48} \approx 1.6$."
    assert sentence in PAGE
    assert moments(coin_heads()) == (Fraction(7, 4), Fraction(77, 48))


def test_order_desk() -> None:
    mean, var = scene.desk()
    assert (mean, var) == (50, 290)
    assert round(var**0.5, 1) == 17.0


def test_wald_and_the_split_check_agree() -> None:
    tail = float(sum(Fraction(5, 6) ** (k - 1) for k in range(1, 400)))
    assert abs(tail - 6) < 1e-9
    assert scene.wald_mean() == 21
    assert scene.split_check() == 21
    assert scene.wald_mean() - 6 == 15


def test_simulation_lands_within_a_tenth_of_twenty_one() -> None:
    assert abs(scene.simulate_average() - 21) < 0.1


def test_sample_play_is_a_game_that_stops_at_the_first_six() -> None:
    assert scene.SAMPLE_PLAY[-1] == 6
    assert 6 not in scene.SAMPLE_PLAY[:-1]
    assert sum(scene.SAMPLE_PLAY) == 16


def test_script_sections_and_line_length() -> None:
    headings = [x for x in (HERE / "script.md").read_text().splitlines() if x.startswith("## ")]
    assert [h.split(". ", 1)[1] for h in headings] == [
        "The question",
        "The average position",
        "Eve's law",
        "Random sums",
        "The coins game",
        "An order desk",
        "When the count depends on the draws",
        "Recap",
    ]
    assert all(len(line.split()) <= 40 for line in script_lines(HERE))


def test_scene_follows_the_code_rules() -> None:
    source = (HERE / "scene.py").read_text()
    assert off_palette(source) == []
    assert "import manim as mn" in source
    assert "import *" not in source
    code = [x for x in source.splitlines() if x.strip() and not x.strip().startswith("#")]
    assert len(code) <= 300
