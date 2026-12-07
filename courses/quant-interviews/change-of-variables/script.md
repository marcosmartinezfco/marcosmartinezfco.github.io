# Change of variables: why the average price sits above the typical price

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "a log return is normal with mean zero and standard deviation twenty percent: what is the average price, the typical price, and the chance of a gain above thirty percent?" in one breath: one point zero two zero two, one, nine and a half percent;
- find the density of a function of a random number by the CDF method, and for a one-to-one map divide by the size of the slope; for two branches, add them;
- get the average of e to a normal by completing the square, with no density, and say why the average sits above the median;
- handle three follow-ups: the exchange-rate paradox, a square of a uniform, and the reciprocal of a uniform, whose average is infinite.

**Concepts used.**
- The CDF, the chance of "at most x": TAUGHT IN STEP 10 (random-variables); its use to find a density, shown for the square root of a uniform: TAUGHT IN STEP 16 (densities-and-uniform). Here it is the method for any function.
- A density as a curve whose area is a chance, and the density as the slope of the CDF: TAUGHT IN STEP 16.
- The average of a function of a variable (LOTUS), and that the average of g of X is not g of the average: TAUGHT IN STEP 13 (expected-value). Used here with an integral, as in STEP 19 (normal-distribution).
- The standard normal Z, its density phi, standardising, the normal table read through capital phi, the tail values sixteen percent and five percent at one and one point six four five deviations: TAUGHT IN STEP 19.
- The moment generating function of a standard normal, e to t squared over two: stated in STEP 21 (moments-and-tails, "derived in the book"); proved here by completing the square.
- The tail rule, the average of a never-negative number as the integral of its tail: TAUGHT IN STEP 23 (joint-distributions). The wait whose tail is one over n and whose average is infinite: TAUGHT IN STEP 17 (iid-symmetry).
- Jensen's inequality, by name: NOT taught before this video; it is named in STEP 22 (sample-moments) as a chapter ten topic. Here only the picture (a convex function lifts the average) and the name are said.
- Median as the middle value, the slope of the exponential and the logarithm, completing the square, the sign of a convex curve: ASSUMED (school maths).
- Change of variables, the density of a function of a variable, the lognormal price, the median passing through an increasing map, the two-branch rule, the reciprocal of a uniform: TAUGHT HERE.

