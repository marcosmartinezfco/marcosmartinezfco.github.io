# Sample moments: why divide by n minus one

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "why divide by n minus one and not n" aloud: the sum of squares around the true mean splits into the sum around the sample mean plus n times the squared gap, and the gap has variance sigma squared over n;
- say that the one over n sample variance averages n minus one over n of the true variance, and compute both versions on a small data set;
- give the standard deviation of an average, sigma over root n, and say when not to subtract the mean at all.

**Concepts used.**
- Independent draws, chances multiply: TAUGHT IN STEP 9 (conditioning-traps); here "independent" means that rule.
- Average of a random number, linearity, the sample mean has the same average as one draw: TAUGHT IN STEP 13 (expected-value).
- Variance as the average squared distance from the mean, variance of a scaled number is the square of the scale times the variance, variances of independent draws add, the square-root law, and the shortcut variance equals average of the square minus square of the average (turned around here): TAUGHT IN STEP 20 (variance), used here, not re-derived.
- Sample mean, sample variance, bias, and the split of the sum of squares around the true mean: TAUGHT HERE (sections 2 and 3).
- The two-dice check, the worked data set and the daily-return examples: TAUGHT HERE (section 4).
- Squaring a sum of two terms, a sum of distances from the average being zero, the average minimising the sum of squares: ASSUMED (school maths).

**Thread.** The opening question is "why divide by n minus one and not n".
1. The question: it needs a word, bias, and a plan: split, average, check, then three uses.
2. Intuition: the sample mean is fitted to the draws, so squares around it come out smaller than squares around the true mean.
3. Derivation: the exact split, then the average of each piece: the total loss is one sigma squared, which is the answer.
4. Demonstration: four draws check the split, all thirty-six pairs of two dice check the averages, then the standard deviation of an average and the case where you should not subtract the mean.
5. Back to the question: the answer, said aloud.
6. Recap: the page's summary, and where the practice is.

## 1. The question

Why do we divide by n minus one, and not by n, when we estimate a variance from data?
Prep sites report it as why the one over n variance is biased. The answer is a short proof, and we will build it.
Biased means that, averaged over all possible data sets, the estimate misses the true variance, sigma squared. Here it lands too low.
So we need the sample mean, an exact split of the spread, and an average; then a data set, two dice, and two uses.

## 2. Intuition

Draw n independent numbers from a distribution with a true mean and a true variance. We never get to see either one.
Take four draws: two, minus one, four and seven. For the picture, suppose the true mean is two.
The sample mean is their average, three. It sits near the draws because it was computed from them.
The honest spread would measure squared distances from the true mean: zero, nine, four and twenty-five, thirty-eight in all.
But we never know the true mean, so we measure from the sample mean: one, sixteen, one and sixteen, thirty-four.
The sample mean is exactly the centre that makes the sum of squares smallest, so thirty-four had to come out below thirty-eight.
The draws sit closer to their own average than to the true mean. The proof says by how much, on average: exactly one sigma squared.

## 3. Derivation

Go from the true mean mu to each draw through the sample mean x bar: x minus mu is x minus x bar, plus x bar minus mu.
Square it, and add over all n draws. A square of two terms is the first squared, plus twice the product, plus the second squared.
The gap x bar minus mu is the same for every draw, so it comes out of the sum, and its square is added n times.
That leaves the cross term: twice the gap, times the sum of x minus x bar.
Distances from the average cancel, so that sum is zero, and the cross term vanishes.
What is left is the split: the sum of squares around mu equals the sum around x bar, plus n times the squared gap.
Check it on our four draws: thirty-eight equals thirty-four plus four times three minus two, squared, which is one. Now average over all possible data sets.
Each draw's squared distance from mu averages sigma squared, so the left side averages n sigma squared.
The sample mean averages mu, by linearity from step thirteen, so its squared gap from mu averages its variance.
Step twenty gave that variance: n independent draws add variances, so their sum has n sigma squared.
Dividing the sum by n divides the variance by n squared. So the sample mean has variance sigma squared over n.
Then n times the squared gap averages n times sigma squared over n: just sigma squared.
Subtract: the sum of squares around x bar averages n sigma squared minus sigma squared, which is n minus one, times sigma squared.
Divide by n, and the estimate averages n minus one over n of sigma squared: too small.
Divide by n minus one instead, and it averages sigma squared exactly.

## 4. Demonstration

First, our four draws. The sum of squares around their mean is thirty-four, so the n minus one variance is thirty-four over three.
That is eleven point three three. The one over n version, thirty-four over four, is seventeen over two: eight and a half.
Now an exact check on two dice. Each die has variance thirty-five over twelve, and there are thirty-six equally likely pairs.
For two numbers, the sum of squares around their average is half their squared difference. The six pairs of equal dice score zero.
A die minus another die has mean zero and variance twice thirty-five over twelve, so over all thirty-six pairs the squared difference averages thirty-five over six.
The sum of squares is half of that, thirty-five over twelve. Divide by n, which is two: thirty-five over twenty-four.
That is half the truth, as n minus one over n says for n equal to two.
Divide by n minus one, which is one, and the same sums average thirty-five over twelve: the true variance, exactly.
Now, a use: sixty daily returns, each with standard deviation one percent, independent. What is the standard deviation of their average?
The sum of sixty has variance sixty, so standard deviation root sixty. Dividing by sixty gives one over root sixty.
That is about zero point one two nine percent. It is the first step of a reported question: is a ten against eleven percent gap over sixty days significant?
Whether a gap is significant compares it with this number; the estimators and tests lesson, later in the course, makes that comparison.
And a second use: a daily variance taken as the mean of squared returns, with no subtraction of the mean, divided by n. Is it biased?
Turn step twenty's shortcut around: the average of a square is the variance plus the square of the average. So each squared return averages sigma squared plus mu squared.
If the true mean is zero, nothing is fitted and nothing is absorbed, so that estimate is unbiased.
With sigma one percent and mu five basis points, it is four hundred and one over four hundred of sigma squared: a quarter of a percent high.
But demeaning twenty days and still dividing by n averages nineteen over twenty of sigma squared: five percent low.
So if the mean is known to be about zero, do not estimate it: divide by n. The n minus one is the price of estimating the mean.
One warning, without proof: an unbiased variance does not make its square root an unbiased standard deviation. Jensen's inequality, in chapter ten, says which way it errs.

## 5. Back to the question

Back to the question: why n minus one. The sample mean is fitted to the data, so the data sit closer to it than to the true mean.
Exactly: the sum of squares around mu is the sum around x bar plus n times the squared gap, and that gap has variance sigma squared over n, because the draws are independent.
So the sum of squares around x bar averages n minus one times sigma squared, and dividing by n minus one removes the bias.

## 6. Recap

The one over n sample variance averages n minus one over n of the true variance; divide by n minus one to remove the bias.
The cause is the fitted sample mean: deviations from it are smaller than from the true mean.
The standard deviation of a sample mean is sigma over root n.
Do not demean a mean you know to be near zero; demeaning and dividing by n is the costly mistake.
The page has no demo, and this lesson has no notebook. The chapter drill rebuilds these numbers with exact fractions and seeded simulations, and sets a timed set.
