"""Check the repo layout rules of the `repo-layout` spec on every file git tracks.

    uv run python tools/check_layout.py

Exit code 0 when the layout is clean, 1 with one line per problem otherwise.
"""

import subprocess
import sys
from pathlib import PurePosixPath

ALLOWED_TOP_LEVEL = {
    "courses",
    "writing",
    "site",
    "voice",
    "tools",
    "openspec",
    ".claude",
    ".github",
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    "DESIGN.md",
    "LICENSE",
    "pyproject.toml",
    "uv.lock",
    ".python-version",
    ".pre-commit-config.yaml",
    ".gitignore",
    ".mcp.json",
}
MEDIA = {".mp4", ".mov", ".webm", ".mkv", ".wav", ".mp3", ".m4a", ".flac"}
GENERATED = {"dist", "node_modules", ".astro", "__pycache__", "media", ".ipynb_checkpoints", ".venv"}


def problems(files: list[str]) -> list[str]:
    found: list[str] = []
    unknown_reported: set[str] = set()
    for file in files:
        path = PurePosixPath(file)
        top = path.parts[0]
        if top not in ALLOWED_TOP_LEVEL:
            if top not in unknown_reported:
                unknown_reported.add(top)
                found.append(f"{top}: not an allowed top-level entry (see openspec/specs/repo-layout)")
            continue
        if GENERATED.intersection(path.parts[:-1]):
            found.append(f"{file}: generated output must not be committed")
        elif path.suffix.lower() in MEDIA and top != "voice":
            found.append(f"{file}: rendered media must not be committed")
    return found


def tracked_files() -> list[str]:
    # git from PATH is intended: this runs in a checkout, locally and in CI.
    command = ["git", "ls-files", "--cached"]
    result = subprocess.run(command, capture_output=True, text=True, check=True)  # noqa: S603
    return result.stdout.splitlines()


def main() -> int:
    found = problems(tracked_files())
    for line in found:
        print(line)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
