import nbformat
from run_notebooks import is_solution, solution_code, unfolded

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
