# Waiting times: the geometric, the coupon collector and the Poisson

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "how many rolls of a die until every face has shown?" by cutting the wait into stages and adding their average lengths;
- say why a wait for a first success of chance p lasts one over p on average, by the restart equation or the tail sum;
- price the same kinds of wait: the r-th success, fair from biased, ten toys; and read the chance of "no arrivals" from a Poisson, with the mean found by indicators.

**Concepts used.**
- A restarting game gives an equation for its average: TAUGHT IN STEP 1 (interview-method, the Alice and Bob dice game).
- Expected value as an average, linearity without independence (the average of a sum is the sum of the averages), the tail sum: TAUGHT IN STEP 13 (expected-value).
- Indicators, an expected count as a sum of chances (used for the mean of the slices): TAUGHT IN STEP 14 (indicators).
- The binomial, a count of independent yes or no tries: TAUGHT IN STEP 11 (binomial).
- The pairs shortcut for birthdays (no match is about e to the minus the mean number of pairs): TAUGHT IN STEP 5 (probability); the hat chance tending to one over e: TAUGHT IN STEP 6 (inclusion-exclusion).
- A fair coin from a biased one (heads then tails against tails then heads): restated in two lines here.
- Geometric series, e, the natural log, factorial, the limit of one minus x over n to the n: ASSUMED (school maths).
- The geometric mean one over p, stages, the coupon collector n times the harmonic sum, the r-th success, the Poisson and its paradigm: TAUGHT HERE.

**Thread.** The opening question is "how many rolls of a die until every face has shown?".
1. The question: the answer is more than six; the plan is to cut the wait into stages and add them.
2. Intuition: watch one run light the faces; each stage is a wait with a fixed chance, so we need the average length of such a wait.
3. Derivation: the restart equation and the tail sum give one over p; the stages then add by linearity to fourteen point seven; the r-th success follows.
4. Demonstration: a seeded simulation agrees; ten toys and fair-from-biased reuse the stage and geometric ideas; then a detour, from "how long" to "how many arrive": the Poisson with the merged desk, and the hat and birthday approximations.
5. Back to the question: the spoken answer, stage by stage.
6. Recap, and where the practice is.

## 1. The question

A question reported on prep sites for HRT: roll a fair die until every face has shown at least once. How many rolls, on average?
Six faces need at least six rolls, but repeats waste some, so the answer is bigger. How much bigger?
Our plan is to cut the wait into stages, one for each new face, and add the stages up.

## 2. Intuition

Here is one run. The six faces wait at the top, and each lights up the first time it shows.
Roll after roll, the lights come on. This run took fifteen rolls, and the last face was the slowest to arrive.
The first roll always lights a new face, so stage one has chance six over six and lasts exactly one roll.
With one face lit, five of the six faces are new, so each roll lights a new one with chance five over six.
With k faces lit, the chance of a new face is six minus k over six. It shrinks as the lights fill up.
Each stage repeats the same try until it succeeds, so to add the stages we first need the average length of such a wait.

## 3. Derivation

Take a try that succeeds with chance p, independently each time. Let E be the average number of tries until the first success.
With chance p, the first try succeeds and we stop after one try.
Otherwise, with chance one minus p, we have spent one try and are back where we began, as in the restarting game of step one.
So E is one, plus one minus p times E.
Move the E terms together: p times E equals one, so E is one over p.
For a six on a die, p is one sixth, so six rolls on average.
A second route uses step thirteen's tail sum.
Needing at least k tries means the first k minus one failed, which has chance one minus p to the k minus one.
Add those chances over every k, and the geometric series from school gives one over p again.
Now the stages. Each lasts one over its chance: six over six, six over five, six over four, six over three, six over two, six over one.
The total wait is these six stages one after another, and by step thirteen's linearity the average of a sum is the sum of the averages, dependent or not.
Add them: one, one point two, one point five, two, three and six make fourteen point seven, which is one hundred forty-seven over ten.
For n faces the same sum is n times one plus a half plus a third, and so on up to one over n.
That bracket is the harmonic sum, written H n, and the total grows like n times the natural log of n.
One more shape: waiting for the r-th success is r of these waits in a row, so by linearity its average is r over p.
Three sixes on a die: three waits of six rolls each, which is eighteen.

## 4. Demonstration

Algebra says fourteen point seven. Now play the game many times in a seeded simulation: the average lands at fourteen point seven.
Variant: ten toys in a cereal box. Ten times the same sum gives seven thousand three hundred eighty-one over two hundred fifty-two, about twenty-nine point two nine boxes.
That is twice the die's wait for under twice the coupons, because the last toy alone costs ten boxes.
Variant: a fair coin from one that lands heads with chance zero point seven.
Flip twice: heads then tails counts as heads, tails then heads as tails, and anything else starts over.
Heads then tails and tails then heads both have chance zero point seven times zero point three, so the pair is fair whenever it decides.
A pair decides with chance two times zero point seven times zero point three, which is zero point four two, and costs two flips.
Rounds are a geometric wait of one over zero point four two, at two flips each.
In general two over two p times one minus p is one over p times one minus p: here one hundred over twenty-one, about four point seven six.
So far we asked how long until something happens. The other waiting question is how many things happen in a fixed time.
Fills arrive at three per minute. Cut the minute into one thousand slices, so each slice holds a fill with chance zero point zero zero three.
The count of fills is then a binomial from step eleven: a thousand yes or no pieces.
By step fourteen's indicators, its average is a thousand times zero point zero zero three, which is three.
The chance of no fill is every slice missing: zero point nine nine seven to the thousand, about zero point zero four nine five six.
Cut finer and finer and that settles on e to the minus three, about zero point zero four nine eight. That limit is the Poisson distribution.
Its chance of k arrivals is e to the minus lambda times lambda to the k over k factorial, and its average is lambda, the n times p that every cut kept.
A second desk brings two fills per minute: about two thousandths more per slice, since both in one slice is negligible.
That makes zero point zero zero five a slice, and merged streams add their rates, giving Poisson five.
The paradigm: a count of many rare, weakly dependent events is about Poisson, with mean the sum of their chances.
Hats: the mean number of matches is one, so no match is about e to the minus one, zero point three six seven nine.
For five hats the exact chance is forty-four over a hundred twenty, zero point three six six seven.
Birthdays: twenty-three people make two hundred fifty-three pairs, so no match is about e to the minus two hundred fifty-three over three sixty-five, zero point five zero zero zero.
That is step five's pairs shortcut with a name: a match has chance about zero point five zero zero zero, against the exact zero point five zero seven three.
In an interview, find the mean with indicators, then read the chance off e to the minus the mean.

## 5. Back to the question

Back to the die. After k faces a new one comes with chance six minus k over six, so that stage lasts six over six minus k.
Six over six, six over five, down to six over one, added by linearity: fourteen point seven rolls, and the simulation agreed.

## 6. Recap

A wait for a first success of chance p lasts one over p on average, by the restart equation or by the tail sum.
The r-th success takes r over p, and the coupon collector adds the stage waits n over n minus k, giving n times the harmonic sum.
Fair from biased costs one over p times one minus p flips on average.
A count of many rare, weakly dependent events is about Poisson: find the mean by indicators, read the chance off e to the minus the mean.
The page has the variants and the interview problems; the chapter drill, expectation, simulates the waits and has the exercises and a timed set.
