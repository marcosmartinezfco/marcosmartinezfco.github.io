## 1. Format and restructure

- [x] 1.1 Schemas and build checks: `routine`, part `weeks`, `resources` and `interview`, and `moved` in `course.yaml`; the `drill` and `guide` kinds; interview parts close on a published drill or project; drills need a notebook in production; published lessons of an interview part need no notebook of their own. Tests first, one per scenario. Check: `pnpm -C site test` covers every new scenario.
- [x] 1.2 Course page: the routine above the steps, weeks and resources in each part heading; redirect pages for `moved` entries. Check: tests for both; screenshots at 375, 768 and 1440 px; impeccable detect is clean.
- [x] 1.3 `tools/run_notebooks.py` fails, naming the notebook and the cell, when a "Show the answer" block's last Python statement is not an `assert`. Check: a test with a missing assert and one with a wrong value both fail.
- [x] 1.4 `tools/youtube.py`: when a lesson listed in `moved` still has a video in `videos.yaml`, the tool deletes that video and its record once the target lesson's video is fully up. Needs `video-review` merged first: it builds on the replace-and-delete of a re-voiced lesson there. Check: a test with a fake API.
- [x] 1.5 Restructure `courses/quant-interviews/course.yaml`:
  - the routine (daily drill, from week 10 a weekly mock); no part is marked `interview` yet;
  - one part per Block 1 chapter (0–12) with weeks and resources as in `design.md`. Each part holds its old Part 1 lessons, still published, and a draft drill stub (`chNN-drill`). Distributions sits in ch. 5 and markov-chains in ch. 11, the later of the two chapters that absorb each;
  - draft parts for Research track, Trading games, Statistics for traders, Systematic-fund toolkit and Interview mode, with draft stubs for their steps (`kind: guide` for the Interview mode steps);
  - a "Later" part of drafts: ml-without-overfitting, linear-algebra, time-series;
  - the other old Parts 2–4 folders removed, as mapped in `design.md`;
  - the `requires` of every remaining lesson and stub repointed to ids that still exist (for example ml-without-overfitting and time-series, which required removed lessons).

  Check: the build passes; the production course page shows the chapter parts with the old Part 1 lessons and hides the all-draft parts; step numbers run across parts (the first step of ch. 1 follows the last of ch. 0).

## 2. Block 1, chapter by chapter

All thirteen chapters' pages and drills are published (#45–#59); their videos are `lesson-pipeline` task 4.1.

Each chapter is one branch and one pull request, and goes through the review flow in `design.md`:
1. **Design brief.** The lessons (2–4, one video each) and their ids, keeping an old id where the content matches. For each lesson: what its video covers, the opening question with its source, the result and the book's derivation, the variants, and the Green Book problems with spoken answers. Then the drill's sections and timed set.
2. **Review the brief.** Opus reviewers (story, maths, sync) review the brief until a fresh reviewer finds nothing.
3. **Build the pages.** Sonnet builders write the pages and the drill notebook; Opus reviewers review them until clean.
4. **Publish (website first).** Publish the lessons and the drill; lessons show "video coming soon", except that a new lesson an old lesson's reviewed video still covers MAY show that video (its `youtube` id) until its own is up. In the same pull request, replace the old:
   - remove the old lessons the chapter absorbs and add their `moved` entries;
   - repoint every remaining `requires` from removed ids to the new ones;
   - mark the part `interview: true`.

5. **Videos.** Tracked by `lesson-pipeline` task 4.1, one pull request per video; each video appears on its page once Marcos approves it and it is up, and the upload tool then deletes the replaced old video.

Check for each:
- the pages meet Interview level;
- the drill meets the Notebook standard and Timed problem set;
- `tools/run_notebooks.py` passes;
- the build passes;
- the old URLs redirect.

- [x] 2.1 Ch. 0 · Method (Green Book ch. 2): the method, backward induction, how to drill with the mental-maths log and the misses log. Absorbs interview-method.
- [x] 2.2 Ch. 1 · Probability and counting (4.1–4.2). Absorbs probability and counting.
- [x] 2.3 Ch. 2 · Conditional probability (4.3). Absorbs bayes.
- [x] 2.4 Ch. 3 · Random variables (4.4).
- [x] 2.5 Ch. 4 · Expectation (4.5). Absorbs expected-value and indicators.
- [x] 2.6 Ch. 5 · Continuous random variables (4.4). Absorbs distributions, with ch. 3 and 4, and removes it.
- [x] 2.7 Ch. 6 · Moments. Absorbs variance.
- [x] 2.8 Ch. 7 · Joint distributions (4.5), with two-asset portfolio variance.
- [x] 2.9 Ch. 8 · Transformations (4.6): order statistics and sums.
- [x] 2.10 Ch. 9 · Conditional expectation (5.3).
- [x] 2.11 Ch. 10 · Inequalities and limit theorems. Absorbs central-limit-theorem.
- [x] 2.12 Ch. 11 · Markov chains: chains and random walks from Blitzstein ch. 11 (Green Book 5.1); martingales and gambler's ruin from Green Book 5.2, named as their source. Absorbs markov-chains, with ch. 9, and rewrites it in place (same id, no `moved` entry).
- [x] 2.13 Ch. 12 · Price a dice game: the project with a rule-change timed set; `ch12-drill` holds the first mixed mock and the First-mock section. Replaces the price-a-dice-game video.

## 3. Later blocks

Each block starts with a design brief that sets its lessons, drills and readings. It then goes through the same flow and the same checks as group 2, one pull request per part. That includes the `moved` entries, the repointed `requires` and the `interview` mark (guides are exempt from Interview level and timed sets).

- [ ] 3.0 Research track, stage by stage as in `design.md` (from crypto-signal, edge-or-luck, research-loop and a section of time-series). Each stage is published, reviewed clean, before its weeks start (stage 1 by week 7). The track is never marked `interview`: Interview level and the video check do not apply, and its stages have no videos.
- [ ] 3.1 Trading games: betting and Kelly (from sizing), market making I (fair value and width), market making II (adverse selection, inventory, a notebook bot to quote against), estimation and Fermi questions.
- [ ] 3.2 Statistics for traders: estimators, tests and multiple testing (from maximum-likelihood and hypothesis-tests); regression and beta (from regression, factors-and-beta and the matrix OLS of linear-algebra); cross-validation and regularisation (ISLP ch. 5–6).
- [ ] 3.3 Systematic-fund toolkit: Sharpe and honest backtesting (from bootstrap-sharpe and honest-backtesting); options basics.
- [ ] 3.4 Interview mode, as guides: the mock-interview kit (from mock-interviews), the pitch and career story (from research-presentation), firm playbooks with test formats and sources.

## 4. Close

- [x] 4.1 Amend `openspec/changes/lesson-pipeline`:
  - in `tasks.md`, plan the videos chapter by chapter (its task 4.1) in place of the old parts;
  - in `lesson-video`'s "Video shapes", each video covers what its chapter's design brief lists, and a lesson's recap names the rule and ends with at most one line pointing to the page;
  - only lessons and projects have videos, not drills or guides.

  Check: `openspec validate lesson-pipeline --strict` passes; the pipeline no longer plans videos for the old Parts 2–4. ("Reviewed before voice" already states the review flow.)
- [ ] 4.2 Archive `lesson-pipeline` before this change. Check: `openspec/specs/lesson-format` has the video-file rows when this change is archived.
- [x] 4.3 Wiki: the course page in `~/wiki` describes the companion structure and the routine. Check: the page is committed and pushed. Done: `architecture/quant-interviews-course`.