**Thread.** The opening question is "a log return is normal with mean zero and standard deviation twenty percent: average price, typical price, chance of a gain above thirty percent?".
1. The question: the price is e to the return, so it needs the law of a function of a random number; the plan is a picture, a rule for the density, then the mean without it.
2. Intuition: the exponential carries the bell of returns onto prices; the middle goes to one, so the median is one; equal steps stretch on the right and squeeze on the left, so the price bell has a long right tail.
3. Derivation: the CDF method gives the density (thin slices of equal area); then the mean by completing the square, why it is above the median, and the chance of a gain from the table.
4. Demonstration: follow-ups that only change the map: the exchange-rate paradox, a square, and the reciprocal of a uniform (the page's drift problem is left to the page).
5. Back to the question: the three answers, said as in an interview.
6. Recap, and where the practice is.

## 1. The question

A stock's log return over a year is normal, with mean zero and standard deviation twenty percent.
What is the average price after a year, as a multiple of today's? And the typical price, the median?
And how likely is a gain of more than thirty percent: a price multiple S above one point three?
The same kind of question, lognormal prices, is reported by candidates for Citadel Securities on Glassdoor.
The log return, call it R, is the natural log of the price multiple, call it S, so S is e to the R.
That makes the price a function of a random number. Our plan: a picture, one rule for its density, then the mean without it.

## 2. Intuition

The return R is a bell centred on zero. Each return gives a price multiple S equal to e to the R.
A return of zero gives a price of one, so the middle of the bell lands on one.
The map keeps the order, so half the prices are below one: the median price is one.
But the map is uneven. A return of minus point two gives point eight two, a drop of point one eight.
A return of plus point two gives one point two two, a rise of point two two.
Equal steps of return become longer steps of price as you go up: the right side stretches, the left squeezes.
So the price bell leans right with a long tail, and the big prices should pull the average above the middle.

## 3. Derivation

For the exact shape, ask for the CDF, as in step sixteen's square root of U.
S is at most s exactly when R is at most log s, so that chance is an area under the return bell.
Now a thin slice of returns, of width d r. It becomes a slice of prices of width s times d r.
The reason: e to the r has slope e to the r, which is s.
Same area, but s times wider, so s times lower. The price density is the return density divided by s.
For any one-to-one map the rule is the same: the old density, times the size of d x over d y.
With sigma point two and phi the standard normal density, that is phi of log s over sigma, over sigma s.
Now the average. LOTUS lets us skip the price density: write the return as sigma times Z, with Z a standard normal, as in step nineteen.
Step thirteen's LOTUS: the average of e to sigma Z is the integral of e to sigma z, times phi of z.
Together the exponents are sigma z minus z squared over two. Complete the square.
That is sigma squared over two, minus z minus sigma, squared, over two.
Expand it to check: minus z minus sigma squared over two is minus z squared over two, plus sigma z, minus sigma squared over two; add sigma squared over two and it matches.
So the integrand is e to sigma squared over two, times a normal density centred at sigma. That density integrates to one.
So for any sigma, positive or negative, the average of e to sigma Z is e to sigma squared over two.
Step twenty-one stated this as the normal's generating function; now it is proved.
With sigma point two, that is e to point zero two: one point zero two zero two, two percent above the median.
Why above? Take X equal to minus one or plus one, equally likely: the average of g is the middle of the chord, above the curve at the average, zero.
For a convex g like the exponential it is larger, as step thirteen warned; chapter ten names that Jensen's inequality.
Last, the gain above thirty percent. S above one point three is R above log one point three, point two six two four.
That is point two six two four over point two: one point three one one eight standard deviations.
Step nineteen's values bracket it: capital phi of one is point eight four one three, so sixteen percent lie above one; and five percent lie above one point six four five.
The table, read at one point three one one eight, says point zero nine four eight: between the two, as it should be.

## 4. Demonstration

Follow-ups only change the map. First, exchange rates.
Let S be the dollar price of a euro; then one over S is the euro price of a dollar.
One over S is e to the minus R, and minus R is also normal with mean zero and standard deviation point two.
So one over S has the same law as S, and both averages are one point zero two zero two.
Both prices rise on average. Not a free lunch: each average is in a different currency, and one over x is convex.
Second, X uniform between minus one and one, and Y equal to X squared. This map is not one to one.
Y is below a quarter exactly when X is within a half of zero: chance one half.
The same for any y: X must lie within root y of zero, a stretch of length two root y out of two.
So the CDF of Y is root y, and the density is its slope, one over two root y.
The branch rule agrees: x equals plus or minus root y, each with density a half times one over two root y, added.
Third, U uniform on zero to one and Y equal to one over U. How likely is Y above ten, and what is its average?
Y is above y exactly when U is below one over y: chance one over y. So Y above ten has chance a tenth.
The density is the slope of one minus one over y: one over y squared, for y above one.
The average uses step twenty-three's tail rule: the tail is one up to one, since Y is at least one, then one over y.
So the average is one, plus the integral of one over y from one on.
That integral, up to some big number b, is log b, which grows without limit; so the average is infinite.
Yet Y is finite for sure. It is the shape of step seventeen's beat-the-first wait: chance one over n of lasting past n.

## 5. Back to the question

Back to the stock. The price is e to the return, and the return is normal with mean zero and standard deviation point two.
The median is e to zero: one. The average is e to sigma squared over two: one point zero two zero two.
It sits above the median because the exponential is convex. The typical price does not move; the average rises two percent.
A gain above thirty percent is a return above point two six two four, one point three one one eight deviations: nine point five percent.
Said aloud: the price is e to the return; median one; mean e to sigma squared over two.
Then the log turns thirty percent into a table lookup.

## 6. Recap

A function of a random number has the CDF of the event that it is at most y.
For a one-to-one map the density is the old one times the size of d x over d y. For two branches, add them.
If R is normal with mean mu and standard deviation sigma, then R is mu plus sigma Z, and S equals e to mu times e to sigma Z: median e to mu.
Its mean is e to mu, times e to sigma squared over two: e to mu plus sigma squared over two.
The mean comes from completing the square, with no density needed. Probabilities come from the CDF and the normal table.
S and one over S both average above one: convexity, not a free lunch.
One over a uniform has an infinite mean, so always check the tail integral.
The page has no demo. It has the dollar version, a drift that keeps the average flat, and the reciprocal; each is worked there.
Chapter eight's drill, section one, checks every number in code and sets an exercise on the exponential of a uniform.
Next step, sums, proves that independent normals add, the proof step nineteen promised.
