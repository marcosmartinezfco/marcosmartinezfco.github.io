## Why

The notebooks' code runs and gives the page's numbers, but it reads oddly: names like `sum5` and `p_none`, booleans summed to count, lambdas passed into helpers, prints packed with format codes, and exercise cells that hold only a comment. A learner should read the code as easily as the maths next to it.

## What Changes

- The notebook standard gains a code style: descriptive names, one idea per line, named functions with type hints and a docstring, counting that says what it counts, prints that read as sentences, a commented Colab cell, and exercise cells that start with `# Your turn:` and a stub.
- Every notebook in `courses/quant-interviews/` is rewritten to it, Part 1 first. Numbers, sections and exercises stay the same.

## Capabilities

### New Capabilities

### Modified Capabilities
- `lesson-format`: the "Notebook standard" requirement adds the code style.

## Impact

- `courses/quant-interviews/*/*.ipynb` (code cells and the code inside folded solutions).
- No site, tool or page changes.
