# Random sums: Wald's identity and Eve's law

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- split the variance of anything you average over cases into the spread inside the cases plus the spread between the case averages (Eve's law), and use it for "a die decides how many steps";
- find the mean and variance of a sum with a random number of terms, when the count is independent of the terms: the mean is E[N] times mu, the variance E[N] sigma squared plus Var(N) mu squared;
- use Wald's identity when the count depends on the draws ("roll until a six, add everything"): the mean is the average count times the average draw, and say why it needs a stopping time.

**Concepts used.**
- Average of a sum is the sum of the averages; the tail sum: TAUGHT IN STEP 13 (expected-value).
- Indicators: TAUGHT IN STEP 14 (indicators).
- The wait for a first success of chance p lasts one over p on average: TAUGHT IN STEP 15 (waiting-times).
- The variance shortcut, independent variances add, scaling by a multiplies the variance by a squared, the variance of a die (35/12), a coin's p(1-p) and a Poisson's variance equal to its mean: TAUGHT IN STEP 20 (variance).
- The conditional expectation given a random variable, "given", Adam's law (the average of the case averages is the overall average): TAUGHT IN STEP 31 (conditional-expectation). Step 31 ended by promising "the variance of the die and coins game from this video"; section 5 pays it.
- Eve's law, a random sum's mean and variance, a stopping time, Wald's identity and its proof: TAUGHT HERE.
- Fractions, simplifying, square roots: ASSUMED (school maths).

**Thread.** The opening question is "a die decides how many steps of a random walk you take: where do you finish, and what is the expected squared distance?".
1. The question: a random count of steps; the plan is to split into cases, one per value of the die.
2. The average position: each case averages zero, so Adam's law gives zero; the squared distance is a variance question, which needs a law for variances.
3. Eve's law: derived from the shortcut and Adam's law, then applied to the walk: inside spread seven halves, between spread zero, so the answer seven halves.
4. Random sums: the walk hid the between part because every case averaged zero; a die that decides how many dice to add shows both parts, and gives the general formulas.
5. The coins game of step thirty-one: its variance, as promised.
6. An order desk: the same formulas with a Poisson count.
7. When the count depends on the draws: roll until a six; the formulas fail, a stopping time and Wald's identity take over, proved by indicators and the tail sum, checked by splitting.
8. Recap: which case you are in.

## 1. The question

Roll a die. Whatever it shows, take that many steps of a random walk, each step plus one or minus one with equal chance.
Where do you expect to finish? And what is the expected squared distance from the start?
Both answers are tricky because the number of steps is itself random. The way in is to split into cases, one for each value of the die.

## 2. The average position

Say the die shows n, so we take n steps. Each step is plus one or minus one with equal chance, so each step averages zero.
Averages add, so n steps average zero, for every n. Every case has average position zero.
Weight the cases by their chances, a sixth each: the average of the case averages is zero. That is Adam's law, from step thirty-one.
So we expect to finish at zero. The squared distance is a variance question, and variances do not simply average, so we need a law for them.

## 3. Eve's law

Call the final position X and the die Y. We want the variance of X. The plan: take the variance shortcut, and split it by cases.
Step twenty's shortcut: the variance of X is the average of X squared, minus the square of the average of X.
Fix the die, and use the shortcut inside that one case: the average of X squared is the case's variance plus the square of the case's average.
Now average over the cases. The average of X squared is the average of the case variances, plus the average of the squared case averages.
By Adam's law, the average of the case averages is the overall average. So subtracting the square of the overall average from the second part leaves the variance of the case averages.
That is Eve's law: the spread inside the cases, averaged, plus the spread between the case averages.
Back to the walk. Given n steps, the variance is n: each step has variance one, and independent steps add, as in step twenty.
So the inside spread averages one to six: seven halves. The case averages are all zero, so the between spread is zero.
The position averages zero, so its expected square is its variance: seven halves, three and a half. That answers both questions.

## 4. Random sums

The walk hid the second part, because every case had the same average. A die that decides how many dice to add shows both parts.
Let N be the die, the count of dice. Let S be the sum of those dice. One die has average mu, seven halves, and variance sigma squared, thirty-five over twelve.
The count is independent of the dice. So given N equals n, the sum has average n mu, the dot, and variance n sigma squared, the bar's spread, because independent dice add.
Adam's law: the average of S is the average of N times mu. That is seven halves times seven halves, forty-nine over four.
Eve's law, inside part: the average of n sigma squared over the cases is the average of N times sigma squared.
Between part: the variance of N mu. A constant times a variable multiplies its variance by the constant squared, so this is mu squared times the variance of N.
So the variance of S is the average of N times sigma squared, plus mu squared times the variance of N. With our numbers that is seven hundred thirty-five over sixteen.
The inside part is about ten point two, the between part about thirty-five point seven. Most of the spread comes from not knowing how many dice we roll.
Listing every way the total can come out gives the same forty-nine over four and seven hundred thirty-five over sixteen.
When mu is zero, as in the walk, the between part vanishes. When mu is large, it is the main term.

## 5. The coins game

Step thirty-one ended with a promise. Its game: a die decides how many fair coins you flip, and you count the heads. That step found the average, seven over four.
Now its variance. One coin's heads count is zero or one. Its average mu is one half, and its variance sigma squared is p times one minus p, one quarter, from step twenty.
So the average of N times sigma squared is seven halves times a quarter: seven eighths.
The between part is mu squared, a quarter, times the die's variance, thirty-five over twelve: thirty-five over forty-eight.
Seven eighths is forty-two over forty-eight, so the variance is seventy-seven over forty-eight, about one point six. Listing every outcome agrees.

## 6. An order desk

A desk gets a Poisson number of orders in an hour, average ten. Each order has average size five and standard deviation two, independent of the count.
The average total is the average count times the average size: ten times five, fifty.
For the variance we need two things. The size variance is two squared, four. A Poisson's variance equals its average, from step twenty, so the count variance is ten.
So the variance is ten times four, plus ten times twenty-five: two hundred ninety. The standard deviation is about seventeen.

## 7. When the count depends on the draws

Now change the rule. Roll a die until the first six, and add up every roll, the six included. What is the average total?
The count of rolls, N, depends on the rolls themselves, since a six ends the game. So N is not independent of the draws, and the formulas above do not apply.
But the rule never looks ahead: whether to stop after a roll uses only the rolls so far. A count like that is called a stopping time.
Wald's identity: call the total S N. If the draws are independent with the same average mu, and N is a stopping time with a finite average, the average of S N is the average count times mu.
The proof uses indicators, from step fourteen. Write X k for roll k. The total is the sum over k of X k times an indicator that the game reaches roll k.
The game reaches roll k only if rolls one to k minus one did not stop it. That is decided before roll k, so it is independent of roll k.
So the average of roll k times its indicator is mu times the chance of reaching roll k. Add over k: mu times the sum of those chances.
That sum of chances is the tail sum of step thirteen, and it equals the average count. So the average total is the average count times mu.
Apply it. Waiting for a six takes six rolls on average, the geometric wait of step fifteen, and a die averages seven halves. So the average total is twenty-one.
Check by splitting. On average five of the rolls are not the closing six, and each of those is equally likely one to five, so it averages three: fifteen.
Add the closing six: twenty-one again. A computer playing two hundred thousand games lands within a tenth of twenty-one.
Change exactly one rule: do not count the closing six. The answer drops by six, to fifteen, the split we just made.
A rule that peeks ahead, such as stopping just before the largest roll, is not a stopping time, and then Wald's identity fails.

## 8. Recap

Eve's law: the variance is the average spread inside the cases, plus the spread between the case averages.
A random count independent of the draws: the average is the average count times mu, and the variance is the average count times sigma squared, plus mu squared times the count's variance.
Wald's identity: when the count is a stopping time, the average total is the average count times mu. That is the average only, not the variance.
Always ask first: is the count independent of the draws, or does it depend on them? That decides which tool you use.
The page has the worked variants and the interview problems, and the chapter drill has the exercises.
