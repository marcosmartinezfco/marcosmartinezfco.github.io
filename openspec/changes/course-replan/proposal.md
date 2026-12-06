## Why

The quant-interviews course is meant to get its learner through quant trader interviews, which test maths and probability more than anything else. The current course drifted into thin standalone lessons pitched at basics (step 1 rebuilds what a probability is on dice), and three of its four parts are a researcher course that trader interviews rarely touch (evidence in `design.md`).

The owner already has a reading list that covers the theory well. What he needs is help studying it: videos that teach each chapter the way the book does, then interview problems solved at interview speed, then timed drilling.

## What Changes

- **The course becomes a companion to the reading list.** Block 1, the maths and probability core, follows Blitzstein & Hwang, *Introduction to Probability* (2e), chapter by chapter, over about 10 weeks. Each chapter is a part of the course:
  - 2–4 short lessons, one video each, teach the chapter's key results the way the book does (derivations, story proofs). Each lesson opens on an interview question that names its source and closes on the matching problems from Zhou, *A Practical Guide to Quantitative Finance Interviews* (the Green Book), solved at interview level with the answer as it would be said aloud.
  - A drill step ends the chapter: a notebook with worked problems and a timed problem set.
  - The learner reads the chapter, watches, then drills.

| Ch. | Blitzstein | Green Book | Lessons teach | Interview examples | Weeks |
|---|---|---|---|---|---|
| 0 | — | ch. 2 | the method (restate, small cases, symmetry, extremes), backward induction, how to drill | short brainteasers, the pirates puzzle | 1 |
| 1 | 1 Probability and counting | 4.1–4.2 | story counting, birthday-type problems, inclusion–exclusion | full house, committees, matching | 1–2 |
| 2 | 2 Conditional probability | 4.3 | Bayes, total probability, traps | Monty Hall, test positives | 2–3 |
| 3 | 3 Random variables | 4.4 | binomial and hypergeometric by their stories | draws without replacement | 3 |
| 4 | 4 Expectation | 4.5 | linearity and indicators, LOTUS, geometric, Poisson | hats, coupon collector | 4 |
| 5 | 5 Continuous random variables | 4.4 | uniform, normal, exponential, memorylessness | broken stick, arrival times | 5 |
| 6 | 6 Moments | — | variance, skew, MGF (light) | same mean, different risk | 5–6 |
| 7 | 7 Joint distributions | 4.5 | covariance, correlation, multinomial | correlated dice, two-asset portfolios | 6 |
| 8 | 8 Transformations | 4.6 | order statistics, sums | max of n uniforms | 7 |
| 9 | 9 Conditional expectation | 5.3 | Adam's and Eve's laws, first-step analysis | two heads in a row, dice games | 7–8 |
| 10 | 10 Inequalities and limit theorems | — | LLN, CLT | coin-flip estimates | 8 |
| 11 | 11 Markov chains | 5.1–5.2 | chains and random walks (from the book); martingales and gambler's ruin (from Green Book 5.2) | ruin, hitting times | 9 |
| 12 | project | mixed | a timed mixed set, the first mock | price a dice game with rule changes | 10 |

- **Later blocks** keep the same format and are planned in less detail; each gets its design brief when the block before it is done, except the Research track, whose stage briefs come before each stage's weeks:
  - **Trading games** (weeks 11–15): betting and Kelly, market making in two steps with a notebook bot to quote against, estimation and Fermi questions.
  - **Statistics for traders** (weeks 14–17): estimators, tests and multiple testing in one step; regression and beta; cross-validation and regularisation.
  - **Research track** (weeks 7–22, about two hours a week inside the weekly budget): one research project on futures or equities, started once chapters 0–6 give the minimum maths, and built in stages as the rest arrives: data, returns and pandas first, then signals, tests, a backtest and the write-up.
  - **Systematic-fund toolkit** (weeks 16–21): Sharpe and honest backtesting, options basics.
  - **Interview mode** (weeks 10–26): a mock-interview kit, the project pitch and career story, firm playbooks. Weekly mocks start in week 10.
  - **Later** (after a first offer, hidden drafts): machine learning without overfitting, linear algebra and PCA, time-series depth.
- **Routine on the course page:** a daily drill of about 25 minutes (mental arithmetic, two timed problems, re-solving yesterday's misses from the misses log) and, from week 10, one mock a week. Each part heading shows its weeks and the chapters to read.
- **Format rules** (`lesson-format`): a part can be marked as an interview part once its chapter is published. Its lessons follow an interview-level page structure, its drills and projects end on a timed set whose answers assert their values, and two new step kinds exist: `drill` and `guide` (for the interview-mode steps, which are not puzzles).
- **Moved lessons:** a lesson id that goes away can redirect to the lesson that absorbed it.
- **Every existing lesson is redone or removed.** Nothing is kept because it was already made. The map is in `design.md`. The Part 1 videos are redone through the design-first review flow and replace the live ones.

## Capabilities

### New Capabilities

### Modified Capabilities
- `lesson-format`: interview parts, the `drill` and `guide` kinds, the interview-level page and notebook structure, timed problem sets.
- `course-pages`: the routine and per-part weeks and reading on the course page; redirects for moved lessons.

## Impact

- `site/`: the `course.yaml` and `lesson.yaml` schemas, build checks, the course page (routine, part headings), redirect pages for moved lessons.
- `tools/run_notebooks.py`: fails on a timed-set answer without an `assert`.
- `tools/youtube.py`: deletes the video of a moved lesson once its replacement is up.
- `courses/quant-interviews/`: `course.yaml` rewritten; every lesson folder rebuilt, merged, made a draft or removed; Part 1 videos replaced and the old uploads deleted.
- **Old URLs.** Old Part 1 lessons stay published until their chapter replaces them, then redirect to it. The 18 lessons of the old Parts 2–4 go offline when the course is restructured: their pages give a 404 until the lesson that absorbs each one is published and a redirect is added. That gap is accepted: they were published on 2026-12-05 and 2026-12-06, have no videos and no known links from outside the course. Prediction-market calibration and the three Later lessons get no redirect.
- `openspec/changes/lesson-pipeline`: its video tasks for the old Parts 2–4 are dropped in favour of this change. Its "Reviewed before voice" requirement states the owner's review flow, and its "Video shapes" requirement is amended to the chapter briefs. `lesson-pipeline` archives before this change.
