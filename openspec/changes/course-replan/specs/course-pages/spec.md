## ADDED Requirements

### Requirement: Study plan on the course page
A course MAY define a study plan in `course.yaml`: per part, the weeks it spans and the outside resources to use with it (title, chapters, what for); and a daily drill (what to do, minutes). When it does, the course page SHALL show the plan above the steps: the daily drill, then each part's weeks and resources, so the learner knows what to read, what to drill and when.

#### Scenario: Course with a plan
- **WHEN** a visitor opens a course whose `course.yaml` has a study plan
- **THEN** they see the daily drill and, for each part, its weeks and resources with chapters, before the list of steps

#### Scenario: Course without a plan
- **WHEN** a course has no study plan
- **THEN** the course page shows the steps as before
