# writing-voice Specification

## Purpose
How posts and lesson text are written in Marcos's voice, without AI-writing patterns or invented facts.
## Requirements
### Requirement: Writing voice skill
The repo SHALL hold a project skill at `.claude/skills/writing-voice/SKILL.md` that agents use to
outline, draft and edit posts and lesson text. It SHALL set the voice (first person, plain words,
specific details, short paragraphs), list the AI-writing patterns to remove, and forbid inventing
experiences, numbers or quotes.

#### Scenario: Drafting a post
- **WHEN** an agent drafts a post from Marcos's notes
- **THEN** every fact in the draft comes from his notes, and anything missing is asked as a
  question instead of being made up

#### Scenario: Editing a draft
- **WHEN** an agent edits a draft with the skill
- **THEN** it removes the listed patterns and reports what it changed

### Requirement: Draft posts start as outlines
A planned post SHALL start as a draft in `writing/` with its headings and, under each, the questions
only Marcos can answer. Its prose is written from his answers.

#### Scenario: Planned post in production
- **WHEN** the site is built for production
- **THEN** draft posts are not listed or built
