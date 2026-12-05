## Context

This is Marcos's own study path to a quant trader or researcher role at a systematic hedge fund, published as he goes. It covers the core
concepts he needs: probability for interviews, statistics for research, and the habit of running
real research projects. It is separate from Derivada, a full course built to sell, and shares no
content with it.

The learner is an engineer who can code but whose maths is rusty. Marcos is preparing for these
interviews himself, so the voice is that of someone learning alongside the reader.

Every step follows the lesson format: a short video, the written explanation with demos, and a
notebook. Each part ends in a project. Research projects use real crypto data (OKX trades, order
books, funding) or prediction-market data (for example Polymarket prices and outcomes), with a small
public sample so readers can reproduce them.

Main readings, cited by chapter:
- Blitzstein & Hwang, *Introduction to Probability* 2e;
- Zhou, *A Practical Guide to Quantitative Finance Interviews* ("Green Book");
- Ruppert & Matteson, *Statistics and Data Analysis for Financial Engineering* 2e;
- James et al., *ISLP*;
- Tsay, *Analysis of Financial Time Series* 3e;
- Chan, *Quantitative Trading* 2e;
- López de Prado, *Advances in Financial Machine Learning* (selected);
- Strang, *Introduction to Linear Algebra* 6e, for matrices, eigenvalues and PCA.

## Roadmap

✓ marks steps that already exist. Each step lists what you learn, a typical question, the demo and
the notebook; the video follows the demo.

### Part 1 · Probability and calculus (Blitzstein ch. 1–7, Green Book ch. 4)

1. **Probability ✓**: what "one in six" means; the addition and multiplication rules.
2. **How to tackle an interview question**
   - Learn: a method for any puzzle: restate it, try small cases, look for symmetry, work backwards,
     estimate before calculating, sanity-check the answer, and think out loud.
   - Question: "A stick is broken in two random places. P(the three pieces make a triangle)?"
   - Demo: one puzzle solved step by step, each move of the method revealed in turn.
   - Notebook: check puzzle answers by simulation, the habit every later step reuses.
3. **Counting**
   - Learn: permutations, combinations, stars and bars.
   - Question: "How many 5-card hands are a full house?"
   - Demo: tokens sliding into slots, with the count updating.
   - Notebook: brute-force counts, checked against the formulas.
4. **Conditional probability and Bayes**
   - Learn: P(A|B), independence, updating a belief.
   - Question: "A 99%-accurate test, 1% sick, you test positive. P(sick)?"
   - Demo: a 1,000-dot population with filters.
   - Notebook: simulate the test and compare with Bayes' rule.
5. **Expected value ✓**: the weighted average and why it prices a bet.
6. **Variance ✓**: how far outcomes spread around the average.
7. **Indicators and linearity**
   - Learn: split a count into yes/no pieces and add their expectations.
   - Question: "100 hats are shuffled and handed back. Expected matches?"
   - Demo: shuffle the hats and watch the running average.
   - Notebook: matching and coupon-collector problems.
8. **Common distributions**
   - Learn: binomial, geometric, Poisson and normal, and where each appears.
   - Question: "Expected number of rolls to see a six?"
   - Demo: a picker with the shape and parameters on sliders.
   - Notebook: sample each one and fit the parameters.
9. **Conditional expectation and Markov chains**
   - Learn: first-step analysis, states and absorbing chains.
   - Question: "Expected coin flips until two heads in a row?"
   - Demo: a state diagram with a token walking it.
   - Notebook: solve chains by simulation and by algebra.
10. **Calculus for optimisation**
   - Learn: derivatives, gradients, Taylor approximations, and finding a maximum.
   - Question: "Approximate e^0.05 in your head" and "Which bet fraction maximises the log of wealth?"
   - Demo: a curve, its tangent line and its Taylor approximation, with a slider for the point.
   - Notebook: maximise functions by hand and with scipy.
11. **Project: price a dice game ✓**

### Part 2 · Linear algebra and statistics (Ruppert & Matteson, ISLP; Strang ch. 4, 6–7)

12. **Vectors, matrices and least squares**
    - Learn: matrix products, solving systems, and regression as a projection.
    - Question: "Write the least-squares solution in matrix form. When does it fail?"
    - Demo: a point projected onto a plane, the shortest distance lit up.
    - Notebook: least squares with numpy, checked against a library fit.
13. **Covariance, eigenvalues and PCA**
    - Learn: the covariance matrix, eigenvalues and eigenvectors, principal components.
    - Question: "What does the first principal component of stock returns usually represent?"
    - Demo: a cloud of points with its principal axes drawn on it.
    - Notebook: PCA of crypto returns, by hand with numpy.
14. **Lagrange multipliers and the minimum-variance portfolio**
    - Learn: optimising under a constraint.
    - Question: "Two assets with given volatilities and correlation. What weights minimise the variance?"
    - Demo: the variance curve as the weight moves, with the minimum marked.
    - Notebook: the minimum-variance portfolio by formula and by optimiser.
15. **Law of large numbers and central limit theorem**
    - Learn: why averages settle down and why they look normal.
    - Question: "Roll 100 dice. Roughly how likely is a sum above 380?"
    - Demo: a Galton board.
    - Notebook: the CLT applied to skewed distributions.
16. **Estimation and maximum likelihood**
    - Learn: estimators, bias, standard error, and the likelihood.
    - Question: "You saw 7 heads in 10 flips. Best estimate of p, and how sure are you?"
    - Demo: a likelihood curve that sharpens as data arrive.
    - Notebook: fit a distribution to real returns.
