## Why

The quant interviews course has four steps and no plan for the rest, and the writing section has one
post. Both need a roadmap so lessons and posts can be built and published one at a time without
re-deciding the shape each time.

## What Changes

- Plan the quant interviews course as Marcos's own study path to a quant trader or researcher role at
  a systematic hedge fund, in 26 weeks, four parts and 31 steps: probability and calculus, linear algebra and
  statistics for research, research in practice (live projects on crypto
  and prediction-market data), and hedge-fund research skills. Each step is proposed in `design.md`: what you learn, a typical interview question, the
  demo, the notebook and the video.
- Group the steps on the course page under their part headings (`Part 1 · Probability`).
  `course.yaml` lists parts, each with a title and its lessons.
- Create every planned step as a draft (`status: draft`), with the existing "video coming soon"
  placeholder, so steps go live one by one.
- Add two draft posts with outlines and the questions Marcos needs to answer: lessons from building
  Low Carbon Trade, and making sourdough.
- Add a project skill, `writing-voice`, that drafts and edits posts in Marcos's voice and rejects
  common AI-writing patterns.

## Capabilities

### New Capabilities

- `writing-voice`: the project skill for drafting and editing posts in Marcos's voice.

### Modified Capabilities

- `course-pages`: the course page groups steps under part headings.
- `lesson-format`: `course.yaml` lists parts instead of a flat list of lessons.

## Impact

- `site/src/content.config.ts` (course schema), `site/src/lib/catalog.ts` (study order across
  parts), and the course page with its tests.
- `courses/quant-interviews/`: `course.yaml` and the new draft lesson folders.
- `writing/`: two new draft posts.
- `.claude/skills/writing-voice/SKILL.md`.
