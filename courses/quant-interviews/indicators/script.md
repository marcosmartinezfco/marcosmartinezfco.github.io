# Indicators and linearity

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. The question

One hundred people leave their hats at the door, and each takes one at random on the way out.
How many people, on average, get their own hat?
Counting every possible shuffle looks hopeless. There is a much simpler way.
Split the count into yes or no pieces.

## 2. Intuition

Give each person a light. It is on if they got their own hat, and off if not.
The number of matches is just the number of lights that are on.
Look at one light. Any hat is equally likely to go to any person.
So each light is on with chance one in a hundred. Its average is one hundredth.

## 3. Derivation

An indicator is one if the event happens, and zero if it does not.
Its average is one times the chance, plus zero times the rest. That is just the chance.
A count that is a sum of indicators has an average that is the sum of their averages. This is linearity of expectation.
It holds even when the pieces depend on each other. If ninety-nine people have their own hat, the last one must too.
Add one hundred lights, each one hundredth bright, and they make exactly one full light.
With n people, n times one over n is one, for every n.

## 4. Demonstration

Let us check by shuffling. Three hats, five thousand times, counting the matches each time.
The count is zero, one or three, never two, because two matches force the third.
The average sits at one.
Now fifty hats. A different shape, mostly zero, one or two matches. The average is still one.
The indicators never needed to know how the pieces depend on each other.

## 5. Back to the question

Back to the hundred hats: one match on average. Three hats or fifty would give the same.
The same move solves other counts. How many rolls of a die until every face has shown?
Split the wait into six stages, by how many different faces you have seen so far.
With k faces seen, a roll is new with chance six minus k over six, so that stage lasts six over six minus k rolls.
That is six over six, six over five, six over four, six over three, six over two, six over one.
Add the stages: fourteen point seven rolls on average.

## 6. Recap

An indicator is one or zero, and its average is the probability of its event.
Linearity: the expected value of a sum is the sum of the expected values, dependent or not.
Hats: the expected number of matches is one, whatever the number of hats.
Coupon collector: all six faces of a die take fourteen point seven rolls on average.
The page has the hats plot, and the notebook has the exercises.
