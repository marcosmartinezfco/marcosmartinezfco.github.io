# marcosmartinezfco.github.io

My personal site and learning space: courses I make for myself, each lesson a short animated video
with a written explanation, interactive demos and Jupyter notebooks to try things; plus writing (a blog) and my
CV. The first course prepares for quantitative finance interviews.

Live at **https://marcosmartinezfco.xyz**.

## How the repo is laid out

```
courses/     the content: one folder per course, one folder per lesson inside it
writing/     blog posts (Markdown)
site/        the Astro website; it reads courses/ and writing/ and builds static pages
voice/       the locked narration voice clip and its settings
tools/       Python helpers: layout check, notebook runner, and later voice and upload
openspec/    specs (what the site must do) and changes in progress
.claude/     skills and settings for the AI agents that help build this
.github/     CI checks and the deploy to GitHub Pages
```

A lesson lives in `courses/<course>/<lesson>/`: `lesson.yaml` (title, prerequisites, video id),
`page.mdx` (the written lesson) and any notebooks (`*.ipynb`). `courses/<course>/course.yaml` lists
the course's parts, each with its lessons in study order. The full format is in
`openspec/specs/lesson-format/`.

## Run it locally

You need [uv](https://docs.astral.sh/uv/) (Python), Node 24 and [pnpm](https://pnpm.io).

```bash
uv sync                         # Python environment for tools and notebooks
uv run pre-commit install       # checks on every commit and push
pnpm -C site install            # website dependencies
pnpm -C site dev                # site at http://localhost:4321 (drafts included)
```

Checks, the same ones CI runs:

```bash
uv run pre-commit run --all-files   # ruff, ty, prettier, layout, secrets, notebook outputs
uv run pytest                       # Python tests
pnpm -C site test                   # site unit tests
pnpm -C site check                  # types and content schemas
pnpm -C site lint                   # ESLint: strict types, size limits, house rules, Tailwind
pnpm -C site knip                   # unused files, exports and dependencies
pnpm -C site dupes                  # copy-paste detection (jscpd)
pnpm -C site build                  # production build into site/dist/
uv run python tools/run_notebooks.py   # run every notebook end to end
```

## Notebooks

Every notebook opens in Google Colab from its lesson page. To run one locally:

```bash
uv run jupyter lab courses/<course>/<lesson>/<notebook>.ipynb
```

## How it is built

Changes start as OpenSpec proposals in `openspec/changes/` and land through pull requests that must
pass CI. AI agents do much of the work, following `AGENTS.md`.
