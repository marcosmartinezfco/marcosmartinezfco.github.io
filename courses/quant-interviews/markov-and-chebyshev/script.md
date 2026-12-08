# A guarantee with no distribution: Markov and Chebyshev

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- prove Markov's inequality in one line, from an indicator, and use it when you know only an average of a quantity that is never negative;
- get Chebyshev's inequality from Markov, and use it when you know an average and a standard deviation, whatever the shape;
- say how tight both are (each is reached by some distribution) and how loose they are for a nice shape, so you know when a guarantee is the right answer.

**Concepts used.**
- Average, linearity, an indicator is one when its event happens and zero otherwise and its average is its chance: TAUGHT IN STEP 14 (indicators).
- Independent rolls, chances multiply: TAUGHT IN STEP 9 (conditioning-traps).
- The binomial, the count of even rolls in a hundred: TAUGHT IN STEP 11 (binomial).
- The normal's bands, outside two standard deviations is zero point zero four five five: TAUGHT IN STEP 19 (normal-distribution).
- Variance as the average squared distance from the average, the standard deviation, the chip game's average fifty and standard deviation twenty-five, and its exact chance of ending behind, zero point zero one seven six: TAUGHT IN STEP 20 (variance). That video left reading a chance off the standard deviation for chapter ten.
- Markov's inequality, Chebyshev's inequality, and what tight means for a bound: TAUGHT HERE.
- Squares, square roots, fractions: ASSUMED (school maths).

**Thread.** The opening question is "the chip game of step twenty, a hundred rolls: give a guaranteed upper bound on the chance of ending behind, without working out the distribution".
1. The question: the average and the standard deviation are known, the shape is not; what can they promise?
2. Detour, to answer that: a guarantee from an average alone, Markov's, seen on a fill time, because Chebyshev is built from it.
3. Its proof in one line with an indicator, checked on the fill time and a die.
4. Chebyshev: apply Markov to the squared distance from the average, then use it on the chip game, which answers the question.
5. Detour, to see how good the answer is: both bounds are reached by some distribution, yet far above the truth for the dice and for a normal.
6. Two interview problems of the kind where a guarantee is the right tool.
7. Back to the chips, said as in an interview, then a recap and what comes next.

## 1. The question

A hundred independent rolls of a fair die: an even roll wins three chips and an odd roll loses two. How likely is it to end behind, as a guaranteed upper bound?
Ending behind means a total below zero. From step twenty, the total has an average of fifty and a standard deviation of twenty-five.
But we do not know the shape of the total, and we will not work it out. What can an average and a spread alone promise?
To answer that, we first build a guarantee from an average alone, Markov's, and then Chebyshev's from it.

## 2. A guarantee from an average

Take a fill time that is never negative and averages two seconds. Could half of all fills take ten seconds or more?
If half did, those slow fills alone would add half of ten, five seconds, to the average. But the whole average is only two.
So the share of slow fills, times ten, is at most two: the share is at most two tenths, one fifth. The average caps how common a big value can be.
That is a special case. Here is the general proof, in one line.

## 3. Markov's inequality

Call the quantity X, never negative, and pick a positive level a. Plot X's value along the bottom: the diagonal is X itself. Compare it with a step: height a once X reaches a, and height zero before.
Where X is at least a, the step is at height a, and X is at or above it.
Where X is below a, the step is at zero, and X, never negative, is above it. So the step lies below X everywhere.
The step is a times an indicator: one when X reaches a, zero otherwise. Average both sides: a smaller quantity has a smaller average, and step thirteen's rule pulls a out.
The average of an indicator is its chance, so the left side is a times the chance of reaching a, and it is at most the average of X.
Divide by a: the chance that X is at least a is at most the average of X over a. That is Markov's inequality.
It needs only that X is never negative: no shape, no spread.
Check the fill time: two over ten is one fifth, so at least four fifths of fills finish within ten seconds.
A die shows how loose it can be. Its average is three and a half, so a six or more has chance at most three and a half over six, seven twelfths.
The truth is one sixth. Markov is safe, and cheap, since it needs only the average.

## 4. Chebyshev's inequality

Now add the spread: call the average mu and the standard deviation sigma. A distance can be negative, so Markov needs something else: the squared distance.
Its average is the variance, sigma squared, by step twenty's definition.
Being k standard deviations or more from the average is the same event as the squared distance being at least k squared sigma squared.
Markov caps that chance at the average, sigma squared, over the level, k squared sigma squared. The sigmas cancel, leaving one over k squared.
That is Chebyshev's inequality. It counts both sides at once, above and below, and it holds whatever the shape.
Back to the chips. The average is fifty, and zero is fifty below, which is two standard deviations of twenty-five.
Ending behind is part of being two or more standard deviations away, so its chance is at most one over two squared: a quarter.
That answers the question: whatever the shape, at most a quarter. The standard deviation of twenty-five came from independent rolls, step twenty; nothing else was used.

## 5. How good is a quarter?

Can any argument beat a quarter for being two or more standard deviations away? Take a variable that is minus two, zero or two, with chances an eighth, three quarters, an eighth.
Its average is zero by symmetry. For its variance, two squared is four, and the value two or minus two has chance a quarter: four times a quarter is one.
It lands two or more away with chance an eighth plus an eighth: exactly a quarter. So for both sides together Chebyshev's quarter is reached, and no better guarantee exists.
Markov is reached too: put chance average over a on the level a, and the rest on zero. For the fill time, one fifth on ten seconds.
But the dice game is not that variable. Its exact chance of ending behind is zero point zero one seven six, from step twenty's binomial: fourteen times smaller than a quarter.
A normal is just as far from the bound. Outside two standard deviations is zero point zero four five five, against a quarter; outside three, zero point zero zero two seven against a ninth.
Outside four it is zero point zero zero zero zero six three against a sixteenth. Step nineteen's bands give the first two; this one is computed here.
So a bound that holds for every shape is safe, and loose for a nice one. Step thirty-seven uses the shape to get close to zero point zero one seven six.

## 6. When to reach for a guarantee

Use these when you are told only an average, or an average and a spread, and are asked for a guarantee. Two quick cases.
A variable has average ten and variance four: give a lower bound for a value between six and fourteen. That range is four either side: two standard deviations of two.
Chebyshev puts at most a quarter outside, so at least three quarters inside.
A never negative variable averages one: can a value of three or more have chance a half?
Markov caps it at one third. A half would need an average of at least a half times three, three halves. So no.

## 7. Back to the question

Back to the chips. Ending behind is two standard deviations below the average of fifty, so by Chebyshev the chance is at most a quarter, whatever the shape.
For fair independent dice the true figure is about one in fifty-seven. I would say the bound is a safe guarantee, and loose.
Markov: the chance of reaching a is at most the average over a, for a never negative quantity.
Chebyshev: the chance of being k standard deviations away is at most one over k squared, from Markov on the squared distance.
Both are reached by some distribution, Chebyshev with both sides counted, so they cannot be improved from those numbers alone, and they are loose for a nice shape.
The page has the interview problems. Step thirty-five is Jensen's inequality, and step thirty-six uses Chebyshev to prove that averages settle.
