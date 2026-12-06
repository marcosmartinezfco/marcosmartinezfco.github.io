# writing Specification

## Purpose
How posts in writing/ are written, published and listed.
## Requirements
### Requirement: Posts as Markdown files
Each post SHALL be one Markdown or MDX file in `writing/` with front matter `title`, `date`,
`summary` and `status` (`draft` or `published`). Posts support the same maths and demos as lessons.

#### Scenario: Missing date
- **WHEN** a post has no `date`
- **THEN** the build fails and names the file

### Requirement: Writing list and post pages
`/writing/` SHALL list published posts newest first with title, date and summary. Each post SHALL
have its own page at `/writing/<slug>/`, where the slug is the file name.

#### Scenario: New post
- **WHEN** a published post is merged
- **THEN** it appears first on `/writing/` and has its own page
