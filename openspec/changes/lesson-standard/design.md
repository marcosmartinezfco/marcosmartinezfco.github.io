## Context

The notebook standard comes from Derivada (`derivada/openspec/specs/lesson-package` and its notebook
standard), proven over its whole course. This site's learner is the same kind of person: an engineer
alone with a notebook and no teacher.

## Decisions

- **Every lesson gets a notebook**, not only projects. Exercises are where the interview skill is
  built; a lesson without them is reading.
- **Solutions are folded, not hidden in metadata.** A `<details>` box in a markdown cell shows closed
  in VS Code, JupyterLab, Colab and GitHub. The checker puts the code back and runs it.
- **Fixed data windows ending by 2025-12-31**, so numbers quoted on a page never drift. Crypto data
  from Binance's public archive (`data.binance.vision`, monthly files); prediction-market data from
  Polymarket's public API (resolved markets only). Standard library `urllib` for downloads.
- **Pages teach, notebooks practise.** The page carries the explanation, the maths and the demo; the
  notebook repeats the idea briefly and spends its length on worked examples and exercises.
