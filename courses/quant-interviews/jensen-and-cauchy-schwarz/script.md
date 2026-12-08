# Jensen and Cauchy–Schwarz: which way does it go?

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- say which way the sample standard deviation misses sigma and why: the variance is unbiased, the square root is concave, so Jensen's inequality puts the average of s below sigma (two dice: one point three seven five against one point seven zero eight);
- state Jensen's inequality, draw it with a chord, prove it with a tangent line, and read the direction off for a reciprocal, a logarithm and an option payoff before computing;
- prove Cauchy–Schwarz from a quadratic that is never negative, and use it to rule out a covariance of seven, a correlation above one, and a mean absolute deviation above the standard deviation.

**Concepts used.**
- Average of a random number and of a function of it, and that the average of g of X is not g of the average, and the die's reciprocal, forty-nine over one hundred twenty against two sevenths, left without a reason: TAUGHT IN STEP 13 (expected-value).
- Variance, its shortcut (the average of the square minus the square of the average), and the gap for a square being the variance: TAUGHT IN STEP 20 (variance).
- Sample variance with n minus one, unbiased, and the promise that Jensen's inequality in chapter ten says which way the square root errs: TAUGHT IN STEP 22 (sample-moments).
- Covariance, correlation between minus one and one from the variance of a sum, and the standard deviation as the square root of the variance: TAUGHT IN STEP 24 (covariance-and-portfolios).
- The exchange-rate paradox (one over x is convex), the lognormal average e to the point zero two, and the name Jensen promised for chapter ten: TAUGHT IN STEP 27 (change-of-variables).
- Convex and concave, tangent line and its slope, the discriminant of a quadratic, the logarithm: ASSUMED (school maths).
- Jensen's inequality, Cauchy–Schwarz, the mean absolute deviation, volatility drag, an option payoff as a convex curve: TAUGHT HERE.

**Thread.** The opening question is "is the sample standard deviation unbiased for sigma, and which way is it off".
1. The question: it pays step 22's promise; the plan is a picture, a proof, two dice, then a second inequality for covariance questions.
2. Intuition: two payouts and a curve; for a bowl the chord lies above the curve, so the average of g beats g of the average; for a cap it flips.
3. Derivation: the same fact for every distribution, from a tangent line; then the square root is a cap, so the sample standard deviation runs low.
4. Demonstration: two dice give the shortfall exactly, normal data give its size, then direction checks (reciprocal, volatility drag, an option); then Cauchy–Schwarz, said to be a second tool, from a quadratic, with covariance and mean-deviation checks.
5. Back to the question: the answer, said as in an interview.
6. Recap, and where the practice is.

## 1. The question

The sample variance s squared, dividing by n minus one, is unbiased: on average it equals sigma squared. Is its square root s, the sample standard deviation, unbiased for sigma?
And if not, which way is it off? Step twenty-two said an unbiased variance does not make an unbiased standard deviation, and that Jensen's inequality, in chapter ten, says which way.
This is that promise, and the follow-up to the question prep sites report, why divide by n minus one. The answer is a picture, a short proof, and two dice.
Then a second inequality from the same chapter, Cauchy–Schwarz, for a different question: can this covariance, or this correlation, even exist?

## 2. Intuition

Take a payout X that is one or five, equally likely. Its average is three, halfway between. Plot a curve g: here a bowl, the square.
The average of g of X is the average of the two heights, one and twenty-five: thirteen. That is the midpoint of the chord joining them.
But g of the average is the curve's height at three: nine. The chord's midpoint sits above the curve, so thirteen beats nine.
This is no accident of the square. A bowl lies above each of its tangent lines, and then every chord lies above the curve.
So for a convex g, the average of g of X is at least g of the average of X. The gap for the square, thirteen minus nine, is four: the variance, as in step twenty.
Turn the bowl over into a cap, a concave curve. Now the chord lies below it, so the inequality flips: the average of g is at most g of the average.
The square root is a cap. That already points at an answer for s, but two points are not a proof for every random variable, so here is the proof.

## 3. Derivation

Let mu be the average of X, and draw the tangent line to g at mu. Its slope is g prime of mu.
A convex g lies above its tangent everywhere. So for every value X takes, g of X is at least g of mu, plus the slope times X minus mu.
That holds for every value, so it holds on average. Take the average of both sides.
On the right, g of mu and the slope are plain numbers, and X minus mu averages to zero, so that whole term disappears.
What is left: the average of g of X is at least g of mu, and mu is the average of X. That is Jensen's inequality.
Equality needs g to be straight on the values X takes, or X to be constant. For a concave g, every sign flips.
Now the question. The sample variance s squared averages sigma squared, and the square root is concave. So the average of s is at most the square root of the average of s squared, which is sigma.
So s runs low on average, strictly low unless s is constant. That is the answer; now see how big the shortfall is.

## 4. Demonstration

