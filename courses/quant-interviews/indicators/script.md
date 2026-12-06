# Indicators and linearity

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- split a count into yes or no pieces, called indicators, and say that an indicator's expected value is the chance of its event;
- add the pieces' expected values to get the count's, even when the pieces depend on each other (linearity);
- answer the hats question, and cut a wait such as "all six faces of a die" into stages that add.

**Concepts used.**
- Expected value, the long-run average: TAUGHT IN STEP 5.
- Random shuffle, chance one in n: TAUGHT IN STEPS 1 and 3 (probability, counting).
- Dependent events, one outcome forcing another: TAUGHT IN STEP 4 (Bayes).
- Indicator, linearity of expectation: TAUGHT HERE.
- Waiting for an event of chance p takes one over p tries on average: stated here as a fact and said so, TAUGHT IN STEP 8 (distributions).

**Thread.** The opening question is "how many of a hundred people get their own hat, on average?".
1. The question: counting every shuffle is hopeless, so split the count into yes or no pieces.
2. Intuition: one light per person; the count is the lights on; each light is on with chance one in a hundred.
3. Derivation: a light is an indicator, its average is its chance, and averages of pieces add, even when pieces depend on each other; a hundred pieces of one hundredth make one.
4. Demonstration: because the pieces do depend on each other, test it by shuffling three hats and fifty hats; the average is one both times.
5. Back to the question: the hats answer is one; the same splitting turns the wait for all six faces of a die into stages that add.
6. Recap, and the notebook.

## 1. The question

One hundred people leave their hats at the door, and each takes one at random on the way out.
How many people, on average, get their own hat?
Counting every possible shuffle looks hopeless. There is a much simpler way.
Split the count into yes or no pieces.

## 2. Intuition

Give each person a light. It counts one if they got their own hat, and zero if not.
The number of matches is just the number of lights that are on.
Look at one light. Any hat is equally likely to go to any person.
So each light is on with chance one in a hundred. Its average is one hundredth.

## 3. Derivation

An indicator is one if the event happens, and zero if it does not.
Its average is one times the chance, plus zero times the rest. That is just the chance.
A count that is a sum of indicators has an average that is the sum of their averages.
This is linearity of expectation: in every shuffle the count is the lights added up, so averaging over shuffles you can average light by light.
It holds even when the pieces depend on each other. If ninety-nine people have their own hat, the last one must too.
Add one hundred lights, each one hundredth bright, and they make exactly one full light.
With n people, n times one over n is one, for every n.

## 4. Demonstration

Our pieces do depend on each other, so let us test it. Shuffle three hats five thousand times, and count the matches.
The count is zero, one or three, never two, because two matches force the third.
The average sits close to one.
Now fifty hats. A different shape, mostly zero, one or two matches. The average is still close to one.
The indicators never needed to know how the pieces depend on each other.

## 5. Back to the question

Back to the hundred hats: one match on average. Three hats or fifty would give the same.
Linearity works on waits too. How many rolls of a die until every face has shown? This is the coupon collector problem.
Split the wait into six stages, by how many different faces you have seen so far.
With k faces seen, from zero up to five, a roll shows a new face with chance six minus k over six.
Waiting for something of chance p takes one over p tries on average, as the next lesson shows. So that stage lasts six over six minus k.
That is one, one point two, one point five, two, three and six rolls.
Add the stages, because expectations add: fourteen point seven rolls on average.

## 6. Recap

An indicator is one or zero, and its average is the probability of its event.
Linearity: the expected value of a sum is the sum of the expected values, dependent or not.
Hats: the expected number of matches is one, whatever the number of hats.
Coupon collector: all six faces of a die take fourteen point seven rolls on average.
The page has the hats plot, and the notebook has the exercises.
