# repo-layout Specification

## Purpose
Which top-level entries the repo may contain, and where each kind of file lives.
## Requirements
### Requirement: One job per top-level folder
The repository SHALL contain only these top-level entries, each with one job:

| Entry | Holds |
|---|---|
| `courses/` | Course and lesson content (see `lesson-format`) |
| `writing/` | Blog posts |
| `site/` | The Astro website; it reads `courses/` and `writing/` and never stores lesson content |
| `voice/` | The locked voice clip and its settings |
| `tools/` | Python helpers for producing lessons (voice, upload, checks) |
| `openspec/` | Specs and changes |
| `.claude/` | Claude Code skills, agents and project settings |
| `.github/` | Workflows and pull request templates |
| `README.md`, `AGENTS.md`, `CLAUDE.md`, `DESIGN.md`, `LICENSE` | Project documents |
| `pyproject.toml`, `uv.lock`, `.python-version`, `.pre-commit-config.yaml`, `.gitignore`, `.mcp.json` | Tool configuration |

#### Scenario: Unknown top-level entry
- **WHEN** a pull request adds a top-level file or folder that is not in the table
- **THEN** the CI layout check fails and names the entry

#### Scenario: Allowed entry
- **WHEN** a pull request only touches entries listed in the table
- **THEN** the layout check passes

### Requirement: No generated output in git
Build output, rendered media and caches SHALL NOT be committed: `site/dist/`, `node_modules/`,
rendered videos and audio other than the files in `voice/`, Manim media folders and Python caches.

#### Scenario: Rendered video committed
- **WHEN** a commit adds an `.mp4` file anywhere in the repository
- **THEN** pre-commit and the CI layout check reject it

#### Scenario: Locked voice clip
- **WHEN** a commit changes a `.wav` file under `voice/`
- **THEN** the check allows it

### Requirement: The README explains the layout
`README.md` SHALL say in plain words what the project is, show the top-level layout with one line
per folder, and give the commands to run the site and the checks locally.

#### Scenario: New visitor
- **WHEN** someone opens the repository on GitHub
- **THEN** the README tells them what each top-level folder holds and how to run the site

### Requirement: One rule file for agents
`AGENTS.md` SHALL hold every rule agents follow in this repository (layout, design workflow, checks
before a pull request, OpenSpec workflow). `CLAUDE.md` SHALL only import `AGENTS.md` plus anything
specific to Claude Code.

#### Scenario: Agent starts work
- **WHEN** an agent starts a task in the repository
- **THEN** `AGENTS.md` tells it which skills to use, which checks to run and where files belong