Take two fair dice, so n is two. One die has variance thirty-five over twelve, so sigma is about one point seven zero eight.
For two numbers, s squared is the squared difference over two, as step twenty-two used. So s is the absolute difference over root two.
Over the thirty-six pairs, the difference is zero for six, one for ten, two for eight, three for six, four for four and five for two. They add up to seventy.
Seventy over thirty-six is thirty-five over eighteen. Divide by root two: the average of s is thirty-five over eighteen root two, about one point three seven five.
Against sigma at one point seven zero eight, that is low, as Jensen said, although s squared averages thirty-five over twelve exactly.
For normal data, a standard formula gives the ratio of the average s to sigma: zero point nine four at n equal five, and zero point nine nine one at n equal thirty.
That is six percent short, then under one percent. Once n is a few dozen the error is small, so nobody corrects the standard deviation in practice.
Jensen is mostly a direction check: say which way an approximation errs before you compute it. Here are three to read off.
First, one over x is convex for positive X, so the average of one over X is at least one over the average. Step twenty-seven's exchange-rate paradox, now general.
Second, the exponential is convex. For R normal with mean zero and sigma twenty percent, the average of e to the R is e to the point zero two: one point zero two zero two.
That is above e to the average of R, which is e to the zero, one. Step twenty-seven said chapter ten would name this Jensen's inequality: here it is.
Third, the logarithm is concave: for a positive W, say a wealth, the average of log W is at most the log of the average of W.
Now three variants. First, step thirteen's die reciprocal: one, a half, a third, a quarter, a fifth and a sixth. Their average is forty-nine over one hundred twenty, about zero point four zero eight.
One over the average of the die, one over three and a half, is two sevenths, about zero point two eight six. The reciprocal's average is larger, as one over x is convex.
So a positive variable with average two cannot have a reciprocal averaging one third: one over two is a half, and the average must be at least that.
Second, volatility drag. Each year wealth is multiplied by one point five or by one half, equally likely, independently of other years. The average multiple is one, so the average wealth after ten years is one.
But the logarithm is concave. The average log multiple per year is a half of log one point five, plus a half of log one half.
Together that is a half of log of one point five times a half: a half log zero point seven five, minus zero point one four four.
So wealth typically shrinks. After ten years with five ups and five downs, it is zero point seven five to the fifth: zero point two three seven.
Each bar counts the paths with that many ups out of ten years; there are one thousand and twenty-four paths in all.
Only eleven over sixty-four of the paths end above the start: seven or more ups, since six ups is still below one.
One hundred twenty, forty-five, ten and one make one hundred seventy-six of the one thousand and twenty-four: eleven over sixty-four, about zero point one seven two. The average stays one because a few paths are very large.
Third, an option. A stock ends at eighty or one hundred twenty, equally likely, so it averages one hundred. A call struck at one hundred pays what the stock ends above one hundred, or nothing.
It pays zero or twenty, ten on average. Paying on the average price instead, one hundred, it would pay zero. The payoff is convex, so ten beats zero.
Change exactly one rule: the stock ends at ninety or one hundred ten. The call pays zero or ten, five on average, against zero. A narrower spread gives a smaller gap.
Now the second inequality, for a different question. Two variables have variances four and nine. Can their covariance be seven?
Start from something never negative. For every number t, the average of X minus t Y, squared, is at least zero.
Expand the square and average each term: the average of X squared, minus two t times the average of X Y, plus t squared times the average of Y squared.
That is a quadratic in t, and it is never negative, so its graph never dips below the axis. It touches the axis at most once.
So its discriminant, b squared minus four a c, is at most zero, where a is the average of Y squared, b is minus two times the average of X Y, and c is the average of X squared.
That gives four times the average of X Y, squared, minus four times the average of X squared times the average of Y squared, at most zero.
Rearranged: the average of X Y, squared, is at most the average of X squared times the average of Y squared. That is Cauchy–Schwarz.
Apply it to the centred variables, X minus its average and Y minus its average. The covariance squared is at most the variance of X times the variance of Y.
So the covariance is at most the product of the standard deviations in size, and the correlation lies between minus one and one.
Step twenty-four got this from the variance of a sum; this is the general form.
Now the question. The standard deviations are two and three, so the covariance is at most six in size. Seven would be a correlation of seven over six, above one: impossible.
A second use. Put the absolute value of X minus mu in place of X, and the number one in place of Y.
The left side becomes the average of the absolute value of X minus mu, the mean absolute deviation, squared.
The right side becomes the variance times one, since the square of an absolute value is the square. So the mean absolute deviation never exceeds the standard deviation.
For a die the mean absolute deviation is one point five against a standard deviation of one point seven zero eight.
So a trader who reports a mean absolute deviation from the average of two point one percent and a daily standard deviation of one point nine percent cannot be right.

## 5. Back to the question

Back to the question: is the sample standard deviation unbiased for sigma? No. The sample variance is unbiased, and the square root is concave.
So by Jensen, the average of the square root is below the square root of the average: on average, s underestimates sigma.
With two dice it is one point three seven five against one point seven zero eight. For normal data, six percent short at five observations and under one percent at thirty.

## 6. Recap

Jensen: for a convex g, the average of g of X is at least g of the average of X, and the reverse for a concave g. The proof is a tangent line.
Read the direction before computing: a reciprocal, volatility drag, a call worth at least its payoff at the average price.
Cauchy–Schwarz: the average of X Y, squared, is at most the average of X squared times the average of Y squared.
So the covariance is at most the product of the standard deviations, the correlation lies between minus one and one, and the mean absolute deviation is at most the standard deviation.
The page has no demo. The chapter drill rebuilds these numbers over all thirty-six pairs of dice and all one thousand and twenty-four wealth paths, and sets the timed problems.
