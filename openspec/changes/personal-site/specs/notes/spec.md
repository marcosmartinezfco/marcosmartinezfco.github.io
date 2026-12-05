## ADDED Requirements

### Requirement: Notes as Markdown files
Each note SHALL be one Markdown or MDX file in `notes/` with front matter `title`, `date`, `summary`,
`tags` and `status` (`draft` or `published`). Notes support the same maths and demos as lessons.

#### Scenario: Missing date
- **WHEN** a note has no `date`
- **THEN** the build fails and names the file

### Requirement: Notes list and pages
`/notes/` SHALL list published notes newest first with title, date and summary. Each note SHALL have
its own page at `/notes/<slug>/`, where the slug is the file name.

#### Scenario: New note
- **WHEN** a published note is merged
- **THEN** it appears first on `/notes/` and has its own page

### Requirement: Tags
Each tag SHALL have a page `/notes/tags/<tag>/` listing its notes.

#### Scenario: Browse a tag
- **WHEN** a visitor clicks a tag on a note
- **THEN** they see every published note with that tag

### Requirement: Feed
The site SHALL publish an RSS feed at `/rss.xml` with published notes and published lessons.

#### Scenario: Feed reader
- **WHEN** a feed reader fetches `/rss.xml`
- **THEN** it receives valid RSS with the latest notes and lessons, and no drafts
