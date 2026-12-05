"""Run notebooks end to end, solutions included, as the `lesson-format` spec requires.

Solutions sit folded in a markdown cell that opens with `<details>`, so their code does not run in
place. Before running, each folded solution's ```python blocks are put back as code cells right after
it, so a wrong solution fails the check like any other cell.

    uv run python tools/run_notebooks.py                 # every notebook under courses/
    uv run python tools/run_notebooks.py path/a.ipynb …  # only these

Each notebook runs from its own folder, so relative paths behave as they do for a learner.
Exit code 0 when all pass, 1 when any cell fails (the notebook and cell are named).
"""

import re
import sys
from pathlib import Path
from typing import Any

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

TIMEOUT_SECONDS = 600
PYTHON_BLOCK = re.compile(r"^```python\n(.*?)^```$", re.MULTILINE | re.DOTALL)


def is_solution(cell: dict[str, Any]) -> bool:
    """A folded solution: a markdown cell that opens a <details> box."""
    text = "".join(cell["source"]) if isinstance(cell["source"], list) else cell["source"]
    return cell["cell_type"] == "markdown" and text.lstrip().startswith("<details>")


def solution_code(markdown: str) -> list[str]:
    """The Python blocks of a folded solution, in order."""
    return [block.rstrip("\n") for block in PYTHON_BLOCK.findall(markdown)]


def unfolded(notebook: Any) -> Any:
    """A copy of the notebook with each solution's code as a code cell after its box."""
    out = nbformat.v4.new_notebook(metadata=notebook.metadata)
    for cell in notebook.cells:
        out.cells.append(cell)
        if is_solution(cell):
            out.cells.extend(nbformat.v4.new_code_cell(code) for code in solution_code(cell.source))
    return out


def run(path: Path) -> str | None:
    notebook = unfolded(nbformat.read(path, as_version=4))
    resources = {"metadata": {"path": str(path.parent)}}
    try:
        NotebookClient(notebook, timeout=TIMEOUT_SECONDS, resources=resources).execute()
    except CellExecutionError as error:
        failed = [number for number, cell in enumerate(notebook.cells, 1) if has_error(cell)]
        where = f"cell {failed[0]}" if failed else "a cell"
        return f"{path}: {where} failed\n{error}"
    return None


def has_error(cell: dict[str, Any]) -> bool:
    return any(output.get("output_type") == "error" for output in cell.get("outputs", []))


def main(args: list[str]) -> int:
    if args:
        paths = [Path(arg) for arg in args if arg.endswith(".ipynb")]
    else:
        paths = sorted(Path("courses").rglob("*.ipynb"))
    failures = [failure for path in paths if (failure := run(path))]
    for failure in failures:
        print(failure)
    print(f"{len(paths) - len(failures)}/{len(paths)} notebooks ran clean")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
