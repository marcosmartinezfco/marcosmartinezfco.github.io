## Why

Most of this repo will be written by AI agents working in parallel. Without hard limits they drift:
long functions, copy-pasted helpers, leftover exports, one-off styles, "just in case" abstractions.
Prose guidelines get skimmed; failing checks do not. The code base must stay minimal, elegant and
maintainable without the owner reviewing every line, so every rule a tool can check is checked by a
tool, before push and in CI, from the first page onwards.

## What Changes

- Strictest TypeScript compiler settings for `site/`.
- ESLint with typescript-eslint's `strictTypeChecked` and `stylisticTypeChecked` presets, Astro's
  plugin, size and complexity limits, and house rules (named exports, no barrel files, no `console`,
  sorted imports).
- Tailwind class lint (token-only, no arbitrary values, no duplicate or conflicting classes), switched
  on together with the design tokens of `personal-site`.
- knip in strict mode and a copy-paste detector (jscpd) across `site/` and `tools/`.
- A wider ruff rule set for Python (no commented-out code, unused arguments, pathlib, return style,
  ruff's own rules) with complexity 10; ty stays the type checker.
- Written rules for what tools cannot judge: one job per module, no speculative abstractions,
  comments explain why, tests first, show check output before claiming done.
- Pre-commit and the `build-and-check` CI job run all of it; `AGENTS.md` points to the spec.

## Capabilities

### New Capabilities

- `code-quality`: the enforced rules for TypeScript, Astro, styles and Python, the limits on size,
  complexity and duplication, the written principles, and where each check runs.

### Modified Capabilities

None. (`visual-identity` already requires token-only styling; this change names the tool that
enforces it.)

## Impact

- New dev dependencies in `site/`: ESLint, typescript-eslint, eslint-plugin-astro,
  eslint-plugin-better-tailwindcss, an import-sorting plugin, jscpd.
- `site/tsconfig.json`, `pyproject.toml`, `.pre-commit-config.yaml`, `.github/workflows/ci.yml`,
  `AGENTS.md` change.
- Builds on the foundation of `personal-site` (PR #2); existing code is brought within the limits.
