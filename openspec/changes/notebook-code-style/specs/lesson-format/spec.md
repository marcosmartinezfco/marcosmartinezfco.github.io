## MODIFIED Requirements

### Requirement: Notebook standard
Every published lesson and project SHALL have a notebook that a learner can follow alone. It SHALL
open with a title, two or three lines on what it covers, a "You will learn to" list and a time
estimate; then one numbered section per idea of the page, each with a short explanation and its
formula in LaTeX (every symbol defined), a worked example in LaTeX and then in code, a "What to
notice" line, a "Why this way?" note wherever a choice is made, and an exercise with a hint and an
empty code cell; and end with a summary of the key formulas. There SHALL be three to five exercises
per notebook, increasing in difficulty. Each solution SHALL sit under a visible "### Solution"
heading cell, in the next markdown cell, which opens with `<details>` and
`<summary><b>Show the solution</b></summary>`, explains why the answer comes out that way, and holds the code in a fenced Python block. Exercises
SHALL suggest new variable names so a learner never overwrites a name a later cell needs.

The code, in code cells and in solutions, SHALL be plain, idiomatic Python a learner reads like prose:
- names say what they hold in full words (`ways_to_roll_five`, not `sum5`); single letters only for a
  symbol the markdown defines (`n`, `p`) or a loop index;
- one idea per line: no unrelated values assigned on one line, no expression that filters, tests and
  counts at once;
- counting says what it counts: a loop with a counter, or `len()` of a named list, never a sum of
  booleans; a share is a count divided by a total;
- reused steps are named functions defined before use, with type hints and a one-line docstring, and
  parameters that do not reuse the names of global variables; no lambdas. A one-line test or helper
  whose name says what it computes, such as `has_a_six`, needs no docstring;
- each print is one sentence with its number, such as `print(f"Chance of at least one six: {chance:.3f}")`:
  no alignment codes, no bare lists of values;
- the Colab install cell has a comment saying what it does and that it is skipped elsewhere;
- an exercise's code cell starts with `# Your turn:` and the task, followed by the names to fill in
  (`chance_of_one_six = ...`), so the notebook still runs end to end.

#### Scenario: Learner opens a notebook
- **WHEN** a learner opens a notebook in VS Code, JupyterLab, Colab or on GitHub
- **THEN** every solution shows as a closed "Show the solution" box right after its exercise

#### Scenario: Wrong solution
- **WHEN** a folded solution's code raises an error
- **THEN** `tools/run_notebooks.py` fails and names the notebook and the cell

#### Scenario: Reading the code
- **WHEN** a reviewer reads a notebook's code cells and solutions
- **THEN** every name says what it holds, every print reads as a sentence, and no line sums booleans or passes a lambda
