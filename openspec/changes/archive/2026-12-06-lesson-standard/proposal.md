## Why

Every step of the quant interviews course is about to be written, mostly by agents, in parallel.
Without one standard for the lesson page and the notebook, steps will drift in shape and quality, and
a wrong solution hidden in a notebook would go unnoticed.

## What Changes

- A standard for lesson pages: the sections a page has, in order, and what each must contain.
- A notebook standard adapted from Derivada's: a title cell with goals, one section per idea with a
  worked example, "what to notice", "why this way?", exercises with hints, and solutions folded in a
  `<details>` box.
- `tools/run_notebooks.py` runs folded solutions too, so CI fails on a wrong solution.
- Rules for data: real data downloaded at run time from public sources with fixed windows ending no
  later than 2025-12-31; nothing committed.
- Python packages every lesson may use: numpy, pandas, matplotlib, scipy, scikit-learn.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `lesson-format`: lesson page structure, notebook standard and data rules.

## Impact

- `tools/run_notebooks.py` and its tests; `pyproject.toml` and `uv.lock`.
- Every lesson in `courses/` follows the standard; existing notebooks are brought up to it.
