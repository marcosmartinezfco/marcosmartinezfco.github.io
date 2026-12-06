## Context

The 28 steps of "Quant interviews" (`courses/quant-interviews/course.yaml`) each have a page, demos and a notebook. The lesson format already reserves `youtube` and `duration` in `lesson.yaml` and pipeline files in the lesson folder, and course pages show a light YouTube embed or a "video coming soon" strip. Derivada makes voiced Manim videos the same way this change needs: script, Manim scene with subtitles, silent review, a cloned voice placed on the subtitles, upload with captions. Its tools (`voice.py`, `youtube.py`) and voice clip may be copied here (permission confirmed 2026-12-05). The YouTube project and the Desktop OAuth client exist (terraform `google` workspace, project `marcosmartinezfco-youtube`); the client id and secret are in the Mac's login Keychain.

## Goals

- A learner who watches a step's video understands the idea well enough to work the page's examples: every formula is derived or demonstrated, never just stated.
- Learn fast: one idea per video, as long as it needs and no longer, no filler, no intros or outros.
- The video, page and notebook agree on every number.
- Made by hand on the Mac, one lesson at a time, with only the tooling Derivada already proved.

Non-goals: CI rendering or voicing, other languages, Shorts, a thumbnail designer, monetisation.

## Decisions

### The video teaches, the page practises
The video is the first contact with an idea: it builds the intuition, derives the result and shows it working. The page then repeats it in writing with the maths in full, the demos let the learner play, and the notebook makes them do it. So a video does not need every case the page covers; it needs the core argument, made visible.

### Teach, don't state
Each video must make the learner see *why*. Concretely: a formula appears only after the steps that produce it, or after a simulation or picture that shows it holding; every number said aloud is computed in `scene.py` from the same inputs as the page and checked by `test_scene.py`; and every video has at least one demonstration (an animated simulation, a geometric picture, a step-by-step count). Length is set by the argument, not a target. Rough estimates are in the plan below.

### Two video shapes
Lessons, in this order (a section may be one line when the idea is small):
1. **The question**: an interview-style question the idea answers, on screen.
2. **Intuition**: a picture or small case that makes the answer feel right.
3. **Derivation**: the result built step by step, every step on screen with its reason.
4. **Demonstration**: a simulation or animation showing the result holds, with the page's numbers.
5. **Back to the question**: the opening question answered with the method, the way to say it in an interview.
6. **Recap**: the page's summary bullets, then "the page has the demos, the notebook has the exercises".

