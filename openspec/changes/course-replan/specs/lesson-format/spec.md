## MODIFIED Requirements

### Requirement: Course folder
Each course SHALL be a folder `courses/<course-id>/` with a `course.yaml` holding `title`, `summary`,
`status` (`draft` or `published`) and `parts`: an ordered list of parts, each with a `title` and
`lessons`, the ordered list of its lesson ids. The study order is the parts in order, then the
lessons in order within each part. Ids are lowercase kebab-case.

`course.yaml` MAY also hold:
- per part, `weeks` (first and last week, as two integers), `resources` (each with `title`, `chapters` and `use`, a short line on what it is for) and `interview: true`, which makes it an interview part, bound by the Interview level, Timed problem set and Parts close on a drill requirements. A part is marked once its steps meet them;
- `routine`: recurring practice, each item with `task`, `minutes`, `every` (`day` or `week`) and an optional `from_week`;
- `moved`: a map from a lesson id that no longer exists to the lesson of the same course that replaced it.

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

#### Scenario: Wrong study-plan field
- **WHEN** a part's `weeks` is not two integers with the first no larger than the second, or a `routine` item lacks `task`, `minutes` or `every`
- **THEN** the build fails and names the course and the field

### Requirement: Lesson folder
Each lesson SHALL be a folder `courses/<course-id>/<lesson-id>/` containing:

| File | Holds | Read by |
|---|---|---|
| `lesson.yaml` | `title`, `summary`, `kind` (`lesson`, `project`, `drill` or `guide`), `status`, `requires` (lesson ids it builds on, `<course-id>/<lesson-id>` for another course), optional `youtube` (video id) and optional `duration`, both written by the upload | site, pipeline |
| `page.mdx` | The written lesson, following the Lesson page structure | site |
| `*.ipynb` (optional, any number) | Hands-on notebooks: exercises, experiments; a project's main work; a drill's problems | site, CI |
| `script.md` | The video's narration, one subtitle per line (see `lesson-video`) | pipeline |
| `scene.py` | The Manim scene that reads `script.md` and computes every number it shows | pipeline |
| `test_scene.py` | Checks of every number the video states against the page, and of line timing | CI |

A `drill` is the problem-set step that closes a part. A `guide` is a step that teaches a practice rather than an idea, such as how to run a mock interview.

#### Scenario: Valid lesson
- **WHEN** a lesson has `lesson.yaml` with every required field and a `page.mdx`
- **THEN** the build makes its page

#### Scenario: Missing or wrong field
- **WHEN** `lesson.yaml` lacks a required field or a field has the wrong type
- **THEN** the build fails and names the file and the field

#### Scenario: Unknown prerequisite
- **WHEN** `requires` names a lesson that does not exist
- **THEN** the build fails and names both lessons

#### Scenario: Lesson with its video files
- **WHEN** a lesson folder has `script.md`, `scene.py` and `test_scene.py`
- **THEN** the site build ignores them and CI runs `test_scene.py`

### Requirement: Lesson page structure
A lesson's `page.mdx` SHALL use these sections, in order, as `##` headings: the idea in plain words
with its maths ("Why it works" or a title naming the idea), a worked example with the numbers worked
in LaTeX, at least one demo or plot from `site/src/demos/` that the reader can explore, the
interview angle (a typical question and how the idea answers it), and a "Summary" of three to five
bullets.

In an interview part a lesson page SHALL instead use, in order:
1. the interview question, with its source;
2. the result and why it holds, derived or proved by a story as the course's book does;
3. two or three worked variants;
4. the interview problems, each with the answer as it would be said aloud;
5. a "Summary" of three to five bullets.

It MAY embed demos from `site/src/demos/`.

The other kinds use these structures:
- A project page SHALL state the goal, the lessons it uses, its steps and its result.
- A drill page SHALL name the chapters to read, the sources of its problems and the target times. It has no video, so its page SHALL NOT show the player or the "video coming soon" placeholder.
- A guide page has no fixed sections.

Every number on a page SHALL be checked by a test, by the lesson's notebook or by its part's drill notebook.

#### Scenario: Lesson page
- **WHEN** a lesson outside an interview part is published
- **THEN** its page has the idea, a worked example, a demo or plot, the interview angle and a summary

#### Scenario: Interview lesson page
- **WHEN** a lesson of an interview part is published
- **THEN** its `##` sections are, in order, the question with its source, the result and why it holds, worked variants, interview problems with spoken answers, and the summary

