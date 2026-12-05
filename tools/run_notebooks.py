"""Run notebooks end to end, as the `lesson-format` spec requires.

    uv run python tools/run_notebooks.py                 # every notebook under courses/
    uv run python tools/run_notebooks.py path/a.ipynb …  # only these

Each notebook runs from its own folder, so relative paths behave as they do for a learner.
Exit code 0 when all pass, 1 when any cell fails (the notebook and cell are named).
"""

import sys
from pathlib import Path
from typing import Any

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

TIMEOUT_SECONDS = 600


def run(path: Path) -> str | None:
    notebook = nbformat.read(path, as_version=4)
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
