# Bayes' rule, odds and the base rate

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "three buys in a row, is it an up day?" by multiplying odds, and say it in one breath;
- write Bayes' rule, with the denominator from the law of total probability, and name the prior and the posterior;
- explain why a very accurate test on a rare condition is still a coin flip, and what a second positive does.

**Concepts used.**
- Probability as a count over a count: TAUGHT IN STEP 5 (probability).
- Trades independent given the day, so their chances multiply: STATED HERE in plain words (formally step 9).
- Conditional probability, "given", keeping only the cases where the evidence holds: TAUGHT IN STEP 7 (conditioning).
- Prior and posterior: TAUGHT HERE (section 2, on one buy).
- Bayes' rule and the law of total probability for its denominator: TAUGHT HERE (section 3).
- Odds, the likelihood ratio and the odds form: TAUGHT HERE (section 3).
- Updating one trade at a time, and conditional probabilities being probabilities: TAUGHT HERE (section 3).
- The base rate and the false positives, with the counts out of ten thousand: TAUGHT HERE (section 4).
- Fractions, percent, decimals: ASSUMED (school maths).

**Thread.**
1. The question: three buys in a row, is it an up day? The tempting answer, sixty percent, has the conditional the wrong way round, so we need to reverse it.
2. Intuition: one buy, counted on a thousand days, gives a new belief; a second buy starts from it.
3. Derivation: the count is Bayes' rule; its denominator is total probability; the same update as odds is a single multiplication, which answers the question in one line.
4. Demonstration: the same machine on a rare condition, to see why a good test leaves a rare thing rare.
5. Back to the question: the answer, said aloud, and why sixty percent was the wrong way round.
6. Recap: the page's summary.

## 1. The question

A stock is on an up day or a down day, equally likely.
You see three buys in a row. What is the chance it is an up day?
On an up day each trade is a buy with probability sixty percent. On a down day, forty percent.
Given the day, one trade tells you nothing about the next, like separate flips of a biased coin. So, given the day, their chances multiply.
The tempting answer, sixty percent, is the chance of a buy given an up day. We want the up day given the buys.
So we must reverse the conditional. The tool is Bayes' rule, and the fast way to say it is odds.

## 2. Intuition

Start with just one buy. Picture a thousand days, five hundred up and five hundred down, equally likely.
On sixty percent of up days the trade is a buy: three hundred of the five hundred. On forty percent of down days: two hundred.
We saw a buy, so keep only the days with a buy, as in step seven.
Five hundred days show a buy, and three hundred of them are up days: three fifths. It equals sixty percent only because the prior is even; the second buy breaks that.
Before the trade our belief in an up day was one half: the prior. After it, three fifths: the posterior.
A second buy starts there. Three fifths times point six is point three six; two fifths times point four is point one six.
Keep the days with two buys: thirty-six over thirty-six plus sixteen is nine thirteenths. Each trade, the old posterior is the new prior.

## 3. Derivation

Write that count as a formula: up given a buy is a buy given up, times the prior, over the chance of a buy.
That is Bayes' rule. It turns how likely a buy is on an up day into how likely an up day is after a buy.
The bottom is the law of total probability: add the ways a buy can happen.
Point six times a half, plus point four times a half, is one half.
So the top, point three, over one half is three fifths: the same as the count.
Multiplying fractions every trade is slow, so here is the speakable version: odds, up to down. Before any trade they are one to one.
After one buy the odds are three hundred to two hundred, which is three to two: the up odds times sixty over forty.
That ratio is the likelihood ratio: how much likelier a buy is on an up day than on a down day. Posterior odds equal prior odds times the likelihood ratio.
So every buy multiplies the odds by three halves, and every sell by two thirds.
Three buys: one to one, times three halves three times, is twenty-seven to eight. As a probability, twenty-seven over thirty-five; and a fourth buy gives eighty-one over ninety-seven.
Check directly: point six cubed is point two one six, point four cubed is point zero six four; point two one six over their sum is about point seven seven one four.
Reusing a posterior as the next prior is legal: conditional probabilities are probabilities, so Bayes' rule holds with earlier evidence kept right of the bar.
Only the net buys matter: buy, buy, sell multiplies by three halves twice and two thirds once, so three fifths again, in any order.

## 4. Demonstration

Now the same machine on a rare condition.
A test catches ninety-nine percent of the sick and clears ninety-nine percent of the healthy. One person in a hundred is sick.
Take ten thousand people: a hundred sick and nine thousand nine hundred healthy.
Ninety-nine of the sick test positive, and one percent of the healthy, also ninety-nine.
So after a positive, ninety-nine people are sick and ninety-nine are healthy: one half. A ninety-nine percent test, and a coin flip.
In odds: the prior is one to ninety-nine, the likelihood ratio is ninety-nine percent over one percent, ninety-nine, and the product is one to one.
With a ninety percent test, catching and clearing ninety percent: ninety sick positives, against ten percent of nine thousand nine hundred, nine hundred ninety healthy ones. One twelfth.
In odds, the ratio is ninety over ten, nine: one to ninety-nine, times nine, is one to eleven, so one twelfth.
Back to the ninety-nine percent test: a second positive, independent of the first given whether the person is sick, multiplies one to one by ninety-nine again, so ninety-nine to one, which is ninety-nine over a hundred.
The page has this as a demo with sliders. Make the condition rarer, and the false positives take over.

## 5. Back to the question

So for three buys: odds one to one, times three halves, three times. Twenty-seven to eight, so twenty-seven over twenty-seven plus eight, about seventy-seven percent.
And it is not sixty percent: that was the chance of a buy on an up day, the conditional the wrong way round.

## 6. Recap

Bayes' rule reverses a conditional, and the law of total probability gives the denominator.
In odds, posterior equals prior times likelihood ratio: three buys at sixty-forty give twenty-seven to eight, so twenty-seven thirty-fifths.
A rare thing stays rare after a good test: ninety-nine percent accurate on one in a hundred is a coin flip.
Say it by counting the people out of ten thousand.
The page also has predicting the next trade, marbles in a bag and a coin from a bag.
The chapter drill rebuilds this lesson in code, then times you on new problems.
