## 1. TypeScript and Astro

- [x] 1.1 Extend Astro's `strictest` tsconfig with the extra flags; fix existing code until `astro check` reports zero errors and warnings
- [x] 1.2 ESLint flat config in `site/`: typescript-eslint `strictTypeChecked` + `stylisticTypeChecked` with `projectService`, `eslint-plugin-astro`, `eslint-comments/require-description`, `simple-import-sort`
- [x] 1.3 House rules: size and complexity limits, named exports outside pages and configs, no barrel files, no `console`; tests exempt from length limits only
- [x] 1.4 `eslint-plugin-better-tailwindcss` with arbitrary-value, duplicate and conflict rules on; unknown-class rule on; default palette removed in `personal-site` task 2.5
- [x] 1.5 Prove each scenario: a deliberate violation per rule fails, then remove it

## 2. Dead code and duplication

- [x] 2.1 knip in strict mode (files, exports, types, dependencies, unlisted)
- [x] 2.2 jscpd over `site/src/` and `tools/` with the agreed thresholds, fixtures excluded

## 3. Python

- [x] 3.1 Widen ruff's rule set to the spec's list with the allowed per-file exceptions; fix existing code

## 4. Wiring

- [x] 4.1 Pre-commit stages as in `design.md` (fast on commit, type-aware on push)
- [x] 4.2 Add the new checks to CI (jobs: pre-commit hooks, website, Python tools, notebooks)
- [x] 4.3 `AGENTS.md` links to the spec and lists the commands; README lists the checks
- [ ] 4.4 Archive this change with its spec merged into `openspec/specs/`
