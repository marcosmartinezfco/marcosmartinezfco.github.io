## Context

The foundation (`personal-site` group 1) already runs ruff, ty, prettier, knip, gitleaks and the
layout check in pre-commit and CI. The site code is small, so tightening now costs little; tightening
after many agents have written pages would mean a large clean-up.

## Goals / Non-Goals

**Goals:** consistent, minimal code from many agents without line-by-line review; fast feedback (most
fixes automatic on commit); one place listing every rule.

**Non-Goals:** test coverage targets; performance budgets; rules on content (lessons and notes are
governed by `lesson-format` and later the `lesson-pipeline` change).

## Decisions

### ESLint flat config with typescript-eslint strict presets
`strictTypeChecked` + `stylisticTypeChecked` are the strictest official presets and use type
information, catching bugs a syntax-only linter misses (floating promises, unnecessary conditions).
`parserOptions.projectService: true` turns type information on. *Alternative:* Biome (one fast tool
for lint and format); its type-aware rules and Astro support are thinner, and the Tailwind class lint
needs ESLint.

### Where each check runs
| Stage | Checks |
|---|---|
| pre-commit (seconds) | ruff (fix), ruff format, ty, prettier, ESLint with type rules (fix) on changed files, layout, gitleaks, nbstripout |
| pre-push | `astro check`, knip, jscpd, unit tests, build |
| CI | the same, split by concern: **Pre-commit hooks** (all commit-stage hooks over every file), **Website** (types, knip, jscpd, tests, build, links), **Python tools** (tests), **Notebooks** (run end to end) |

ESLint with type information runs on commit because the site is small and only changed files are
linted; if commits get slow, the type-aware part moves to pre-push.

### Size limits
Complexity 10 matches Derivada's code-quality spec. 60 lines per function and 300 per file are common
defaults (ESLint's `max-lines-per-function` and `max-lines`) that leave room for Astro components
while stopping "god files". Three parameters pushes callers to option objects, which read better.

### Import sorting
`eslint-plugin-simple-import-sort`: one rule, auto-fixable, no configuration. *Alternative:*
`eslint-plugin-import-x`; much larger, and its resolver duplicates TypeScript's checks.

### Copy-paste detection with jscpd
Language-agnostic, so one tool covers TypeScript, Astro and Python. Thresholds (10 lines / 70 tokens)
ignore small repeated patterns such as imports and short Tailwind class lists.

### Tailwind lint
All four rules are on from the start: unknown classes, arbitrary values (`no-restricted-classes`
with a `[…]` pattern), duplicates and conflicts. The plugin reads the theme from `global.css`, so
when `personal-site` task 2.5 switches off Tailwind's default palette, default colour classes
become unknown with no lint change.

## Risks / Trade-offs

- [Strict rules slow agents down at first] → most rules auto-fix on commit; limits are common values.
- [Type-aware ESLint is slow on large projects] → it runs on push, not on every commit; the site is
  small.
- [A rule proves wrong for this repo] → change it in this spec by pull request with the reason;
  inline disables need a reason too.

## Migration Plan

Lands after the foundation PR; existing code is fixed in the same pull request that turns the rules
on, so `main` is never red.

## Open Questions

None.
