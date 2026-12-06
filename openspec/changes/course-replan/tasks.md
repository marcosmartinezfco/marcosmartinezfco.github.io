## 1. Format and restructure

- [ ] 1.1 Schemas and build checks: `interview`, `routine`, part `weeks` and `resources`, `moved` in `course.yaml`; the `drill` and `guide` kinds; parts close on a drill; drills need a notebook in production; published interview lessons need no notebook of their own when their part ends with a published drill. Tests first, one per scenario. Check: `pnpm -C site test` covers every new scenario.
- [ ] 1.2 Course page: the routine above the steps, weeks and resources in each part heading; redirect pages for `moved` entries. Check: tests for both; screenshots at 375, 768 and 1440 px; impeccable detect is clean.
- [ ] 1.3 `tools/run_notebooks.py` fails, naming the notebook and the cell, when a "Show the answer" block's last Python statement is not an `assert`. Check: a test with a missing assert and one with a wrong value both fail.
- [ ] 1.4 Restructure `courses/quant-interviews/course.yaml`:
  - `interview: true` and the routine (daily drill, from week 10 a weekly mock);
  - one part per Block 1 chapter (0–12) with weeks and resources as in `design.md`. Each part holds its old Part 1 lessons, still published, and a draft drill stub (`chNN-drill`);
  - draft parts for Trading games, Statistics for traders, Systematic-fund toolkit and Interview mode, with draft stubs for their steps (`kind: guide` for the Interview mode steps);
  - a "Later" part of drafts: ml-without-overfitting, linear-algebra, time-series;
  - the other old Parts 2–4 folders removed, as mapped in `design.md`.

  Check: the build passes; the production course page shows the chapter parts with the old Part 1 lessons and hides the all-draft parts; step numbers run across parts (the first step of ch. 1 follows the last of ch. 0).

## 2. Block 1, chapter by chapter

Each chapter is one branch and one pull request, and goes through the design-first review flow of `lesson-pipeline` task group 4:
1. **Design brief.** The lessons (2–4, one video each) and their ids, keeping an old id where the content matches. For each lesson: the opening question with its source, the result and the book's derivation, the variants, and the Green Book problems with spoken answers. Then the drill's sections and timed set.
2. **Review the brief.** The reviewer team (maths, story, sync) reviews the brief until a fresh reviewer finds nothing.
3. **Build.** Pages, `script.md`, `scene.py` and tests, the drill notebook. Silent renders reviewed by the team until clean, then the Opus gate.
4. **Voice and publish.** Voice the videos and upload them unlisted, then publish the lessons and the drill.
5. **Replace the old.** Remove the old lessons the chapter absorbs, add their `moved` entries, take each replaced video out of the playlist and `videos.yaml`, and delete the old upload once the owner confirms.

Check for each: the pages meet Interview level; the drill meets the Notebook standard and Timed problem set; `tools/run_notebooks.py` passes; the videos play on the pages; the old URLs redirect.

- [ ] 2.1 Ch. 0 · Method (Green Book ch. 2): the method, backward induction, how to drill with the mental-maths log and the misses log. Absorbs interview-method.
- [ ] 2.2 Ch. 1 · Probability and counting (4.1–4.2). Absorbs probability and counting.
- [ ] 2.3 Ch. 2 · Conditional probability (4.3). Absorbs bayes.
- [ ] 2.4 Ch. 3 · Random variables (4.4).
- [ ] 2.5 Ch. 4 · Expectation (4.5). Absorbs expected-value and indicators.
- [ ] 2.6 Ch. 5 · Continuous random variables (4.4). Absorbs distributions, with ch. 3.
- [ ] 2.7 Ch. 6 · Moments. Absorbs variance.
- [ ] 2.8 Ch. 7 · Joint distributions (4.5), with two-asset portfolio variance.
- [ ] 2.9 Ch. 8 · Transformations (4.6): order statistics and sums.
- [ ] 2.10 Ch. 9 · Conditional expectation (5.3).
- [ ] 2.11 Ch. 10 · Inequalities and limit theorems. Absorbs central-limit-theorem.
- [ ] 2.12 Ch. 11 · Markov chains (5.1–5.2): random walks, martingales, gambler's ruin. Absorbs markov-chains, with ch. 9.
- [ ] 2.13 Ch. 12 · Price a dice game: rebuilt as a project with a timed mixed set with rule changes, and a "First mock" section (how to run a talk-aloud mock, a self-scoring sheet). Replaces the price-a-dice-game video.

## 3. Later blocks

Each block starts with a design brief that sets its lessons, drills and readings. It then goes through the same flow as group 2, one pull request per part, and adds `moved` entries for the old lessons it absorbs.

- [ ] 3.1 Trading games: betting and Kelly (from sizing), market making I (fair value and width), market making II (adverse selection, inventory, a notebook bot to quote against), estimation and Fermi questions.
- [ ] 3.2 Statistics for traders: estimators, tests and multiple testing (from maximum-likelihood and hypothesis-tests); regression and beta (from regression, factors-and-beta and the matrix OLS of linear-algebra).
- [ ] 3.3 Systematic-fund toolkit: Sharpe and honest backtesting (from bootstrap-sharpe and honest-backtesting); options basics; the research project on futures or equities (from crypto-signal, edge-or-luck, research-loop and a section of time-series).
- [ ] 3.4 Interview mode, as guides: the mock-interview kit (from mock-interviews), the pitch and career story (from research-presentation), firm playbooks with test formats and sources.

## 4. Close

- [ ] 4.1 In `openspec/changes/lesson-pipeline/tasks.md`, mark tasks 4.2–4.4 as replaced by this change. Check: the pipeline change no longer plans videos for the old Parts 2–4.
- [ ] 4.2 Wiki: the course page in `~/wiki` describes the companion structure and the routine. Check: the page is committed and pushed.
