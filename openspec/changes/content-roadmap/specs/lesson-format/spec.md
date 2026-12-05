## MODIFIED Requirements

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

## ADDED Requirements

### Requirement: Drafts may be unfinished
A lesson with `status: draft` SHALL be allowed to miss what only a finished lesson needs: a draft
project may have no notebook yet. Every other rule still applies to drafts.

#### Scenario: Draft project without a notebook
- **WHEN** a project is a draft and its folder has no `.ipynb`
- **THEN** the build passes, and it fails as soon as the project is published without one
