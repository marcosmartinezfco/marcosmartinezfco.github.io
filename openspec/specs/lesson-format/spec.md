# lesson-format Specification

## Purpose
How a lesson is written: its page, demo and notebook, the sections they share and how solutions are shown.
## Requirements
### Requirement: Course folder
Each course SHALL be a folder `courses/<course-id>/` with a `course.yaml` holding `title`, `summary`,
`status` (`draft` or `published`) and `parts`: an ordered list of parts, each with a `title` and
`lessons`, the ordered list of its lesson ids. The study order is the parts in order, then the
lessons in order within each part. Ids are lowercase kebab-case.

#### Scenario: Study order
- **WHEN** the site builds a course
- **THEN** its lessons appear part by part, in the order of `parts` and of each part's `lessons`

#### Scenario: Lesson folder not listed
- **WHEN** a lesson folder exists but its id is missing from every part, or a part names a folder
  that does not exist
- **THEN** the build fails and names the course and the id

#### Scenario: Lesson in two parts
- **WHEN** the same lesson id appears in two parts, or twice in one part
- **THEN** the build fails and names the course and the id

### Requirement: Lesson folder
Each lesson SHALL be a folder `courses/<course-id>/<lesson-id>/` containing:

| File | Holds | Read by |
|---|---|---|
| `lesson.yaml` | `title`, `summary`, `kind` (`lesson` or `project`), `status`, `requires` (lesson ids it builds on, `<course-id>/<lesson-id>` for another course), optional `youtube` (video id), optional `duration` | site, pipeline |
| `page.mdx` | The written lesson: why it works, worked examples, maths, demos | site |
| `*.ipynb` (optional, any number) | Hands-on notebooks: exercises, experiments; a project's main work | site, CI |
| `script.md`, `scene.py`, tests | Narration, Manim scene and checks of every stated number | pipeline (defined in the `lesson-pipeline` change) |

#### Scenario: Valid lesson
- **WHEN** a lesson has `lesson.yaml` with every required field and a `page.mdx`
- **THEN** the build makes its page

#### Scenario: Missing or wrong field
- **WHEN** `lesson.yaml` lacks a required field or a field has the wrong type
- **THEN** the build fails and names the file and the field

#### Scenario: Unknown prerequisite
- **WHEN** `requires` names a lesson that does not exist
- **THEN** the build fails and names both lessons

### Requirement: Projects
A project SHALL be a folder in the course like a lesson, with `kind: project`, a `page.mdx` that states
the goal, the lessons it builds on and the steps, and at least one notebook holding the work. Projects
take their place in the course's study order like lessons.

#### Scenario: Project without a notebook
- **WHEN** a folder has `kind: project` and no `.ipynb`
- **THEN** the build fails and names the project

### Requirement: Notebooks always run
Every notebook in `courses/` SHALL be stored without outputs and SHALL run end to end without error
in CI, on a pull request that touches it and on a weekly schedule. Notebooks SHALL use only
packages declared in `pyproject.toml`, and SHALL start with a cell that installs those packages
when the notebook runs in Colab.

#### Scenario: Broken notebook
- **WHEN** a cell of a notebook raises an error in CI
- **THEN** the check fails and names the notebook and the cell

#### Scenario: Outputs committed
- **WHEN** a commit adds a notebook with stored outputs
- **THEN** pre-commit strips them

### Requirement: Draft and published content
Courses and lessons with `status: draft` SHALL appear in local development and SHALL NOT appear in
the deployed site, or its lists.

#### Scenario: Draft lesson in production
- **WHEN** the production site is built and a lesson is a draft
- **THEN** no page, link or list entry for it is produced

### Requirement: Lesson before its video
A published lesson MAY have no `youtube` id yet; its page SHALL then show the written lesson with a
clear "video coming soon" placeholder in place of the player.

#### Scenario: Video not uploaded
- **WHEN** a published lesson has no `youtube` id
- **THEN** its page builds, shows the placeholder, and the rest of the lesson is readable

### Requirement: Drafts may be unfinished
A lesson with `status: draft` SHALL be allowed to miss what only a finished lesson needs: a draft
project may have no notebook yet. Every other rule still applies to drafts.

#### Scenario: Draft project without a notebook
- **WHEN** a project is a draft and its folder has no `.ipynb`
- **THEN** the build passes, and it fails as soon as the project is published without one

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
