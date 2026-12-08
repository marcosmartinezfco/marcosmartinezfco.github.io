# Averages settle, sums do not: the law of large numbers

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "does the count of heads, or the fraction of heads, get closer as you flip more" aloud: the count's spread grows like root n, the fraction's shrinks like one over root n, and later flips dilute an early gap but never cancel it;
- prove that an average of independent draws settles at the mean, from Chebyshev and the variance sigma squared over n, and use the one-over-root-n scale: four times the data halves the error, a hundred times gains a digit;
- say when the law fails (a distribution with no mean, the Cauchy) and size a sample, or a volatility estimate, with it.

**Concepts used.**
- The average of a sum is the sum of the averages: TAUGHT IN STEP 13 (expected-value). A seeded simulation whose average landed on the true average wait, with the reason left open: STEP 15 (waiting-times).
- Variance, the shortcut (average of the square minus square of the average), independent variances add, scaling by a multiplies the variance by a squared: TAUGHT IN STEP 20 (variance).
- Kurtosis three for the normal, and a moment of a tail like x to the minus a exists only below a: TAUGHT IN STEP 21 (moments-and-tails).
- The sample mean's standard deviation, sigma over root n: TAUGHT IN STEP 22 (sample-moments).
- The dart estimate of pi: TAUGHT IN STEP 16 (densities-and-uniform); that video promised that its error shrinks like one over root n, "as chapter ten shows". Section 4 pays it.
- A wait whose average is infinite, so its sample average never settles: TAUGHT IN STEP 17 (iid-symmetry). Section 5 contrasts it with a distribution that has no average at all.
- Chebyshev's inequality, as the chance of being k standard deviations away is at most one over k squared: TAUGHT IN STEP 34 (markov-and-chebyshev). That video promised that step thirty-six uses Chebyshev to prove that averages settle; section 3 pays it.
- The law of large numbers (weak form, proved), the strong form (named only), the scale, the Cauchy and why its average does not settle: TAUGHT HERE.
- Square roots, fractions, the areas of a square and a circle: ASSUMED (school maths).

**Thread.** The opening question is "flip a fair coin n times: does the count of heads get closer to n over two, and does the fraction get closer to one half".
1. The question: one simulated run shows the fraction settling and the count wandering; the plan is to measure the spread of each, prove the settling, size it, then find where it fails.
2. Count against fraction: variances from step twenty give the count a spread of root n over two and the fraction one over two root n; then the "tails is due" mistake: a streak is diluted, not cancelled.
3. The law: the same two facts for any independent draws, plus Chebyshev, prove that an average settles; the proof needs the spread, the law itself only a mean.
4. How fast: the error is sigma over root n, which sizes the dart estimate of pi, and gives a guaranteed number of flips.
5. Where it fails: a distribution with no mean, the Cauchy, whose average of any number of draws is as spread out as one draw.
6. One more use: how many days of returns pin a volatility down.
7. Back to the question, said as in an interview, then a recap.

## 1. The question

A fair coin is flipped n times, independently. As n grows, does the number of heads get closer to n over two?
And does the fraction of heads get closer to one half?
A question of this kind is reported on prep sites. We can answer it with step twenty's tools, plus one new law.
First, look. Here is one simulated run of ten thousand flips, shown from ten flips on, on a scale where each tick is ten times more.
On the left, the count of heads minus n over two. On the right, the fraction of heads.
The fraction settles onto one half. The gap in the count does not close: it wanders, and by the end it is bigger than at the start.
Step fifteen's seeded simulation landed on the average wait, fourteen point seven, without saying why it must. Our plan: measure the spread of each, prove the settling, say how fast, and find where it fails.

## 2. Count against fraction

Call one flip X: one for heads, zero for tails. Its average is one half.
Its square is the same number, so the square also averages one half, and the variance is one half minus one quarter: one quarter.
Call the count of heads in n flips S. Independent variances add, from step twenty, so S has variance n over four.
Its standard deviation is root n over two. At a hundred flips that is five. At ten thousand, fifty. At a million, five hundred.
The fraction is S divided by n. Dividing by n divides the standard deviation by n, from step twenty's scaling rule.
So the fraction has standard deviation root n over two, over n: one over two root n.
That is zero point zero five at a hundred flips, zero point zero zero five at ten thousand, and zero point zero zero zero five at a million.
A hundred times more flips makes the count's typical gap ten times bigger, and the fraction's gap ten times smaller.
So the count drifts further from n over two, while the fraction converges to one half. That already answers the question; the rest says why, and how far it goes.
A common mistake: after ten heads in a row, tails is due. But independent flips forget the past, so the next flip is heads with chance one half.
Later flips do not make up for the streak. They dilute it. Take the ten heads, then nine hundred ninety more flips.
Those average four hundred ninety-five heads, so a thousand flips hold five hundred five heads on average: a fraction of zero point five zero five.
The count is still five above n over two, on average. The fraction has not cancelled the streak, only divided it by a thousand.

## 3. The law of large numbers

