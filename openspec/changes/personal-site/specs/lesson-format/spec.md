## ADDED Requirements

### Requirement: Course folder
Each course SHALL be a folder `courses/<course-id>/` with a `course.yaml` holding `title`, `summary`,
`status` (`draft` or `published`) and `lessons`: the ordered list of lesson ids that sets the study
order. Ids are lowercase kebab-case.

#### Scenario: Study order
- **WHEN** the site builds a course
- **THEN** its lessons appear in the order of `lessons` in `course.yaml`

#### Scenario: Lesson folder not listed
- **WHEN** a lesson folder exists but its id is missing from `lessons`, or `lessons` names a folder
  that does not exist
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
the deployed site, its lists or its feeds.

#### Scenario: Draft lesson in production
- **WHEN** the production site is built and a lesson is a draft
- **THEN** no page, link or list entry for it is produced

### Requirement: Lesson before its video
A published lesson MAY have no `youtube` id yet; its page SHALL then show the written lesson with a
clear "video coming soon" placeholder in place of the player.

#### Scenario: Video not uploaded
- **WHEN** a published lesson has no `youtube` id
- **THEN** its page builds, shows the placeholder, and the rest of the lesson is readable
