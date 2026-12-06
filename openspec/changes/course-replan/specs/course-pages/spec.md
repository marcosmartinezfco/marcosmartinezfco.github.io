## ADDED Requirements

### Requirement: Study plan on the course page
When a course's `course.yaml` has a `routine`, the course page SHALL show it above the steps, each item with its task, minutes, how often and the week it starts. When a part has `weeks` or `resources`, its heading SHALL show its weeks and, for each resource, the title, chapters and what it is for, so the learner knows what to read before the part's steps.

#### Scenario: Course with a plan
- **WHEN** a visitor opens a course whose `course.yaml` has a routine and parts with weeks and resources
- **THEN** they see the routine before the list of steps, and each part heading shows its weeks and its resources with chapters

#### Scenario: Course without a plan
- **WHEN** a course has no routine and its parts have no weeks or resources
- **THEN** the course page shows the steps as before

### Requirement: Moved lessons
For each entry of `moved` in `course.yaml`, the site SHALL serve a page at `/courses/<course-id>/<old-id>/` that sends the visitor to the lesson that replaced it. The build SHALL fail when an old id is still a lesson folder, or when the target is not a lesson of the course, or is a draft in a production build.

#### Scenario: Old link
- **WHEN** a visitor opens the URL of a lesson listed in `moved`
- **THEN** they land on the page of the lesson that replaced it

#### Scenario: Bad entry
- **WHEN** a `moved` entry names an old id that is still a folder, or a target that does not exist or is a draft in production
- **THEN** the build fails and names the course and the entry
