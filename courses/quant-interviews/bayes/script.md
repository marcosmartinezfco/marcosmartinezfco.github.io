# Conditional probability and Bayes

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "what is the chance I am sick, given a positive test?" by counting people out of ten thousand;
- read conditional probability and Bayes' rule off that count, naming the prior and the posterior;
- explain why a very accurate test can still give a coin flip, and what a second positive does.

**Concepts used.**
- Probability as a count divided by a count: TAUGHT IN STEP 3 (and step 1).
- Independent events: TAUGHT IN STEP 1 (used for the second positive).
- Conditional probability, "given", counting only inside the cases where the evidence holds: TAUGHT HERE (sections 2 and 3).
- Prior and posterior, and Bayes' rule: TAUGHT HERE (section 3), used in section 5.
- Sensitivity and specificity, in plain words (sick people who test positive, healthy people who test negative): TAUGHT HERE (section 1), without the technical names.
- Odds, sick to healthy, and a positive multiplying them: TAUGHT HERE (section 5).
- Percent and fractions: ASSUMED (school maths).

**Thread.**
1. The question: a ninety-nine percent accurate test, one person in a hundred sick, and a positive result: what is the chance of being sick? The tempting answer is ninety-nine percent; we hold it and count instead.
2. Intuition: ten thousand people as dots; keep only the positives, since that is what we know.
3. Derivation: the count is conditional probability, and the same count written with the prior is Bayes' rule.
4. Demonstration: a weaker test, to see what drives the answer; the formula agrees with the count.
5. Back to the question: the answer is one half, because the condition is rare; a second positive moves it to ninety-nine percent.
6. Recap: the page's summary.

## 1. The question

A medical test is ninety-nine percent accurate. One person in a hundred has the condition.
Accurate here means ninety-nine percent of sick people test positive, and ninety-nine percent of healthy people test negative.
You test positive. What is the chance that you are sick, given that positive result?
Your first guess is probably ninety-nine percent. Hold on to it, and let us count instead.

## 2. Intuition

Picture ten thousand people, one dot each, and count them like in step 3.
One in a hundred is sick. That is one hundred people, one column of the picture.
Test everyone. Ninety-nine of the hundred sick people test positive.
Among the nine thousand nine hundred healthy people, one percent also test positive. That is ninety-nine people.
Now you know you tested positive. Everyone who tested negative drops out of the picture.
Only the positives remain: ninety-nine sick, and ninety-nine healthy.

## 3. Derivation

Of the one hundred ninety-eight positives, ninety-nine are sick. That is ninety-nine over one hundred ninety-eight, exactly one half.
A positive result is a coin flip. The healthy group is ninety-nine times bigger, so its small share of mistakes matches the sick group's successes.
Now read the formula off the picture, with A meaning sick and B meaning a positive test.
Given B, we count only within the positives. That is a conditional probability.
The top is the true positives: the chance of being sick, times the chance of testing positive when sick. The bottom is all positives.
That is Bayes' rule. The prior is what you believed before the test: here, one in a hundred.
Bayes' rule multiplies the prior by how likely the evidence is if the story is true, and divides by how likely the evidence is overall.

## 4. Demonstration

To see what drives the answer, make the test weaker: ninety percent accurate for both groups.
Ninety of the hundred sick people test positive. Ten percent of the healthy, nine hundred ninety people, also test positive.
Regroup the positives. Only ninety of them are sick, out of one thousand eighty.
The formula agrees: ninety over one thousand eighty is one in twelve.
A test that sounds strong, on a rare condition, still gives mostly false alarms: rarity, not accuracy, drives the answer.

## 5. Back to the question

Back to the first test. Before the result, the chance of being sick is the prior: one in a hundred.
After one positive, the posterior is one half, not ninety-nine percent.
The accuracy alone is not enough. The answer also depends on how rare the condition is.
Now, what would a second independent positive do? Odds compare sick to healthy: here, one to ninety-nine.
A positive favours sick by ninety-nine to one, ninety-nine percent against one percent, and an independent test can use that same multiplier again.
One positive gives one to one, and two give ninety-nine to one: ninety-nine over a hundred, zero point nine nine.

## 6. Recap

Conditional probability means counting only within the cases where the evidence holds.
Bayes' rule turns a prior into a posterior, using how likely the evidence is.
A ninety-nine percent accurate test on a one in a hundred condition leaves a fifty percent chance.
Say it in counts out of ten thousand people.
The page has the test sliders, and the notebook has the exercises.