17. **Hypothesis tests and multiple testing**
    - Learn: p-values, power, and why testing many ideas finds false winners.
    - Question: "You tried 200 signals and the best has p = 0.01. Is it real?"
    - Demo: random strategies, with the "best" one lit up.
    - Notebook: data snooping on random walks.
18. **Regression**
    - Learn: least squares, R², inference, and robust standard errors.
    - Question: "If corr(X, Y) = 0.5, what is corr(X, X+Y)?"
    - Demo: drag points and refit the line.
    - Notebook: regress returns on a market factor.
19. **The bootstrap and the Sharpe ratio**
    - Learn: resampling, and the standard error of a Sharpe ratio.
    - Question: "A Sharpe of 1.5 over 2 years: skill or luck?"
    - Demo: bootstrap samples building a histogram.
    - Notebook: a confidence interval for a real strategy's Sharpe.
20. **Project: is the edge real?**
    - Goal: given a backtest, decide whether its edge survives honest testing.
    - Uses: steps 12–19.

### Part 3 · Research in practice (Chan, Tsay, López de Prado)

21. **The research loop**
    - Learn: question → hypothesis → data → test → write-up; keeping a research log.
    - Question: "Walk me through a research project you did."
    - Notebook: the template every project in this part follows.
22. **Getting market data**
    - Learn: crypto exchange APIs and prediction-market APIs; look-ahead and survivorship bias; storing data as parquet.
    - Notebook: download and clean a week of crypto trades and a set of resolved prediction markets.
23. **Returns and time series**
    - Learn: returns against prices, stationarity, autocorrelation, volatility clustering.
    - Question: "Returns have lag-1 autocorrelation −0.1. What does that suggest?"
    - Demo: an AR(1) series with a slider for its coefficient.
    - Notebook: autocorrelation of crypto returns at different frequencies.
24. **Backtesting honestly**
    - Learn: costs, out-of-sample tests, walk-forward, and overfitting.
    - Demo: the same idea before and after costs.
    - Notebook: a minimal backtester with costs.
25. **Project: are prediction markets calibrated?**
    - Goal: do events priced at 70% happen 70% of the time?
    - Uses: steps 4, 16, 17 and 22.
    - Notebook: calibration curves on resolved markets.
26. **Project: a crypto signal, end to end**
    - Goal: one simple signal (for example short-term reversal or funding rate), tested and sized honestly.
    - Uses: steps 19, 23 and 24.

### Part 4 · Hedge-fund research skills (ISLP, Green Book, interview practice)

27. **Factors and beta**
    - Learn: CAPM, beta, factor exposure, and neutralising a signal.
    - Question: "Your signal makes money. How do you know it isn't just market beta?"
    - Demo: a return split into beta and alpha.
    - Notebook: regress a crypto signal on the market and strip the beta out.
28. **Machine learning without overfitting**
    - Learn: ridge and lasso, cross-validation for time series, purging, leakage.
    - Question: "Why can't you use ordinary k-fold cross-validation on returns?"
    - Demo: train and test windows sliding over a series.
    - Notebook: a regularised model with walk-forward validation.
29. **Sizing and portfolio basics**
    - Learn: volatility targeting, Kelly as an upper bound, combining two signals.
    - Question: "A coin lands heads 60% of the time at even odds. What fraction do you bet?"
    - Demo: wealth paths for different bet fractions.
    - Notebook: volatility-targeted positions for the Part 3 signal.
30. **Mock interviews**
    - Learn: full timed rounds mixing brain teasers, probability, statistics, pandas coding and presenting a research project in five minutes.
    - Notebook: mock interview sets with worked answers.
31. **Project: the research presentation**
    - Goal: one Part 3 project, rewritten as a five-minute presentation with the questions an interviewer would ask.
    - Uses: steps 21–30.

## Schedule

About 26 weeks, with weekends plus a few weekday hours (15–20 hours a week).

- **Every day, from week 1:** 20 minutes of mental maths, plus one Green Book question solved with the method from step 2.
- **Weeks 1–9:** Part 1, probability and calculus.
- **Weeks 10–16:** Part 2, linear algebra and statistics.
- **Weeks 17–23:** Part 3, research; two projects finished and written up as posts.
- **Weeks 22–26:** Part 4 and mock interviews.

Videos are made one lesson at a time, as Marcos reaches it, with the agent and voice pipeline proven
on Derivada, so the course is published at the pace he learns.

## Decisions

- **Parts live in `course.yaml`** as `parts: [{ title, lessons: [ids] }]`, replacing the flat
  `lessons` list. Study order is parts in order, then lessons in order, so step numbers and
  previous and next links run across parts.
- **New steps start as drafts.** Each gets `lesson.yaml` (title, summary, kind, `status: draft`,
  `requires`) and a short `page.mdx` stub. Drafts show in dev and stay hidden in production, so each
  step goes live when it is written. The video slot shows the existing placeholder until a `youtube`
  id is added.
- **Draft posts hold outlines, not prose.** Each has headings and, under them, the questions only
  Marcos can answer (what happened, the numbers, the mistakes). The prose is written from his
  answers, never invented.
- **The `writing-voice` skill** lives in `.claude/skills/` so it travels with the repo. It sets the
  voice (first person, plain, specific, short paragraphs) and lists the AI-writing patterns to cut,
  and it refuses to make up experiences or numbers.

## Risks

- 31 steps is a lot of content. They go live one at a time, Part 1 first; any part can be trimmed
  without changing the structure.
