## ADDED Requirements

### Requirement: Lesson page structure
A lesson's `page.mdx` SHALL use these sections, in order, as `##` headings: the idea in plain words
with its maths ("Why it works" or a title naming the idea), a worked example with the numbers worked
in LaTeX, at least one demo or plot from `site/src/demos/` that the reader can explore, the
interview angle (a typical question and how the idea answers it), and a "Summary" of three to five
bullets. A project page SHALL instead state the goal, the lessons it uses, its steps and its result.
Every number on a page SHALL be checked by a test or by the lesson's notebook.

#### Scenario: Lesson page
- **WHEN** a lesson is published
- **THEN** its page has the idea, a worked example, a demo or plot, the interview angle and a summary

#### Scenario: Number on a page
- **WHEN** a page states a computed number
- **THEN** a test in `site/src/demos/` or a cell of the lesson's notebook computes the same number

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

#### Scenario: Learner opens a notebook
- **WHEN** a learner opens a notebook in VS Code, JupyterLab, Colab or on GitHub
- **THEN** every solution shows as a closed "Show the solution" box right after its exercise

#### Scenario: Wrong solution
- **WHEN** a folded solution's code raises an error
- **THEN** `tools/run_notebooks.py` fails and names the notebook and the cell

### Requirement: Data in notebooks
Notebooks that use real data SHALL download it when they run, from a public source, with a fixed
window that ends no later than 2025-12-31, and SHALL say where the data come from, the sample and
the units. No data file SHALL be committed. Simulated data SHALL use a fixed seed.

#### Scenario: Real data
- **WHEN** a notebook uses crypto or prediction-market data
- **THEN** it downloads a fixed window at run time and states the source, sample and units

#### Scenario: Same numbers every run
- **WHEN** a notebook is run twice
- **THEN** it prints the same numbers both times