That was coins. The same two facts hold for any independent draws from one distribution, with average mu and variance sigma squared.
Call the average of the first n draws X bar. Its average is mu: the average of a sum is the sum of the averages, then divided by n.
Its variance is sigma squared over n, from step twenty-two: the sum has variance n sigma squared, and dividing by n divides that by n squared.
Now step thirty-four's Chebyshev: the chance of being k standard deviations away is at most one over k squared.
Write the distance as epsilon, which is k standard deviations of X bar. Then one over k squared is the variance of X bar over epsilon squared.
So the chance that X bar is at least epsilon from mu is at most sigma squared over n epsilon squared.
Pick any epsilon, however small. As n grows, that bound goes to zero. This is the weak law of large numbers, and step thirty-four promised this use of Chebyshev.
In words: for large n, the average is within epsilon of mu with a chance as close to one as you like.
A stronger version, named here and not proved: with probability one the whole running average converges to mu.
The proof above used the variance. The law itself needs only a finite mean, which we do not prove here.
Notice what it says: something about the average. It says nothing about the sum, whose spread keeps growing, and nothing about the next draw.

## 4. How fast, and how many

The error of an average is of the order sigma over root n, its standard deviation from step twenty-two.
To halve the error, root n must double, so n must quadruple: four times the data. To gain one decimal digit, ten times smaller, root n grows ten times: a hundred times the data.
Step sixteen promised exactly this for its dart estimate of pi, saying chapter ten shows why the error shrinks like one over root n. Here is the reason.
Throw n darts at the unit square. The fraction landing inside the quarter circle estimates pi over four, so four times the fraction estimates pi.
Each dart is a yes or no with chance p, pi over four. A yes or no has variance p times one minus p, from step twenty, so the fraction has variance p times one minus p over n.
Four times the fraction has four times its standard deviation: four times the square root of the whole fraction, p times one minus p, over n.
At a million darts that is zero point zero zero one six four: the third decimal of pi is still shaky. Ten times the accuracy needs a hundred times the darts.
Now a sizing question. How many flips make the fraction of heads within zero point zero one of p, with chance at least ninety-five percent, whatever p is?
Chebyshev puts the chance of missing by more than epsilon at most at the variance of one flip over n epsilon squared. Allow a failure chance delta of zero point zero five.
A flip's variance is p times one minus p, which is at most one quarter, at p equal to one half. So n must be at least a quarter over epsilon squared delta.
That is zero point two five over zero point zero zero zero one times zero point zero five: fifty thousand flips.
It is safe for every p, and loose, as Chebyshev always is for a nice shape, since it used only the variance.

## 5. Where it fails

The law needs a finite mean. Take the Cauchy distribution, the ratio of two independent standard normals, with density one over pi times one plus x squared. This is stated, not derived.
Far out, its tail chance falls only like one over x. Step twenty-one: a moment of such a tail exists only below that power, here one.
So the mean does not exist.
Step seventeen met a wait with an infinite average. The Cauchy is worse: there is no average at all. Run the Cauchy's running average: it never settles.
Each time one huge draw lands, the whole average jumps. Later draws dilute it, but another huge draw eventually lands, so the average never settles.
Here is a stated fact; its proof uses tools this course skips. The average of n independent Cauchy draws is again exactly one Cauchy, whatever n is.
So averaging gains nothing. The chance of landing within one of zero is the area under the density from minus one to one.
The area under one over pi times one plus x squared is the arctangent over pi.
So that area is two over pi times the arctangent of one, and the arctangent of one is pi over four: one half, for one draw.
By that fact it is one half for the average of a hundred draws, and for every n. A seeded simulation agrees: about one half at one, ten and a thousand draws.
The central limit theorem of the next lesson fails for the Cauchy too: with no mean and no variance, there is nothing to standardise by.

## 6. A volatility estimate

Returns are independent, with average zero and a normal shape, and you estimate the daily variance, sigma squared, by the average of the squared returns. How many days make that average's relative error five percent?
The law of large numbers applies: each squared return averages sigma squared, so their average settles there.
For its spread we need the variance of one square: the average of the fourth power minus sigma to the fourth.
The normal's kurtosis is three, from step twenty-one, so the fourth power averages three sigma to the fourth. The variance of a square is two sigma to the fourth.
The average of n squares has variance two sigma to the fourth over n. Divide its standard deviation by sigma squared: the relative error is the square root of two over n.
For five percent, two over n is zero point zero zero two five, so n is eight hundred days.

## 7. Back to the question

Back to the coins. Does the count of heads get closer to n over two? No. Its standard deviation, root n over two, grows: five at a hundred flips, five hundred at a million.
Does the fraction get closer to one half? Yes. Its standard deviation, one over two root n, shrinks, so it converges to one half.
Later flips do not compensate for an early gap; they dilute it. And the law needs a mean: for the Cauchy, the average of n draws is as spread out as one.

## 8. Recap

The average of independent draws with a finite mean settles at the mean. The weak law is Chebyshev applied to X bar, whose variance is sigma squared over n.
The count's error grows like root n; the fraction's shrinks like one over root n. A streak is diluted, never cancelled, and the next flip forgets the past.
Halving an average's error costs four times the data, and one more digit costs a hundred times. Chebyshev's sample size, fifty thousand flips, is a safe guarantee, and a loose one.
With no mean, as for the Cauchy, the average is as spread out as one draw, and the law fails.
The page has the variants and the interview problems, and the chapter drill rebuilds every number here with seeded simulations. The next lesson asks what shape the gap around the average has.
