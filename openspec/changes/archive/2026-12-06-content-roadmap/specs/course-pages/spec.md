## MODIFIED Requirements

### Requirement: Course page as a table of contents
`/courses/<course-id>/` SHALL show the course summary and its lessons in study order, grouped under
their part titles (`Part 1 · Probability`), each lesson with its step number, title, summary,
duration when known, whether it has notebooks, and whether the visitor has marked it done. Step
numbers run across parts. Parts whose lessons are all drafts are hidden in production.

#### Scenario: Open a course
- **WHEN** a visitor opens a course
- **THEN** they see the lessons in order under their part titles and can start from the first or
  any lesson

#### Scenario: Numbering across parts
- **WHEN** Part 1 has nine lessons
- **THEN** the first lesson of Part 2 is step 10

#### Scenario: Part with only drafts
- **WHEN** every lesson of a part is a draft and the site is built for production
- **THEN** the part and its title are not shown
