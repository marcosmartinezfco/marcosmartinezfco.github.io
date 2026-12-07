# Symmetry of iid draws: beat the first

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "draw independent continuous numbers and stop at the first one bigger than the first: how many draws on average?" with "infinite", and say why;
- use symmetry (no ties, so every ordering of the draws is equally likely) to find the chance that any one draw is the largest, with no integral;
- price the same kinds of question: the first draw largest and the second smallest, the expected number of records, and which of two draws comes first.

**Concepts used.**
- Counting arrangements, n factorial: TAUGHT IN STEP 4 (counting).
- Independent draws, chances multiply: TAUGHT IN STEP 9 (conditioning traps); a continuous draw hits any one exact value with chance zero: restated in one line here.
- Expected value as an average, linearity (the average of a sum is the sum of the averages), the tail sum for a whole-number count, derived there as the sum over k of the chance of being at least k: TAUGHT IN STEP 13 (expected-value).
- An indicator as a yes or no piece whose average is its chance, an expected count as a sum of chances: TAUGHT IN STEP 14 (indicators).
- The harmonic sum H n, one plus a half up to one over n, growing like the natural log: TAUGHT IN STEP 15 (waiting-times).
- Why the harmonic sum has no limit (grouping the terms), symmetry of iid continuous draws, the chance one over n, the wait to beat the first and its infinite average, records, largest before smallest: TAUGHT HERE.
- The uniform stopping value needing an integral, said as a remark: TAUGHT IN STEP 16 (densities-and-uniform).
- Adding up a long list of terms, fractions, the natural log: ASSUMED (school maths).

**Thread.** The opening question is "draw until you beat the first: how many draws on average?".
1. The question: the plan is to find the chance of still going after n draws, then add those chances.
2. Intuition: one run shows that we are still going after n draws exactly when the first draw is the tallest of n; that needs a chance, so first rule out ties and see, with three draws, that every arrangement is equally likely.
3. Derivation: counting arrangements gives one over n for any draw being the largest; so the wait exceeds n with chance one over n; the tail sum of step thirteen gives one plus the harmonic sum, which grouping shows has no limit.
4. Demonstration: a seeded simulation matches one over n; then the same symmetry prices three variants (first largest and second smallest, records, largest before smallest).
5. Back to the question: the spoken answer, and the link back to step sixteen's integral.
6. Recap, and where the practice is.

## 1. The question

A prep-site question: draw independent continuous numbers from one distribution, and stop at the first one bigger than the first draw.
The first draw counts as one draw. How many draws do you expect to make?
Our plan is to find the chance of still going after n draws, and then add those chances up.

## 2. Intuition

Here is one run. The first draw is the peach bar, and a dashed line marks its height.
Each new draw is another bar. We keep drawing while the bars stay below the line, and stop at the first bar above it.
This run took six draws. Another run might stop at the second draw, or at the fortieth.
Look at when we are still going after four draws: exactly when the first bar is the tallest of those four.
So everything rests on one chance: how likely is the first of n draws to be the largest? First, could two draws tie?
A continuous draw lands on any one exact value with chance zero, so ties never happen, and the draws always have a clear order.
Take three draws. Their order, from tallest to shortest, can be any of six arrangements, since three things can be arranged in six ways.
The draws are independent and come from one distribution, so renaming them changes nothing. No arrangement is favoured: each has chance one sixth.

## 3. Derivation

The same holds for n draws: all n factorial arrangements are equally likely. This is symmetry, and it is the whole trick.
Count the arrangements of three draws with the first one tallest: the other two can follow in either order, so two of the six.
Two over six is one third. By the same count, the second draw is tallest in two arrangements, and so is the third.
For n draws, every draw is equally likely to be the largest, and exactly one of them is, so each has chance one over n.
Now the wait. Call the number of draws T. We are still going after n draws exactly when the first is the largest of the n.
So the chance that T is bigger than n is one over n, for every n from one up.
Check: after one draw we are surely still going, chance one. After two draws, a half. After three, a third.
Step thirteen's tail sum says a whole-number count averages the sum of the chances of being at least k, for k from one.
T is at least k plus one exactly when we are still going after k draws. So T is at least one and at least two with chance one, at least three with chance a half, and so on.
So the average of T is one, plus one, plus a half, plus a third, and on forever: one plus the harmonic sum from step fifteen.
Does that sum settle down? Group the terms. A third plus a quarter is at least a quarter plus a quarter: a half.
The next four, a fifth up to an eighth, are each at least an eighth, so together at least a half.
Every block, twice as long as the last, adds at least a half, so the sum passes any number you name. It diverges, and the average of T is infinite.
Yet T is finite for sure, since one over n shrinks to zero. The rare, very long waits are what make the average infinite.
The sum grows slowly, like the natural log of n: up to a million terms it is only fourteen point three nine, so simulations stay small.

## 4. Demonstration

Let us play the game twenty thousand times in a seeded simulation, and count the runs still going after n draws.
The share still going after n draws sits on one over n: peach is the formula, lavender is the simulation.
Half the runs stop at the second draw, yet one run here took thousands of draws. The sample average never settles: more runs bring rarer, longer ones. A simulation never shows the infinity.
Symmetry prices other questions with no integral. Five draws: what is the chance the first is the largest and the second the smallest?
Any of the five is equally likely to be the largest, so the first is, with chance one fifth.
Given that, the other four are in the same situation, so the second is the smallest of them with chance one fourth.
Multiply: one fifth times one fourth is one twentieth. Listing all one hundred twenty orderings of five draws finds exactly six of them.
Next, records. A record is a draw bigger than every draw before it, and the first draw is always one. Here is a run of ten, with its records in peach.
Draw k is a record exactly when it is the largest of the first k draws, so by symmetry it has chance one over k.
A record is a yes or no indicator, as in step fourteen, so by linearity the expected number of records is the sum of those chances.
In ten draws that is one plus a half plus a third, up to a tenth: seven thousand three hundred eighty-one over two thousand five hundred twenty, about two point nine two nine.
So n draws hold H n records on average, the same harmonic sum again, and listing every ordering of seven draws gives exactly H seven.
One more: among n draws, does the largest come before the smallest? Mark the largest in peach and the smallest in lavender.
Swap the positions of those two draws. Every ordering with the largest first becomes one with the smallest first, and back, so the two cases are equally likely.
No ties, so one of them always happens, and each has chance one half. For six draws, listing finds three hundred sixty of seven hundred twenty.

## 5. Back to the question

Back to the question. We are still going after n draws exactly when the first draw is the largest of n, which symmetry says has chance one over n.
Add those chances: one over n, summed forever, diverges. So the wait is finite for sure, but its average is infinite, and that is the answer.
Step sixteen said the uniform stopping value takes an integral. This answer needed none, only symmetry.

## 6. Recap

Independent continuous draws from one distribution never tie, so every ordering is equally likely, and each draw is the largest of n with chance one over n.
Beating the first: T exceeds n with chance one over n, so T is finite for sure, but its average is infinite.
Draw k is a record with chance one over k, so n draws hold H n records on average, and questions about which comes first are answered by swapping positions.
The page has the variants and the interview problems; the chapter drill lists the orderings behind the wait, simulates the records, and has exercises and a timed set.
