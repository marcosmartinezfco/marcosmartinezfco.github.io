from pathlib import Path

import nbformat
from run_notebooks import is_solution, run, solution_code, unfolded

SOLUTION = (
    "<details>\n<summary><b>Show the solution</b></summary>\n\nWhy.\n\n```python\nx = 1\n```\n</details>"
)


def test_folded_solution_is_recognised() -> None:
    assert is_solution(nbformat.v4.new_markdown_cell(SOLUTION))
    assert not is_solution(nbformat.v4.new_markdown_cell("### Solution"))
    assert not is_solution(nbformat.v4.new_code_cell("<details>"))


def test_solution_code_is_extracted() -> None:
    assert solution_code(SOLUTION) == ["x = 1"]


def test_solution_code_runs_after_its_box() -> None:
    notebook = nbformat.v4.new_notebook()
    notebook.cells = [nbformat.v4.new_markdown_cell(SOLUTION), nbformat.v4.new_code_cell("print(x)")]
    cells = unfolded(notebook).cells
    assert [cell.cell_type for cell in cells] == ["markdown", "code", "code"]
    assert cells[1].source == "x = 1"


def answer(code: str) -> str:
    box = "<details>\n<summary><b>Show the answer</b></summary>\n\nSay it.\n\n```python\n{}\n```\n</details>"
    return box.format(code)


def write(tmp_path: Path, code: str) -> Path:
    notebook = nbformat.v4.new_notebook()
    notebook.cells = [nbformat.v4.new_markdown_cell("# Drill"), nbformat.v4.new_markdown_cell(answer(code))]
    path = tmp_path / "drill.ipynb"
    nbformat.write(notebook, path)
    return path


def test_answer_without_assert_fails_naming_notebook_and_cell(tmp_path: Path) -> None:
    failure = run(write(tmp_path, "x = 1\nprint(x)"))
    assert failure is not None
    assert "drill.ipynb" in failure
    assert "cell 2" in failure
    assert "assert" in failure


def test_answer_with_wrong_value_fails_naming_cell(tmp_path: Path) -> None:
    failure = run(write(tmp_path, "x = 1\nassert x == 2"))
    assert failure is not None
    assert "drill.ipynb" in failure
    assert "cell 3" in failure


def test_answer_ending_in_assert_passes(tmp_path: Path) -> None:
    assert run(write(tmp_path, "x = 1\nassert x == 1")) is None


def test_answer_with_a_syntax_error_fails_naming_cell(tmp_path: Path) -> None:
    failure = run(write(tmp_path, "x = ("))
    assert failure is not None
    assert "drill.ipynb" in failure
    assert "cell 3" in failure
