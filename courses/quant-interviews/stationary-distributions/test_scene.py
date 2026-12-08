import itertools
from fractions import Fraction
from pathlib import Path

import numpy as np
from video_style import lesson_scene, off_palette
from voice_track import script_lines

scene = lesson_scene(__file__)
HERE = Path(__file__).parent
PAGE = " ".join((HERE / "page.mdx").read_text().split())
CORNER = (0, 0)


def test_knight_numbers_match_the_page() -> None:
    graph = scene.moves(scene.KNIGHT)
    assert scene.edges(graph) == 168
    assert 2 * scene.edges(graph) == sum(len(v) for v in graph.values()) == 336
    assert len(graph[CORNER]) == 2
    assert scene.KNIGHT_BOXES == 84 == 42 + 42
    for text in ("168 edges", "336", "$42 + 42 = 84$", "168 moves"):
        assert text in PAGE


def test_return_time_by_a_linear_solve() -> None:
    graph = scene.moves(scene.KNIGHT)
    others = [s for s in graph if s != CORNER]
    index = {s: i for i, s in enumerate(others)}
    q = np.zeros((63, 63))
    for s in others:
        for t in graph[s]:
            if t != CORNER:
                q[index[s], index[t]] = 1 / len(graph[s])
    hit = np.linalg.solve(np.eye(63) - q, np.ones(63))
    assert abs(1 + sum(hit[index[t]] for t in graph[CORNER]) / 2 - 168) < 1e-9


def test_degree_proportional_pi_satisfies_detailed_balance() -> None:
    for graph in (scene.moves(scene.KNIGHT), scene.moves(scene.KING)):
        total = sum(len(v) for v in graph.values())
        for s, nbrs in graph.items():
            for t in nbrs:
                assert Fraction(len(nbrs), total) * Fraction(1, len(nbrs)) == Fraction(1, total)
                assert s in graph[t]


def test_knight_simulation_agrees() -> None:
    visits, gap = scene.knight_run()
    assert visits > 2000
    assert abs(gap - 168) < 8


def test_king_and_cube_numbers() -> None:
    assert scene.KING_EDGES == (56, 56, 98)
    assert sum(scene.KING_EDGES) == 210
    king = scene.moves(scene.KING)
    assert 2 * scene.edges(king) == 420
    assert len(king[CORNER]) == 3
    assert Fraction(420, 3) == 140
    assert scene.edges(scene.CUBE) == 12
    assert all(len(v) == 3 for v in scene.CUBE.values())
    assert Fraction(3, 24) == Fraction(1, 8)
    for text in ("210", "420", "140", "8 steps", "98"):
        assert text in PAGE


def test_market_chain_matches_the_page() -> None:
    calm, volatile = scene.two_state_pi()
    assert (calm, volatile) == (Fraction(3, 4), Fraction(1, 4))
    p = np.array([[float(x) for x in row] for row in scene.CALM])
    pi = np.array([float(calm), float(volatile)])
    assert np.allclose(pi @ p, pi)
    wait, total = scene.volatile_return()
    assert (wait, total) == (10, 4)
    assert total == 1 / volatile
    assert "0.9" in PAGE
    assert "0.7" in PAGE
    assert "\\frac{3}{4}" in PAGE


def test_market_simulation_settles_near_a_quarter() -> None:
    for start in (0, 1):
        share = scene.volatile_days(start).mean()
        assert 0.2 < share < 0.3
    assert scene.volatile_days(0)[0] == 0
    assert scene.volatile_days(1)[0] == 1


def test_inventory_balance() -> None:
    pi = scene.inventory_pi()
    assert pi == [Fraction(n, 31) for n in (16, 8, 4, 2, 1)]
    assert all(pi[k] * Fraction(1, 3) == pi[k + 1] * Fraction(2, 3) for k in range(4))
    assert "(16, 8, 4, 2, 1)/31" in PAGE


def test_classes_and_periods() -> None:
    graph = scene.FIVE

    def reach(s: int) -> set[int]:
        seen, todo = {s}, [s]
        while todo:
            for t in graph[todo.pop()]:
                if t not in seen:
                    seen.add(t)
                    todo.append(t)
        return seen

    found = {tuple(sorted(t for t in reach(s) if s in reach(t))) for s in graph}
    assert sorted(found) == [(0, 1), (2,), (3, 4)] == list(scene.CLASSES)
    assert reach(3) == {3, 4}
    assert reach(0) == {0, 1, 2, 3, 4}
    assert scene.period(graph, 3)[1] == 2
    back, g = scene.period(scene.moves(scene.KNIGHT), CORNER)
    assert (back[:3], g) == ([2, 4, 6], 2)
    assert "period 2" in PAGE


def test_numbers_added_to_the_page() -> None:
    visits, gap = scene.knight_run()
    assert (visits, f"{gap:.1f}") == (2358, "169.6")
    assert "$7 \\times 6 = 42$ boxes of each shape" in PAGE
    assert "400,000" in PAGE
    assert "2,358" in PAGE
    assert "169.6" in PAGE
    back, g = scene.period(scene.moves(scene.KNIGHT), CORNER)
    assert (back[:3], g) == ([2, 4, 6], 2)
    assert "take 2, 4, 6, ... moves, whose greatest common divisor is 2" in PAGE
    assert "12 edges" in PAGE
    assert "24" in PAGE
    assert "\\frac{24}{3} = 8" in PAGE
    assert "$1 + 0.3 \\times 10 = 4 = \\frac{1}{\\pi_v}$" in PAGE
    shares = [f"{np.cumsum(scene.volatile_days(s))[-1] / scene.DAYS:.3f}" for s in (0, 1)]
    assert shares == ["0.230", "0.240"]
    assert "0.230 and 0.240 with seed 2026" in PAGE


def test_king_counts_and_window() -> None:
    assert scene.KING_EDGES == (8 * 7, 8 * 7, 2 * 7 * 7)
    assert "(8 rows of 7, and 8 columns of 7)" in PAGE
    assert "(2 in each of the 49 two-by-two blocks)" in PAGE
    days = scene.volatile_days(0)[scene.WINDOW : scene.WINDOW + 36]
    assert 7 <= days.sum() <= 11
    assert (np.diff(days) == 1).sum() >= 4
    path = scene.PATH
    graph = scene.moves(scene.KNIGHT)
    assert all(b in graph[a] for a, b in itertools.pairwise(path))
    assert path[0] == path[-1] == CORNER


def test_lines_are_short_and_on_palette() -> None:
    lines = script_lines(HERE)
    assert lines[0].startswith("A knight starts in a corner of a chessboard")
    assert max(len(line.split()) for line in lines) <= 40
    assert not off_palette((HERE / "scene.py").read_text())


def test_scene_file_is_small_and_uses_manim_alias() -> None:
    source = (HERE / "scene.py").read_text()
    assert len([ln for ln in source.splitlines() if ln.strip()]) <= 300
    assert "import manim as mn" in source
    assert "import *" not in source
    assert "fmt: off" not in source
