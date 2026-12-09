## Context

Evidence: three research reports (2026-12-06, sources inside each; kept in the owner's work folder, not the repo) and an Opus fit review of the course against them:
- prop-shop trader interviews (Jane Street, Optiver, SIG, IMC, Citadel Securities, HRT, Flow, Akuna, DRW, Jump);
- systematic hedge-fund trader and researcher interviews (Citadel, Millennium, Cubist, Balyasny, Two Sigma, D. E. Shaw, Man AHL, G-Research, WorldQuant, Qube, Squarepoint);
- prep resources and plans.

Most of it comes from prep sites and Glassdoor snippets, not first-hand reports, so it is directional.

What it says:
- Probability and expected value under changing rules are tested always, everywhere. The depth is undergraduate and the speed is high.
- Speed gates come first: mental-arithmetic tests at Optiver (80 questions in 8 minutes, pass about 54) and Flow (negative marking); timed probability and statistics quizzes at G-Research, Citadel and Millennium, failed on speed rather than knowledge. A rusty candidate needs 8–10 weeks of daily practice to reach the arithmetic bar.
- Live market-making games are the main in-person test at Optiver, IMC, SIG, Citadel Securities and DRW. Bankroll and Kelly questions appear at Optiver, IMC, Jane Street and HRT. Order statistics, random walks and simple game theory come up at HRT, Jump, SIG and Optiver.
- Systematic funds add statistics (tests, multiple testing, regression assumptions), Sharpe and backtest hygiene, and a deep review of the candidate's own research. Machine learning, time-series depth and linear algebra are rare for trader seats.
- Every plan says the same: read, then drill cold, re-derive misses the next day, and do talk-aloud mocks from about week 10 ("mocks beat more PDFs").

The owner's decisions (2026-12-06): a companion to the reading list, chapter by chapter; the maths and probability core first, as a deep block of about 10 weeks; interview level throughout; both prop and systematic-fund seats.

## Decisions

### A companion to the books, not standalone lessons
The books already teach the theory well; the course makes them faster to study and ties them to interviews. Block 1 follows Blitzstein & Hwang chapter by chapter, because its story proofs are the kind of reasoning interviewers want to hear. The Green Book is the drill source, matched to each chapter by section:

| Green Book | Section |
|---|---|
| ch. 2 | brain teasers |
| 4.1–4.2 | basic probability, combinatorial analysis |
| 4.3 | conditional probability and Bayes |
| 4.4 | discrete and continuous distributions |
| 4.5 | expected value, variance and covariance |
| 4.6 | order statistics |
| 5.1–5.2 | Markov chains; martingales and random walks |
| 5.3 | dynamic programming |

Blitzstein ch. 11 has no martingales and works gambler's ruin in ch. 2 by first-step analysis, so ch. 11 teaches those from Green Book 5.2, named as the source. Chapters 6 and 10 have no Green Book section; their problems come from Blitzstein's exercises, *Heard on the Street* or a prep site, named as the source.

The course gives what no single book does: the videos, problems tied to interview questions and solved aloud, the timed sets, the market-making and betting steps with a notebook opponent, the one project and its pitch, the mock kit and the routine.

### One video per lesson, the chapter as a part
A chapter needs 2–4 videos. Each video is its own lesson and the chapter is a part, closed by a drill step. This keeps the video pipeline, the upload tool and the lesson page as they are (one `youtube` id per lesson), and the course page already groups steps under parts. A lesson whose content matches an old one keeps the old id, which saves a redirect.

### Interview level, written as checkable rules
Interview level was judged by the owner watching step 1: a video that rebuilds what a probability is on dice is worth seconds in an interview, however well made. The rules are written so a build or a reviewer can check them:
- a part opts in with `interview: true` once its steps meet the rules. A part is marked when its chapter is published, so the old lessons that stay live during the rollout are never held to rules they were not written for;
- the first section is an interview question that names its source;
- no `##` section is given to a definition or rule from a first university course;
- the video's first narrated line poses the same question;
- the page ends on sourced interview problems with spoken answers, then the summary.

University basics take a sentence. Keeping the existing lessons because they were already made was rejected: that cost is already paid.

### The review flow
Every lesson, drill and video goes through the same flow, the one the owner chose:
1. **Design first.** A brief per chapter (or per later part) sets the lessons and their ids, what each video covers, the opening questions with sources, the derivations, the variants, the interview problems with spoken answers, and the drill's sections and timed set.
2. **Build.** Builder agents on Sonnet write pages, scripts, scenes, tests and the drill notebook from the brief.
3. **Review until clean.** Reviewer agents on Opus read the brief, page, script, scene and review sheets through three lenses (story, maths, picture–narration sync) and report without editing. A builder applies the reports, and a fresh reviewer reviews again until a round reports nothing (at most four rounds; what is left then goes to the owner).
4. **Gate.** One Opus reviewer checks a chapter's pages and drill together for consistency before they are published. For a video, the consistency check is its last review round, against the chapter's earlier videos.
5. **Website first.** A chapter's pages and drill are published as soon as their review is clean, so the learner can study them; its lessons show "video coming soon" until their videos are up.
6. **Voice and upload.** Videos follow on their own schedule, one pull request per video, through steps 2–4. Each video's 1080p voiced draft is approved by the owner before the 4K take and the upload. The new upload replaces any old video, and the upload tool deletes the old one.

`lesson-pipeline`'s "Reviewed before voice" requirement states the same flow for videos.

### Drills, timed sets and the routine
Each chapter's drill notebook holds the worked problems and exercises of the Notebook standard, then a timed set after the closing summary. Each answer in the set ends with an `assert` on its stated value, so `tools/run_notebooks.py` fails on a wrong answer, and the tool rejects an answer block without one.

The routine (`course.yaml`, shown on the course page) covers the speed work no lesson can:
- about 25 minutes a day from week 1: mental arithmetic (Zetamac, then 80-in-8 practice tests), two timed problems, and re-solving yesterday's misses;
- from week 10, one mock a week.

Chapter 0 teaches how to drill and gives the mental-maths score log and the misses log, a table to copy (date, problem, source, what went wrong, re-solve date). The first mock happens in chapter 12, week 10, with a short guide and a self-scoring sheet. The full kit comes in Interview mode.

### Steps that are not puzzles
The mock kit, the pitch and career story, and the firm playbooks cannot open on a puzzle or end on a timed set. They are `guide` steps, exempt from both rules. Projects of an interview part keep their own page structure but end on a timed set.

### Statistics and backtesting merged
Following the fit review, estimators, tests and multiple testing make one step, and the Sharpe ratio and honest backtesting make one step. Each pair answers one interview question: "is this result real?" for statistics, "should I trust this Sharpe?" for backtesting. Splitting them would cost steps the evidence does not justify. The law of large numbers and the CLT move to chapter 10.

### Weeks
The plan runs 26 weeks at 10–15 hours a week, about 310 hours, split roughly as theory 27%, timed drilling with mental maths 42%, games and mocks 20%, the research track 11% (about 34 hours: two hours a week inside the 10–15, weeks 7–22).

| Part | Weeks |
|---|---|
| Block 1 | 1–10 |
| Trading games | 11–15 |
| Statistics for traders | 14–17 |
| Research track | 7–22 (about two hours a week) |
| Systematic-fund toolkit | 16–21 |
| Interview mode | 10–26 (weekly mocks from week 10, two a week from week 20, pitch weeks 21–22, playbooks and firm sample tests weeks 22–24) |

Block 1 takes four weeks more than the fit review's six. Trading games therefore start in week 11, and live games need a partner by week 13.

### Research track from week 7
The owner's current seat runs the trading platform: no research, no PnL. Experienced hires at systematic funds are judged on research they can defend, so the job, not only the interview, needs a project. It runs in parallel at about two hours a week, but each stage starts only once the chapters it needs are done, so the owner has the minimum maths first:
1. Weeks 7–9, data and returns (needs ch. 4–6: expectation, variance, moments): daily futures or equity data, cleaned and aligned with pandas; returns, volatility, skew, resampling. pandas is learnt here by using it, not in a separate course.
2. Weeks 9–13, first signals (needs ch. 7 and 10: correlation, LLN and CLT): a simple trend or carry signal, lag-1 autocorrelation, stationarity (from time-series).
3. Weeks 15–19, testing, one week behind each Statistics for traders step (tests, then beta, then cross-validation): t-statistics, multiple testing, regression on the market (beta), cross-validation.
4. Weeks 18–22, backtest and write-up: costs, out-of-sample, Sharpe, the research template (from research-loop); results ready for the pitch (Interview mode, weeks 21–22).

The track is a normal part, not an interview part: its steps are projects with notebooks, exempt from Interview level. Each stage is published, reviewed clean, before its weeks start.

### Reading for later blocks
From the owner's reading list, cut to what interviews or the project need. Chapters are cited only where known; otherwise by topic.
- Trading games: Harris, *Trading and Exchanges* (dealers and bid–ask spreads); TraderMath and TradingInterview.com for market-making games.
- Statistics for traders: James et al., *ISLP* ch. 3, 5 and 6 (regression, resampling and cross-validation, regularisation); Ruppert & Matteson (regression and resampling chapters).
- Systematic-fund toolkit: Chan, *Quantitative Trading* (backtesting); López de Prado, *Advances in Financial Machine Learning* ch. 7, 11, 12 and 14; Grinold & Kahn (information ratio, fundamental law); Narang, *Inside the Black Box*, one read before week 16; Hull or Natenberg and Green Book ch. 6 (options and Greeks sections) for options.
- Interview mode: Crack, *Heard on the Street*, and Mosteller, *Fifty Challenging Problems in Probability*, for breadth.
- Later: *ISLP* ch. 10, for machine learning.

### Where the old lessons go

| Old lesson | Goes to |
|---|---|
| probability, counting | ch. 1 |
| interview-method | ch. 0 |
| bayes | ch. 2 |
| distributions | ch. 3, 4 and 5 |
| expected-value, indicators | ch. 4 |
| variance | ch. 6 |
| optimisation | ch. 7 (two-asset variance); the rest removed |
| central-limit-theorem | ch. 10 |
| markov-chains | ch. 9 (first-step analysis) and 11 |
| price-a-dice-game | ch. 12, rebuilt |
| sizing | betting and Kelly |
| maximum-likelihood, hypothesis-tests | statistics for traders |
| regression, factors-and-beta | regression and beta (matrix OLS from linear-algebra) |
| bootstrap-sharpe, honest-backtesting | Sharpe and honest backtesting |
| crypto-signal, edge-or-luck, research-loop | the research project (research-loop as its template; time-series as one section) |
| mock-interviews | mock-interview kit |
| research-presentation | pitch and career story |
| ml-without-overfitting, linear-algebra, time-series | Later (drafts) |
| prediction-market-calibration | removed (no interview asks for it) |

Old Part 1 lessons stay published in their chapter's part until the chapter replaces them. An old lesson absorbed by two chapters sits in the later chapter's part (distributions in ch. 5, markov-chains in ch. 11), so it never sits in a part that has become an interview part. When a chapter is published, in the same pull request:
- its old lessons are removed;
- their `moved` entries are added;
- the `requires` of every remaining lesson are repointed from removed ids to the new ones, so the build passes at every step;
- the part is marked `interview: true`;
- the new videos replace the old ones. Old Parts 2–4 lessons go offline at the restructure. Builders read their content from git history. Their redirects come when the absorbing lesson is published.

### Archive order
`lesson-pipeline` archives first. Both changes modify the Lesson folder requirement; this change restates it with `lesson-pipeline`'s video-file rows and scenario, plus the `drill` and `guide` kinds, so archiving it second keeps both. The `video-review` branch (the review flow, `tools/review_sheet.py` and replace-on-upload in `tools/youtube.py`) merges into main before any task of this change starts; task 1.4 and the "Reviewed before voice" text depend on it.

### Both seat types until the recruiter says otherwise
Nothing found describes a trader loop at a systematic fund for an experienced lateral hire. The plan covers prop-style games and systematic-fund skills. The question for the recruiter: do those seats use speed tests and market-making games, or strategy-and-risk discussions? The answer rebalances the later blocks; Block 1 is needed either way.

## Risks

- **Block 1 is long.** About 30 videos in 10 weeks. Mitigation: the learner reads and drills from the books while videos are made; a chapter is published only when its drill is ready, and old lessons stay live until then.
- **Thin evidence for lateral systematic-fund seats.** Mitigation: ask the recruiter early; if prop-style games matter most, start trading games in week 8, alongside chapters 9–11.
- **Mocks need a person.** Mitigation: line up a partner by week 10 (desk colleagues, QuantNet or Discord peers, paid mocks).