#### Scenario: Number on a page
- **WHEN** a page states a computed number
- **THEN** a test in `site/src/demos/`, a cell of the lesson's notebook or a cell of its part's drill notebook computes the same number

### Requirement: Notebook standard
Every published project and drill SHALL have a notebook that a learner can follow alone. So SHALL every published lesson outside an interview part; in an interview part the closing drill holds the notebook for its lessons.

A notebook SHALL open with:
- a title;
- two or three lines on what it covers (in a drill: the chapters to read, then the interview question each section answers);
- a "You will learn to" list;
- a time estimate.

Then it SHALL have one numbered section per idea of the page (in a drill, per lesson of its part). Each section has:
- a short explanation and its formula in LaTeX, every symbol defined;
- a worked example in LaTeX and then in code;
- a "What to notice" line;
- a "Why this way?" note wherever a choice is made;
- an exercise with a hint and an empty code cell.

It SHALL end with a summary of the key formulas. In a drill or project of an interview part, a timed problem set follows the summary.

There SHALL be three to five exercises per notebook, increasing in difficulty. Each solution SHALL sit under a visible "### Solution"
heading cell, in the next markdown cell, which opens with `<details>` and
`<summary><b>Show the solution</b></summary>`, explains why the answer comes out that way, and holds the code in a fenced Python block. Exercises
SHALL suggest new variable names so a learner never overwrites a name a later cell needs.

#### Scenario: Learner opens a notebook
- **WHEN** a learner opens a notebook in VS Code, JupyterLab, Colab or on GitHub
- **THEN** every solution shows as a closed "Show the solution" box right after its exercise

#### Scenario: Wrong solution
- **WHEN** a folded solution's code raises an error
- **THEN** `tools/run_notebooks.py` fails and names the notebook and the cell

#### Scenario: Interview lesson without a notebook
- **WHEN** a published lesson of an interview part has no notebook and the part ends with a published drill
- **THEN** the build passes

## ADDED Requirements

### Requirement: Interview level
Every lesson of an interview part SHALL meet these rules. Projects, drills and guides are exempt.
- Its first `##` section SHALL pose an interview question and name its source: a firm, a book with its chapter or section, or a prep site.
- No `##` section SHALL be given to a definition or a rule taught in a first university course. Such ideas take a sentence.
- The first narrated line of its `script.md` SHALL pose the same question.
- Its interview problems SHALL each name their source.

#### Scenario: Lesson opens
- **WHEN** a learner starts a lesson of an interview part
- **THEN** the first thing they meet is an interview question with its source, not a definition

#### Scenario: Basics
- **WHEN** a lesson needs a basic rule, such as adding the chances of outcomes that cannot happen together
- **THEN** it states the rule in a sentence inside another section and moves on

#### Scenario: Video opens on the same question
- **WHEN** a lesson of an interview part has a video
- **THEN** the first narrated line of its `script.md` poses the question its page opens on

### Requirement: Timed problem set
Every published drill and project of an interview part SHALL have a timed problem set after the closing summary of its notebook:
- five to ten interview-style problems, each with a target time;
- at least one follow-up that changes a rule of an earlier problem;
- each answer folded in the next markdown cell, which opens with `<details>` and `<summary><b>Show the answer</b></summary>` and holds the answer, the one-line way to say it aloud and a fenced Python block that ends with an `assert` on the stated value (with a tolerance for non-integer values);
- the name of an outside source with more problems of the same kind, by chapter or section.

#### Scenario: Learner drills a chapter
- **WHEN** a learner reaches the end of a drill's notebook
- **THEN** they find five to ten timed problems with target times, folded answers, a rule-change follow-up and a pointer to more problems

#### Scenario: Wrong answer in a set
- **WHEN** an answer's code raises an error or its `assert` fails
- **THEN** `tools/run_notebooks.py` fails and names the notebook and the cell

#### Scenario: Answer without a check
- **WHEN** a "Show the answer" block's last Python statement is not an `assert`
- **THEN** `tools/run_notebooks.py` fails and names the notebook and the cell

### Requirement: Parts close on a drill
Every interview part that has a published lesson SHALL end with a published drill or project.

#### Scenario: Part without its drill
- **WHEN** an interview part has a published lesson and its last step is not a published drill or project
- **THEN** the build fails and names the course and the part

#### Scenario: Drill without a notebook
- **WHEN** a drill is published and its folder has no `.ipynb`
- **THEN** the build fails and names the drill
