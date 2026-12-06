# course-pages Specification

## Purpose
How a course and its lessons are listed, navigated and marked as done.
## Requirements
### Requirement: Course list
`/courses/` SHALL list every published course with its title, summary and number of lessons.

#### Scenario: Visitor browses courses
- **WHEN** a visitor opens `/courses/`
- **THEN** they see each published course and can open it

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

### Requirement: Lesson page
`/courses/<course-id>/<lesson-id>/` SHALL show, in this order: the title and summary, the video
(or the placeholder), then the content of `page.mdx`.

#### Scenario: Read a lesson
- **WHEN** a visitor opens a lesson
- **THEN** the video comes first and the written explanation, examples and demos follow

### Requirement: Light video embed
The YouTube player SHALL load only when the visitor presses play: until then the page shows the
video's thumbnail and a play button. Embeds SHALL use `youtube-nocookie.com` and keep a 16:9 ratio
at every width.

#### Scenario: Page load
- **WHEN** a lesson page loads
- **THEN** no YouTube script or cookie is loaded until the visitor presses play

### Requirement: Maths
Lesson and note content SHALL support LaTeX maths, inline and display, rendered to HTML at build
time so no maths library runs in the browser.

#### Scenario: Display equation
- **WHEN** `page.mdx` contains a display equation
- **THEN** the built page shows it typeset, with no client-side rendering

### Requirement: Interactive demonstrations
Lessons SHALL be able to embed interactive demos (for example a slider that changes a probability
and redraws a chart) from a shared library in `site/src/demos/`. A page SHALL load JavaScript only
for the demos it contains. Every demo SHALL work with the keyboard, have a text description, and
show a sensible static state before its script loads.

#### Scenario: Page without demos
- **WHEN** a lesson has no demos
- **THEN** its page loads no JavaScript besides the progress button

#### Scenario: Keyboard use
- **WHEN** a visitor uses only the keyboard
- **THEN** every control of a demo can be reached and changed

### Requirement: Hands-on notebooks on every page that has them
A lesson or project page SHALL list its notebooks under a "Try it" heading, each with its title, a
one-line description, and three actions: open in Google Colab (from the file on GitHub, no setup),
download the `.ipynb`, and view it on GitHub. The README SHALL explain how to run every notebook
locally with uv.

#### Scenario: Open in Colab
- **WHEN** a visitor presses "Open in Colab" on a notebook
- **THEN** Colab opens that notebook from the repository's `main` branch, and its first cell installs
  what it needs

#### Scenario: Lesson without notebooks
- **WHEN** a lesson has no notebook
- **THEN** no "Try it" section is shown

### Requirement: Projects stand out in a course
The course page SHALL mark projects differently from lessons, and a project page SHALL show its goal,
the lessons it builds on as links, its steps, and its notebooks.

#### Scenario: Course with a project
- **WHEN** a course lists a project among its lessons
- **THEN** the table of contents shows it as a project and its page links back to the lessons it uses

### Requirement: Navigation between lessons
Each lesson page SHALL link to the previous and next lessons in study order and list its
prerequisites from `requires` as links.

#### Scenario: Prerequisites
- **WHEN** a lesson lists two lessons in `requires`
- **THEN** its page links to both under a "Before this" heading

### Requirement: Progress in the browser
A visitor SHALL be able to mark a lesson done. Progress SHALL be stored only in the visitor's
browser (no account, no server) and shown on the course page.

#### Scenario: Mark done
- **WHEN** a visitor marks a lesson done and returns to the course page
- **THEN** that lesson shows as done

#### Scenario: Other device
- **WHEN** the same visitor opens the site on another device
- **THEN** no progress is shown there