Projects: **goal** (the question and why it matters), **method** (the lessons it uses, the steps), **result** (the numbers with their uncertainty, shown as the notebook's chart), **what it means** (the verdict, its limits, how to pitch it).

### Script and subtitles are one file
As in Derivada: `script.md` has one `##` heading per section and every line under a heading is one subtitle and one voice clip. `scene.py` reads the lines from the file, so the narration has one source. Each line gets `len(words) / WORDS_PER_SECOND + PAUSE` seconds (2.5 words per second and 0.3 s, Derivada's values; a scene may hold a line longer for an animation). Numbers are spelled the way they should be read ("four pounds twenty-five").

### Look: the site's palette on Manim's black
DESIGN.md already sets the video frame to `screen` black to match Manim. The scenes use the site's colours so the page's accents echo the video: `ink` `#F3EEE8` for text, `ghost` `#A39790` for secondary text, `peach` `#FFB98A` for what is new and the marked result, `mint` `#8FD9BE` for what the learner already has, `lavender` and `pink` for a second and third series, `correct`/`incorrect` only for right/wrong. Fonts: Manim's defaults, the system sans-serif for text, Menlo for code and LaTeX for maths; the site's Geist is not needed in the video. These live in `tools/video_style.py` so all 28 scenes look alike. 16:9, rendered at 4K 60 fps (`manim -qk`). Subtitles are not burned in: the `.srt` is uploaded as English captions.

### Voice: Marcos's Derivada voice
Marcos designed `s2-precise` with Qwen3-TTS VoiceDesign for Derivada and chose to use it here too (2026-12-06). `reference.wav`, `reference.txt` and `settings.yaml` are copied into `voice/`, and every line is cloned from that clip with the Base model, seed plus line number, on the Mac (MLX). The clip defines the voice; replacing it means re-voicing every uploaded video, and only Marcos decides it. Each clip is placed at its subtitle's start; a clip longer than its slot fails the step and names the line (fix: shorten the line or hold it longer), nothing is sped up or cut.

### Upload: unlisted first, one playlist
`tools/youtube.py`, ported from Derivada's `lessons/youtube.py`: OAuth client id and secret from the Keychain, the refresh token stored back in the Keychain after one browser login (the app is published, so it does not expire after 7 days). Each video goes up **unlisted** (Marcos, 2026-12-06: a private video does not play when embedded, and the page should show it at once), category Education, `containsSyntheticMedia: true`, title `Quant interviews NN · <title>`, a description with the summary, the page URL and a line saying the narration is AI-generated. English captions from the `.srt`. One playlist, "Quant interviews", in study order. A record file `courses/quant-interviews/videos.yaml` holds each step's video id, playlist and captions state, so a rerun after the daily quota only does what is left. Once a video is fully up, its id and duration go into `lesson.yaml` and its local media are deleted. Marcos switches videos to public in YouTube Studio when he is happy with them.

Quota (Derivada's reading, 2026-11-26): `videos.insert` has its own bucket of 100 a day; captions cost 400 units and playlist items 50 of 10,000 a day, so about 24 videos a day. Uploads from an unaudited project were not forced private in Derivada's test (they went up unlisted); if they are, the YouTube API audit is requested (task 3.4).

### Order of work
Videos are made in study order, part by part, one branch and pull request per part. The first video (step 1) settles the look and the shared style module. Within a part: designs, scripts and scenes by builder agents; review rounds by Opus reviewers (story, maths, sync) until clean; one Opus gate for the part; then voice and upload.

Why reviewers and a design (2026-12-06): Part 1 first went up after only the builders' own checks and a glance at contact sheets, and step 1 opened on the birthday question then turned to dice without saying why. Derivada had learned the same lesson: gaps are caught when the script is designed, by reviewers reading as the learner, not after the video is made. Frames taken every few seconds hid empty screens and lost labels; the review sheet takes one frame per line, with the line, so the picture can be checked against the words.

## Video plan

For each step: what the video covers, what you learn, what is shown, and a rough length. Numbers are the page's.

### Part 1 · Probability

1. **Probability** (~4 min). Covers: probability as a long-run share; "or" adds for exclusive outcomes, "and" multiplies for independent ones; the complement. Learn: to compute a probability by counting equally likely cases or by its complement, and check it by simulation. Shown: 3,000 rolls with the running share of sixes settling near 1/6; the 6×6 grid of two dice where "or" and "and" light up; "at least one six with two dice" where adding counts (6, 6) twice and the complement gives 1 − 25/36 = 11/36 ≈ 0.306, 11 lit pairs; the birthday question answered by the complement, 0.476 at 22 people and 0.507 at 23.
2. **How to tackle an interview question** (~5 min). Covers: the method (restate, guess, extreme case, draw, symmetry, small cases or work backwards, check). Learn: a routine that works on unseen puzzles. Shown: the broken stick solved move by move, the unit square with the two triangles filling a quarter, 800 random sticks landing near 0.25; Alice and Bob's dice duel solved with the restart equation a = 1/6 + (25/36)a, giving 6/11.
3. **Counting** (~5 min). Covers: permutations, combinations, stars and bars. Learn: to pick the right count by asking whether order matters and whether items are identical. Shown: arrangements drawn then grouped to show why n!/(n−k)! becomes a binomial coefficient after dividing by k!; stars and bars as dots and dividers; the full house built in steps 13 × 4 × 12 × 6 = 3,744 of 2,598,960 hands; a small case listed in full to check a formula.
4. **Conditional probability and Bayes** (~5 min). Covers: conditioning as shrinking the world; Bayes' rule, prior to posterior. Learn: to update a belief with evidence, and to reason in counts. Shown: 10,000 people as dots, the 1-in-100 sick ones and the 99%-accurate test splitting them, positives regrouped to show a 50% chance of being sick; the formula read off the picture.
5. **Expected value** (~4 min). Covers: the long-run average, outcome times probability; expected profit and fair games. Learn: to price a simple game. Shown: a die's payouts weighted into 3.5 as a balance point on a number line; a running average of many plays settling while single plays jump; a game with a stake shown fair at zero expected profit.
6. **Variance** (~5 min). Covers: spread around the mean, E[X²] − E[X]², adding independent variances, scaling. Learn: why two games with the same value feel different, and how spread grows with sums. Shown: two games with equal mean and different spread as histograms; squared distances drawn as squares; 100 dice summed many times, bell centred at 350 with standard deviation ≈ 17.08 = √(100 × 35/12).
7. **Indicators and linearity** (~5 min). Covers: indicator variables, linearity of expectation without independence. Learn: to split a hard count into yes/no pieces. Shown: the hat problem with each person's match as a 1/n light, summing to 1 for any n, simulated for 3 and 50 hats; the coupon collector as six waiting stages, 6/6 + 6/5 + … + 6/1 = 14.7 rolls.
8. **Common distributions** (~6 min). Covers: binomial, geometric, Poisson, normal, and where each appears. Learn: to name the distribution from the story, then use its mean and variance. Shown: each distribution built from its story (coin tries, waiting for a six, rare events in time slices becoming Poisson, sums becoming normal) with its mean and variance derived for binomial (np, np(1−p)) and geometric (1/p); the 68–95–99.7 bands on the normal.
9. **Conditional expectation and Markov chains** (~6 min). Covers: first-step analysis, Markov chains, the matrix form, gambler's ruin. Learn: to write one equation per state and solve. Shown: the "two heads in a row" chain as states with arrows, its equations solved to 6 flips, compared with HT (4) and HHH (14), with a simulation agreeing; gambler's ruin from £3 to £10 as a walk, win chance 3/10 and 21 expected bets.
10. **Price a dice game** (project, ~4 min). Goal: a fair price for one die with one optional reroll. Method: work backwards from the last roll, compare the first roll with 3.5. Result: reroll 1–3, keep 4–6, price £4.25, standard deviation ≈ £1.53 (less than a plain die), £14/3 ≈ £4.67 with two rerolls; the simulation's running mean settling on 4.25. Meaning: how to state a price and its swing in an interview.

### Part 2 · Maths refresher and statistics

11. **Optimisation refresher** (~6 min). Covers: derivatives as slope, Taylor approximations, maxima, Lagrange multipliers. Learn: to find an optimum with and without a constraint. Shown: eʰ approximated by 1, then 1 + h, then 1 + h + h²/2 as curves hugging it; a maximum as zero slope with negative curvature; contour lines meeting a constraint where the gradients are parallel; the two-asset minimum-variance weight derived and shown as the bottom of the variance curve.
12. **Linear algebra refresher** (~6 min). Covers: least squares as projection, collinearity, the covariance matrix, principal components. Learn: what (XᵀX)⁻¹Xᵀy does geometrically, and what PCA finds in returns. Shown: y projected onto the plane of the columns with the residual perpendicular; two nearly parallel columns making the fit unstable; a returns cloud with its covariance ellipse, eigenvectors as axes, the first one the market.
13. **Law of large numbers and central limit theorem** (~6 min). Covers: averages settling (σ/√n), sums becoming normal, continuity correction, skewness fading, no CLT without finite variance. Learn: how sure an average is, and when the normal approximation is safe. Shown: running averages narrowing like 1/√n; histograms of sums of a skewed variable turning into a bell; the continuity correction as half a bar; a Cauchy average that never settles.
14. **Estimation and maximum likelihood** (~6 min). Covers: bias and standard error, the likelihood, p̂ = k/n and its SE, comparing models. Learn: to fit a parameter and say how sure you are. Shown: estimator spreads as dartboards (biased vs noisy); the likelihood curve for k heads in n flips peaking at k/n and narrowing like 1/√n as n grows; a normal and a fat-tailed fit to returns compared by log-likelihood.
15. **Hypothesis tests and multiple testing** (~6 min). Covers: the t-statistic and p-value, power, false winners from many tests, Bonferroni and Benjamini-Hochberg. Learn: to judge a backtest's significance and the price of trying many ideas. Shown: the null distribution with the observed t in its tail; power growing with years until a Sharpe of 1 reaches 80% at about 8 years; 20 random strategies where one "wins"; 1 − (1 − α)ᵐ climbing with m; the corrected thresholds.
16. **Regression** (~5 min). Covers: the line through a cloud, β̂ = ρσ_y/σ_x, R², standard errors, leverage, regression on the market. Learn: to read a regression and split a return into beta, alpha and residual. Shown: the fitted line as the slope that minimises squared errors; one far point dragging the line; resampled lines showing the standard error; a coin's returns against the market split into beta part, alpha and residual.
17. **The bootstrap and the Sharpe ratio** (~5 min). Covers: the Sharpe ratio as an estimate, its standard error ≈ 1/√years, the bootstrap, block bootstrap. Learn: how sure a Sharpe ratio is, and how long a track record must be. Shown: resampling days with replacement into many Sharpe ratios and their spread; the interval shrinking with years until a Sharpe of 1 clears zero at about 4 years; blocks kept together for dependent returns.
18. **Is the edge real?** (project, ~5 min). Goal: judge "30 moving-average rules on Bitcoin, the best has Sharpe 1.11". Method: luck ceiling from strategies with no edge, Bonferroni, bootstrap interval, neighbours. Result: 1.11 sits below the 95% luck ceiling of 1.49 (1.28 for 10 tries, 1.17 for 5), Bonferroni p = 0.80, interval just above zero at 0.12. Meaning: not proven; what would change the verdict.

### Part 3 · Research in practice

19. **The research loop** (~5 min). Covers: question, hypothesis with a rejection rule, data, test, write-up; timing of signals; the multiple-testing price; data checks. Learn: the template every project follows. Shown: the loop as a cycle; a signal at bar t earning bar t+1's return, and the look-ahead version earning bar t's (too good to be true); the false-alarm curve with Bonferroni; a log entry for a "no effect" result.
20. **Returns and time series** (~6 min). Covers: why log returns, stationarity, Dickey-Fuller, autocorrelation bands, AR(1), volatility clustering. Learn: what is and is not predictable in returns. Shown: a price path and its returns, only the returns staying put; the ±1.96/√n band with most autocorrelations inside it; AR(1) autocorrelation φᵏ decaying; squared returns clustering where raw returns look random.
21. **Backtesting honestly** (~6 min). Covers: lagging the position, costs and break-even cost, in-sample and out-of-sample, walk-forward, best-of-N bias, leaks. Learn: to build a backtest that does not flatter you. Shown: the pnl formula with the lag highlighted, and the same strategy with and without the lag; gross vs net equity curves crossing as costs rise past c*; walk-forward windows sliding; the best of N random strategies against a permutation band.
22. **Are prediction markets calibrated?** (project, ~5 min). Goal: do events priced at 70% happen 70% of the time, on Polymarket a week before close. Method: calibration table, logit fit, Wald test, grouping by event. Result: rejected at 7 days (p = 0.0148 plain, 0.0020 grouped), events slightly underpriced, slope moving with clipping (1.08 to 1.27), nothing at 30 days, Brier 0.060 vs 0.148. Meaning: close to calibrated, says nothing about profit.
23. **A crypto signal, end to end** (project, ~5 min). Goal: one cross-sectional signal on large coins from idea to sized, costed result. Method: pre-registered hypothesis, training years, one test year, costs, bootstrap, volatility targeting. Result: one-day reversal rejected, 21-day momentum chosen, Sharpe 0.58 after 10 bp in 2025 with an interval from −0.76 to 2.44. Meaning: a worked process, not a strategy; its limits.

### Part 4 · Hedge-fund research skills

24. **Factors and beta** (~5 min). Covers: CAPM, beta as Cov/Var, alpha, neutralising a signal. Learn: to tell skill from market exposure. Shown: a strategy's returns against the market with beta as the slope; a long-the-market signal whose profit vanishes after subtracting βm; the trend signal's alpha of −16.4% a year at t = −0.79.
25. **Machine learning without overfitting** (~6 min). Covers: ridge and lasso, overlapping labels, purged walk-forward cross-validation, the baseline. Learn: to validate a model on returns without leaking the future. Shown: ridge shrinking weights and lasso zeroing some as λ grows; overlapping label windows leaking across shuffled folds; on pure noise, shuffled folds scoring 0.28 and purged walk-forward 0.07; out-of-sample R² at zero meaning no skill.
26. **Sizing and portfolio basics** (~6 min). Covers: Kelly, overbetting, volatility targeting, combining two signals, the fundamental law. Learn: how much to bet and how signals combine. Shown: growth rate against bet size peaking at f* = 2p − 1 and crossing zero near f ≈ 0.39 for p = 0.6; simulated wealth paths at half, full and double Kelly; volatility targeting steadying risk; two correlated signals counting as one; IR ≈ IC√N.
27. **Mock interviews** (~5 min). Covers: the five rounds and their clocks, what each reduces to. Learn: how a quant interview day runs and how to practise it. Shown: the day as a timeline (teasers 10 min, probability 15, statistics 15, coding 15, pitch 5); one question per round solved fast with its reduction (a fact, first-step equations, t ≈ SR√T, a pandas shift); the pitch structure.
28. **The research presentation** (project, ~5 min). Goal: turn a Part 3 project into a five-minute talk. Method: question, data, method, result with uncertainty, limits; the questions an interviewer asks. Result: the 20-day ETH trend rule's honest negative pitch (Sharpe 0.11 net vs 0.47 buy and hold, permutation p = 0.60) with the random-days band chart. Meaning: a straight negative result is a good pitch.

Total: about 150 minutes of video.

## Risks

- **Voice clips overflow their slots** on dense lines (numbers, formulas). Mitigation: the step fails and names the line; shorten it or hold it longer. Derivada's numbers: about 2.5 words per second.
- **4K renders are slow** (about 9 minutes a lesson in Derivada), the bottleneck. Mitigation: render silent at low quality while iterating (`-ql`), 4K only for the final take; renders of a part run in parallel.
- **The same voice on two channels** (Derivada and personal). Accepted by Marcos, who designed it.
- **A number drifts** between video and page. Mitigation: `test_scene.py` computes every spoken number from the page's inputs, and a page change that moves a number fails its scene test.
- **Quota or forced-private uploads.** Mitigation: the record file resumes; request the audit if uploads come back private-only.
