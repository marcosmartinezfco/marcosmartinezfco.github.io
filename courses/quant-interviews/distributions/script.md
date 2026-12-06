# Common distributions

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. The question

You roll a die until a six appears. How many rolls do you expect to make?
Some games end on the first roll. Others drag on for twenty.
To answer, you need the right shape of randomness.
Four shapes cover most interview questions. Let us meet them.

## 2. Intuition

Binomial counts successes. Flip a coin ten times, and count the heads.
Geometric counts the wait. Roll a die until the first six, and count the rolls.
Poisson counts events arriving over time, like trades in a minute.
Normal is the bell curve. It appears when many small pieces are added up.
Name the story, and the shape follows.

## 3. Derivation

Binomial first. Each of the n tries is a one if it succeeds, and a zero if it fails.
Each try has mean p, and variance p times one minus p.
Tries are independent, so means add and variances add. Mean n p, variance n p times one minus p.
Geometric next. With chance p, you finish on the first try.
Otherwise you spent one try and start over. So E equals one plus one minus p, times E.
Solve it. p times E equals one, so the mean wait is one over p.
Poisson is a binomial with many tiny slices. Cut a minute into n slices, each with chance lambda over n.
The mean n times lambda over n stays lambda, and so does the variance. The shape is Poisson.
Normal comes from adding many independent pieces. Add enough, and the total looks like a bell.
Within one standard deviation of the mean sit sixty-eight percent of values.
Within two, ninety-five percent. Within three, ninety-nine point seven percent.

## 4. Demonstration

Let us test the geometric wait. Roll a die until a six, and record the number of rolls.
Here are two hundred waits. Many are short, but a few are long.
Now five thousand waits. The pile settles into the geometric shape.
The average wait lands close to six, just as one over p says.
The variance is thirty, so the standard deviation is about five point five.
Two quick checks. Ten fair flips give exactly five heads with chance two hundred fifty-two over one thousand twenty-four.
That is about zero point two four six.
Trades arriving four a minute leave a minute silent with chance e to the minus four, about zero point zero one eight three.

## 5. Back to the question

The wait for a six is geometric, with p equal to one sixth.
Its mean is one over p, which is six rolls. Say the restart equation out loud.
Rolls until two sixes? Add two independent waits: six plus six, twelve.
At least two sixes in ten rolls is binomial: about zero point five one five five.
At least one order in a minute, at three a minute, is Poisson: one minus e to the minus three, about zero point nine five zero two.

## 6. Recap

Binomial counts successes in n tries. Mean n p, variance n p times one minus p.
Geometric counts tries to the first success. Mean one over p, so six rolls for a six.
Poisson counts events at rate lambda. Its mean and variance are both lambda.
Normal is the bell curve, with sixty-eight, ninety-five and ninety-nine point seven percent within one, two and three standard deviations.
Name the distribution first; the formulas follow.
The page has the interactive distributions, and the notebook has the exercises.
