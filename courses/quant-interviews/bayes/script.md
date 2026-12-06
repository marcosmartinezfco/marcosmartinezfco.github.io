# Conditional probability and Bayes

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. The question

A medical test is ninety-nine percent accurate. One person in a hundred has the condition.
You test positive. What is the chance that you are sick?
Your first guess is probably ninety-nine percent. Hold on to it, and let us count instead.
Accurate here means ninety-nine percent of sick people test positive, and ninety-nine percent of healthy people test negative.

## 2. Intuition

Picture ten thousand people, one dot each.
One in a hundred is sick. That is one hundred people, one column of the picture.
Test everyone. Ninety-nine of the hundred sick people test positive.
Among the nine thousand nine hundred healthy people, one percent also test positive. That is ninety-nine people.
Now you know you tested positive. Everyone who tested negative drops out of the picture.
Only the positives remain: ninety-nine sick, and ninety-nine healthy.

## 3. Derivation

Of the one hundred ninety-eight positives, ninety-nine are sick. That is ninety-nine over one hundred ninety-eight, exactly one half.
A positive result is a coin flip. The healthy group is ninety-nine times bigger, so its small share of mistakes matches the sick group's successes.
Now read the formula off the picture. Given a positive, we count only within the positives.
The top is the true positives: the chance of being sick, times the chance of testing positive when sick. The bottom is all positives.
That is Bayes' rule: the prior, times how likely the evidence is if the story is true, divided by how likely the evidence is overall.

## 4. Demonstration

Now make the test weaker: ninety percent accurate for both groups.
Ninety of the hundred sick people test positive. Ten percent of the healthy, nine hundred ninety people, also test positive.
Regroup the positives. Only ninety of them are sick, out of one thousand eighty.
The formula agrees: ninety over one thousand eighty is one in twelve.
A test that sounds strong, on a rare condition, still gives mostly false alarms.

## 5. Back to the question

Back to the first test. Before the result, the chance of being sick is the prior: one in a hundred.
After one positive, it is one half, not ninety-nine percent.
The accuracy alone is not enough. The answer also depends on how rare the condition is.
Say what a second independent positive would do. Each positive multiplies the odds by ninety-nine.
Starting from odds of one to ninety-nine, two positives reach ninety-nine to one: ninety-nine over a hundred, zero point nine nine.

## 6. Recap

Conditional probability means counting only within the cases where the evidence holds.
Bayes' rule turns a prior into a posterior, using how likely the evidence is.
A ninety-nine percent accurate test on a one in a hundred condition leaves a fifty percent chance.
Say it in counts out of ten thousand people.
The page has the test sliders, and the notebook has the exercises.
