# code-quality Specification

## Purpose
The limits, house rules and tools that keep the site and Python code small and readable.
## Requirements
### Requirement: Machines enforce what they can
Every rule in this spec that a tool can check SHALL be checked by that tool in pre-commit (fast checks
on commit, type-aware checks on push) and in CI. A rule SHALL be disabled
for a line or file only with a comment that gives the reason; a blanket disable of a whole rule set is
not allowed.

#### Scenario: Rule broken
- **WHEN** a change breaks any rule below
- **THEN** pre-commit or the push hook fails locally, and CI fails on the pull request, naming the
  file, line and rule

#### Scenario: Disable without a reason
- **WHEN** a line disables a lint rule without a reason after it
- **THEN** ESLint fails (`eslint-comments/require-description`); in Python a blanket `# noqa`
  without a rule code fails ruff (`PGH004`)

### Requirement: Strictest TypeScript settings
`site/tsconfig.json` SHALL extend Astro's `strictest` preset and enable at least `strict`,
`noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`, `noImplicitOverride`,
`noImplicitReturns`, `noFallthroughCasesInSwitch`, `noUnusedLocals` and `noUnusedParameters`.
`astro check` SHALL report zero errors and zero warnings.

#### Scenario: Unchecked array access
- **WHEN** code uses `items[0].title` without handling a missing first item
- **THEN** `astro check` fails

### Requirement: Type-aware lint for TypeScript and Astro
ESLint SHALL lint every `.ts`, `.tsx` and `.astro` file in `site/` with typescript-eslint's
`strictTypeChecked` and `stylisticTypeChecked` presets (type information on) and
`eslint-plugin-astro`'s recommended rules, with zero warnings allowed.

#### Scenario: Floating promise
- **WHEN** a promise is neither awaited nor returned
- **THEN** ESLint reports `no-floating-promises`

#### Scenario: Explicit any
- **WHEN** code uses `any`
- **THEN** ESLint reports `no-explicit-any`

### Requirement: Size and complexity limits
Code SHALL stay within these limits, enforced by ESLint for TypeScript and ruff for Python:

| Limit | Value |
|---|---|
| Cyclomatic complexity per function | 10 |
| Lines per function (excluding blanks and comments) | 60 |
| Lines per file (excluding blanks and comments) | 300 |
| Nesting depth | 3 |
| Parameters per function | 3 (pass an object beyond that) |

Tests are exempt from the function and file length limits only.

#### Scenario: Long function
- **WHEN** a function grows past 60 lines
- **THEN** the lint fails and names it

#### Scenario: Too many parameters
- **WHEN** a TypeScript function takes four parameters
- **THEN** ESLint reports `max-params`

### Requirement: House rules for modules
TypeScript modules SHALL use named exports only, except where Astro or a tool requires a default
export (pages, `astro.config.mjs`, other tool configuration files). Barrel files (modules that only
re-export others) SHALL NOT exist. Imports SHALL be explicit and sorted. `console` SHALL NOT be used
in site code. Comments SHALL explain why, not restate what the code does; commented-out code SHALL
NOT be committed.

#### Scenario: Default export in a library module
- **WHEN** a module in `site/src/lib/` uses `export default`
- **THEN** ESLint fails

#### Scenario: Unsorted imports
- **WHEN** imports are out of order
- **THEN** the lint fix on commit sorts them

### Requirement: Token-only Tailwind classes
`eslint-plugin-better-tailwindcss` SHALL reject unknown classes, arbitrary values, and duplicate or
conflicting classes on one element. Once the design tokens exist (`personal-site` task 2.5) and
Tailwind's default palette is switched off, its classes become unknown too. Prettier SHALL sort
classes.

#### Scenario: Conflicting classes
- **WHEN** an element has both `p-2` and `p-4`
- **THEN** the lint fails and names both classes

### Requirement: No dead code
knip SHALL run over `site/` and fail on unused files, exports, exported types, and dependencies, and
on dependencies used but not declared. Python unused imports, variables and
arguments SHALL fail ruff (`F401`, `F841`, `ARG`).

#### Scenario: Leftover helper
- **WHEN** a refactor leaves a function exported but used nowhere
- **THEN** knip fails and names it

#### Scenario: Unused package
- **WHEN** `site/package.json` lists a package no code imports
- **THEN** knip fails and names the package

### Requirement: No copy-paste
jscpd SHALL scan `site/src/` and `tools/` and fail on any duplicated block of 10 or more lines or
70 or more tokens. Test fixtures are excluded.

#### Scenario: Duplicated helper
- **WHEN** the same 15-line function appears in two files
- **THEN** jscpd fails and names both locations

### Requirement: Python rule set
ruff SHALL select E, W, F, I, B, C4, UP, ARG, SIM, PTH, N, S, T20, PT, RUF, PERF, RET, A, ERA, PL,
PGH and C90 (max complexity 10). `S101` (assert) and magic-number rules are allowed in `test_*.py`
only; `T201` (print) is allowed in command-line tools and notebooks. ty SHALL report no errors.

#### Scenario: Commented-out code
- **WHEN** Python code is left commented out
- **THEN** ruff reports `ERA001`

### Requirement: Principles tools cannot check
Agents SHALL follow these, and the review step of every pull request checks them:
- One job per module and per function; names say what a thing is or does.
- No abstraction, option or file for a need that does not exist yet; three similar lines beat a
  premature helper, and the copy-paste check catches real duplication.
- Prefer the platform and existing dependencies over a new package; a new dependency needs a reason
  in the pull request.
- Tests first: each implemented scenario has a test that was seen failing.
- Before saying work is done, show the output of the checks; name every failure seen.

#### Scenario: New dependency without a reason
- **WHEN** a pull request adds a package and its description gives no reason
- **THEN** the reviewer sends it back

### Requirement: Sources of the rules
The spec's rules SHALL come from these references, adopted where a tool enforces them: the
typescript-eslint shared configs documentation, Google's TypeScript style guide, Astro's
documentation, and ruff's rule documentation. `AGENTS.md` SHALL link to this spec.

#### Scenario: Agent looks for the rules
- **WHEN** an agent reads `AGENTS.md`
- **THEN** it finds a link to `openspec/specs/code-quality/spec.md` and the commands that check it
