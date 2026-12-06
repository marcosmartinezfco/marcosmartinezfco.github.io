## Why

The quant-interviews course was planned as 28 lessons. A review against what interviews actually test (three research reports on prop-shop and systematic-fund trader interviews and on how people prepare; summary and sources in `design.md`) found:

- Part 1 (probability) is on target.
- Parts 2–4 are mostly a researcher course: refreshers, MLE, machine learning, time series, two projects. Trader interviews rarely ask for these.
- The bigger gap is format. Trader interviews filter on speed under pressure: mental-maths tests, timed probability tests, live market-making and betting games. The course has no drilling, no games, and one mock step at the end.

The goal is a quant trader seat in about 26 weeks at 10–15 hours a week, so every hour has to go where interviews look.

## What Changes

- The course becomes four parts in 24 steps, each part tied to weeks:
  - **Probability at speed** (steps 1–10, weeks 1–6): Part 1 as it is, with order statistics added to distributions and random walks to Markov chains. Price a dice game becomes a timed set with rule changes.
  - **Trading games** (11–16, weeks 7–12): betting and Kelly, market making in two steps with a notebook bot to quote against, estimation, statistics for traders, hypothesis tests and multiple testing.
  - **Systematic-fund toolkit** (17–21, weeks 13–18): regression and beta, Sharpe and the bootstrap, honest backtesting, options basics, one research project on futures or equities.
  - **Interview mode** (22–24, weeks 17–26): a mock-interview kit used weekly, the project pitch and career story, firm playbooks with test formats.
- **New:** every lesson gets a timed problem set; the course page gets a study plan (weeks, the daily drill, and outside books and platforms by chapter, so the course does not rebuild what a book does well).
- **Daily drill**, about 25 minutes: mental arithmetic, two timed problems, re-solving yesterday's misses from memory.
- **Cut:** prediction-market calibration (no interview asks for it). **Later**, as hidden drafts after a first offer: machine learning without overfitting, the linear algebra and optimisation refreshers.
- **Merged:** LLN/CLT and MLE into statistics for traders; factors into regression; the research loop, returns and time series, and "is the edge real" into the one project; sizing into betting and Kelly.

## Capabilities

### New Capabilities

### Modified Capabilities
- `lesson-format`: lessons and projects get a timed problem set.
- `course-pages`: a course page shows a study plan above its steps.

## Impact

- `courses/quant-interviews/course.yaml` (parts and order) and the lesson folders of Parts 2–4: new, merged, renamed, moved to draft or removed.
- `site/` course page: the study plan block.
- Part 1's videos, being reworked through the review process, are unaffected; Parts 2–4 videos and notebook rewrites wait for this change.
