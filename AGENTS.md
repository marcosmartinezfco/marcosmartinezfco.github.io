# Agent rules

Every agent working in this repo (Claude Code or any other) follows this file. `CLAUDE.md` only
imports it.

## What this is

A public personal site and learning platform: courses with short voiced Manim videos, written
lessons with demos and notebooks, writing (the blog) and a home page with an index of everything. Static Astro site on
GitHub Pages. Everything is in English.

## Where things live

| What | Where |
|---|---|
| What the system must do | `openspec/specs/` — read the relevant spec before changing behaviour |
| Work in progress, and its tasks | `openspec/changes/<change>/` (`tasks.md` is the only plan) |
| Why something was decided | the `design.md` of the change that decided it |
| Content | `courses/<course>/<lesson>/` and `writing/` |
| Website code | `site/` (Astro, Tailwind CSS v4, MDX) |
| Python helpers | `tools/` |

Only the top-level entries listed in `openspec/specs/repo-layout/spec.md` may exist; the layout
check fails on anything else. Never commit generated output (builds, rendered media, caches).

## Code quality

Follow `openspec/specs/code-quality/spec.md`. Its limits (complexity 10, 60 lines per function, 300
per file, nesting 3, 3 parameters), house rules (named exports, no barrel files, no `console`) and
token-only Tailwind classes are enforced by ruff, ty, ESLint, knip and jscpd. Fix the code, not the
rule; a disable comment needs a reason.

## Workflow

1. Start with `openspec list` and read the active change.
2. Changes to how the site works go through OpenSpec: `openspec new change <name>` (never `mkdir`),
   `openspec validate <name> --strict` before each commit. Never archive with `--yes` or
   `--skip-specs`.
3. One branch and one pull request per task group, except where a task says otherwise (lesson videos:
   one pull request per video, stacked with `gh stack`); never push to `main`. Conventional commits.
4. Tests first: each WHEN/THEN scenario you implement gets a test that fails before the code exists.
5. Keep changes minimal. Explicit imports, no dead or commented-out code, nothing for needs that do
   not exist yet.
6. Worktrees go only in `.claude/worktrees/<name>` inside this repo (gitignored), never next to it
   (`git worktree add ../x` is not allowed). Remove each one as soon as its pull request merges.
7. Clean up when you are done: remove worktrees (`git worktree remove`), delete merged local
   branches, temporary files and rendered or temporary videos. Leave nothing stale behind.
8. Keep OpenSpec true as you work. The pull request that finishes a task ticks it in `tasks.md`.
   When the work changes the plan, or the result differs from what a spec or design says, the same
   pull request updates that change's tasks, spec delta or design. A reviewer counts a stale
   `tasks.md` or a spec that no longer matches the code as a finding.

## Design work (anything visible)

- Follow `DESIGN.md` (colour roles, type, layout, figures, motion); use the `frontend-design`
  skill for new design decisions and record them there.
- Use only the design tokens: no Tailwind default colours, no arbitrary values like `text-[#abc]`.
- Screenshot the pages you changed at 375, 768 and 1440 px (Playwright), check them against
  `DESIGN.md` and the quality floor in `openspec/specs/visual-identity/spec.md`, and attach the
  screenshots to the pull request.

## Before opening a pull request

Tick the tasks this pull request finishes and update any spec it changes (rule 8). Then run and
show the output of:

```bash
uv run pre-commit run --all-files
uv run pytest
pnpm -C site test && pnpm -C site check && pnpm -C site lint && pnpm -C site knip && pnpm -C site dupes && pnpm -C site build
pnpm -C site a11y   # axe checks on a sample of built pages; needs the build above
```

Plus `uv run python tools/run_notebooks.py <changed notebooks>` when notebooks changed, and
`.claude/skills/impeccable/scripts/impeccable detect site/dist` when anything visible changed: fix
what it finds, or record a deliberate exception and its reason under "Audit" in `DESIGN.md`. Name every
failure you see, even one you did not cause.

## Astro notes

- Start the dev server in the background: `pnpm -C site astro dev --background`; manage it with
  `astro dev stop|status|logs`.
- Content is loaded from `../courses` and `../writing` by `site/src/content.config.ts`; pages get it
  only through `site/src/lib/catalog.ts`, which checks the cross-file rules and hides drafts in
  production.
- Docs: https://docs.astro.build (routing, components, content collections, styling).

## CI

Pin every action by full commit SHA with the version as a comment
(`uses: actions/checkout@<sha> # v7.0.1`); never a tag alone. Dependabot (`.github/dependabot.yml`)
opens weekly grouped PRs for actions, site packages, Python packages and pre-commit hooks.

## Secrets

Never commit keys or tokens. Secrets for CI live in GitHub environment secrets, used only by
workflows that run on `main` or by hand, never on pull requests.
