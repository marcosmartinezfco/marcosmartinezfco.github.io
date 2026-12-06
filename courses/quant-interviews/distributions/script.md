# Common distributions

**Learning targets.** After this video you can:
- say which of the four distributions a story describes: wait, count of successes, events in time, or a sum of many pieces;
- derive the mean wait for a first success, one over p, with the restart equation, and the mean and variance of a binomial and a Poisson;
- use the 68, 95 and 99.7 percent bands of the normal, and answer "how many rolls until a six" and its follow-ups.

**Concepts used.**
- Expected value, the average of a game: TAUGHT IN STEP 5 (expected-value).
- Variance, and that variances of independent pieces add: TAUGHT IN STEP 6 (variance).
- A try as a one or a zero whose mean is its chance: TAUGHT IN STEP 7 (indicators).
- Independence, and the chance of a complement: TAUGHT IN STEP 1 (probability).
- Binomial coefficient, the number of ways to pick k of n: TAUGHT IN STEP 3 (counting).
- Geometric, binomial, Poisson and normal shapes: TAUGHT HERE.
- Restart equation: TAUGHT IN STEP 2, applied here.
- Variance of a geometric wait, one minus p over p squared: TAUGHT HERE as a stated result; the notebook checks it by simulation.
- The bell curve as the shape of a sum: TAUGHT HERE as a picture; the proof is a later lesson and is not used.
- The number e, powers and fractions: ASSUMED (school maths).

**Thread.** The opening question is the wait for a six.
1. The question: a wait with no fixed length needs a shape; we will build it and meet three more shapes for follow-ups.
2. Intuition: the wait is geometric; each other story, a count of successes, events in time, a sum, has its own shape.
3. Derivation: the geometric mean first, since it answers the question; then each follow-up shape in turn, binomial, Poisson, normal.
4. Demonstration: simulate the waits and see the mean settle at one over p; then, with an explicit bridge, check the other two shapes on page examples (a flip count and a silent minute).
5. Back to the question: the question returns to the screen; plug in p equal to one sixth, then two sixes (add waits), then change the story to pick another shape.
6. Recap: one line per shape.

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. The question

You roll a die until a six appears. How many rolls do you expect to make?
Some games end on the first roll. Others drag on for twenty.
The wait has no fixed length, so to find its average we need its shape.
We will build it, then meet three more shapes that interviewers use for follow-ups.

## 2. Intuition

Geometric counts the wait. Roll a die until the first six, and count the rolls.
Finishing on the first roll is likeliest, but the bars thin out slowly, so long waits do happen.
A follow-up may count successes instead. Flip a coin ten times, and count the heads. That is binomial.
Poisson counts events arriving over time, like trades in a minute.
Normal is the bell curve. It appears when many small pieces are added up.
Name the story, and the shape follows. Next, we work out what each shape gives us.

## 3. Derivation

Geometric first, because it is our question. With chance p, you finish on the first try.
Otherwise you spent one try and start over, as with Alice and Bob in step 2. So E equals one plus one minus p, times E.
Solve it. p times E equals one, so the mean wait is one over p.
A follow-up counts successes in n tries, so the binomial is next.
Each try is a one if it succeeds, and a zero if it fails. Its mean is p, and its variance is p times one minus p.
Tries are independent, so means add and variances add. Mean n p, variance n p times one minus p.
A follow-up may ask about events in time, which are a binomial with many tiny slices.
Cut a minute into n slices, each with chance lambda over n.
The mean n times lambda over n stays lambda, and so does the variance. The shape is Poisson.
Last comes the bell. Add many independent pieces, and the total looks like a bell curve.
Within one standard deviation of the mean sit sixty-eight percent of values.
Within two, ninety-five percent. Within three, ninety-nine point seven percent.

## 4. Demonstration

Let us test the geometric wait. Roll a die until a six, and record the number of rolls.
Here are two hundred waits. Many are short, but a few are long.
Now five thousand waits. The pile settles into the geometric shape.
The average wait lands close to six, just as one over p says.
The variance is one minus p over p squared, which is thirty, so the standard deviation is about five point five.
The geometric checks out. Now the other two shapes, one number each.
Ten fair flips give exactly five heads with chance two hundred fifty-two over one thousand twenty-four.
That is about zero point two four six.
Say trades arrive at four a minute. A minute stays silent with chance e to the minus four, about zero point zero one eight three.

## 5. Back to the question

The wait for a six is geometric, with p equal to one sixth.
Its mean is one over p, which is six rolls, and the restart equation says why.
Rolls until two sixes? Add two independent waits: six plus six, twelve.
Change the story and the shape changes. At least two sixes in ten rolls is binomial: about zero point five one five five.
At least one order in a minute, at three a minute, is Poisson: one minus e to the minus three, about zero point nine five zero two.

## 6. Recap

Geometric counts tries to the first success. Mean one over p, so six rolls for a six.
Binomial counts successes in n tries. Mean n p, variance n p times one minus p.
Poisson counts events at rate lambda. Its mean and variance are both lambda.
Normal is the bell curve, with sixty-eight, ninety-five and ninety-nine point seven percent within one, two and three standard deviations.
Name the distribution first; the formulas follow.
The page has the interactive distributions, and the notebook has the exercises.
