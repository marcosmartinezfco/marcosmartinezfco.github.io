## MODIFIED Requirements

### Requirement: Lesson folder
Each lesson SHALL be a folder `courses/<course-id>/<lesson-id>/` containing:

| File | Holds | Read by |
|---|---|---|
| `lesson.yaml` | `title`, `summary`, `kind` (`lesson` or `project`), `status`, `requires` (lesson ids it builds on, `<course-id>/<lesson-id>` for another course), optional `youtube` (video id) and optional `duration`, both written by the upload | site, pipeline |
| `page.mdx` | The written lesson: why it works, worked examples, maths, demos | site |
| `*.ipynb` (optional, any number) | Hands-on notebooks: exercises, experiments; a project's main work | site, CI |
| `script.md` | The video's narration, one subtitle per line (see `lesson-video`) | pipeline |
| `scene.py` | The Manim scene that reads `script.md` and computes every number it shows | pipeline |
| `test_scene.py` | Checks of every number the video states against the page, and of line timing | CI |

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
