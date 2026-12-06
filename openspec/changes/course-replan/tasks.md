## 1. Plan

- [ ] 1.1 Rewrite `courses/quant-interviews/course.yaml` to the four parts and 24 steps of the proposal, with the study plan (weeks, resources by chapter, daily drill). Lessons moved to Later become drafts outside the parts; prediction-market calibration is removed. Check: the course page lists 24 steps in four parts and the build passes.
- [ ] 1.2 Course page shows the study plan (schema in `content.config.ts`, block on the course page). Check: a test for the schema and the block; screenshots at 375, 768 and 1440 px.

## 2. Part 1 at interview level

- [ ] 2.0 Redo each Part 1 lesson at interview level: page, notebook and video open on an interview question, teach the tool, solve variants, end with the spoken answer. Videos through the design-first review flow; each new video replaces the live one. Check: a reviewer finds no section that teaches university basics at length.

- [ ] 2.1 Order statistics in distributions, random walks in Markov chains, "how to drill" in the method lesson; price a dice game as a timed set with rule changes. Check: pages, notebooks and tests updated; notebooks run.
- [ ] 2.2 A timed problem set in each Part 1 notebook. Check: `tools/run_notebooks.py` passes; each set meets the requirement.

## 3. Part 2 · Trading games

- [ ] 3.1 Betting and Kelly (from sizing, with two-asset variance).
- [ ] 3.2 Market making I: fair value and spread.
- [ ] 3.3 Market making II: adverse selection, inventory, a notebook bot to quote against.
- [ ] 3.4 Estimation and Fermi questions.
- [ ] 3.5 Statistics for traders (LLN and CLT, bias of the variance estimate, MLE of a normal).
- [ ] 3.6 Hypothesis tests and multiple testing (from the existing lesson).

Check for each: page, notebook with timed set, tests; published.

## 4. Part 3 · Systematic-fund toolkit

- [ ] 4.1 Regression and beta (absorbs the matrix OLS derivation and factors).
- [ ] 4.2 Sharpe and the bootstrap.
- [ ] 4.3 Backtesting honestly.
- [ ] 4.4 Options basics (put-call parity, Greeks, skew intuition).
- [ ] 4.5 The research project on futures or equities (absorbs the research loop as its template, returns and time series, and "is the edge real").

Check: as 3.

## 5. Part 4 · Interview mode

- [ ] 5.1 Mock-interview kit (question bank by topic, a self-scoring sheet, how to run weekly mocks).
- [ ] 5.2 Project pitch and career story.
- [ ] 5.3 Firm playbooks (test formats and stages, with sources).

Check: as 3.
