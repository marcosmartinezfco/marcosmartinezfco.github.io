# Moments and tails: same mean, same standard deviation, what else do you ask?

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- tell two strategies with the same mean and standard deviation apart with their third and fourth central moments, skewness and kurtosis, and say them aloud for the two strategies of the opening question;
- use the normal as the yardstick, skewness zero and kurtosis three, and count what a kurtosis of eight means in three-sigma days a year;
- say what independent sums do to skewness and kurtosis, why a mix of volatilities is fat-tailed, and check that a moment exists before quoting it.

**Concepts used.**
- The average of a function of a variable (LOTUS): TAUGHT IN STEP 13 (expected-value).
- Mean, and the variance as the average squared distance from the mean: the mean is step 13; the variance is TAUGHT IN STEP 20 (variance), and this video only recalls the definition in one line.
- The binomial count of loss days: TAUGHT IN STEP 11 (binomial). Used in one line, with its skewness left to the page.
- The normal, its three-sigma band of ninety-nine point seven percent, and the standard normal Z: TAUGHT IN STEP 19 (normal-distribution).
- Densities and the integral of a power: TAUGHT IN STEP 16 (densities-and-uniform) and school maths.
- Third and fourth central moments, skewness, kurtosis, excess kurtosis, the moment generating function and its series, moments of a normal, what independent sums do to skewness and kurtosis (stated), a mix of volatilities, a moment that does not exist: TAUGHT HERE. The generating function of the normal and the rule for sums are stated, with the book and the page as the proof.
- The series of e to a power, and an integral of a power of x: ASSUMED (school maths).

**Thread.** The opening question is "same mean, same standard deviation: what else do you ask?".
1. The question: the two strategies, and the plan of three questions.
2. Intuition: draw both; the standard deviation cannot see one far bar, so ask about lean and about the far end.
3. Derivation: skewness and kurtosis, computed for A and B by LOTUS; then the normal as the yardstick, through its generating function.
4. Demonstration: three detours that decide how much to trust the numbers: what kurtosis eight means in days, what summing days does, how a mix of volatilities fattens tails, and whether the moments exist at all.
5. Back to the question: the answer, said as in an interview.
6. Recap, and where the practice is.

## 1. The question

Two strategies have the same mean and the same standard deviation. One of them wins nine days in ten. What else do you ask?
Strategy A makes one or loses one, each with chance one half.
Strategy B wins one third with chance nine tenths, and loses three with chance one tenth.
Both have mean zero and variance one, so the mean and the standard deviation cannot tell them apart. Which would you rather run?
Our plan: find the numbers after the mean and the spread, measure them against the normal, and ask whether they exist at all.

## 2. Intuition

Draw both on a line. A is two equal bars, at minus one and at one: the left side mirrors the right.
B has a tall bar at one third and a small bar far out at minus three. The mean balances them at zero.
The standard deviation squares distances, so one far bar can cost as much as many near ones. The spread cannot tell which is which.
That leaves two questions: does the picture lean to one side, which is skewness, and how heavy is the far end, which is kurtosis.

## 3. Derivation

Write mu for the mean and sigma for the standard deviation. The variance, from step twenty, is the average of the squared distance from mu.
Cube the distance instead, keep its sign, average it, and divide by sigma cubed: that is skewness. A far loss counts negative.
Take the fourth power, average, and divide by sigma to the fourth: that is kurtosis. Fourth powers make far values dominate.
Each is the average of a function of X, so step thirteen's LOTUS computes it: the value to that power, times its chance, added up.
For B the mean is zero and sigma is one. The cube: nine tenths times one twenty-seventh, minus one tenth times twenty-seven, is minus eight thirds.
The fourth power: nine tenths times one eighty-first, plus one tenth times eighty-one, is seventy-three ninths, about eight point one.
For A, both values sit one away from zero. The cube cancels, so the skewness is zero, and the fourth power is one.
So A has skewness zero and kurtosis one. B has skewness minus eight thirds, leaning to the loss side, and kurtosis seventy-three ninths.
Is eight point one big? We need a yardstick, and it is the normal.
The moment generating function of X is the average of e to the t X, with t a number we choose.
Expand e to the t X as a series: the term in t to the k carries X to the k, over k factorial.
So the average of X to the k is k factorial times the coefficient of t to the k in the series.
For a standard normal Z, the function is e to the t squared over two: stated here, derived in the book.
Its series is one, plus t squared over two, plus t to the fourth over eight, plus t to the sixth over forty-eight, and so on.
So the fourth moment of Z is twenty-four times one eighth, which is three, and the sixth is seven hundred twenty over forty-eight, fifteen.
The series has only even powers, so every odd moment, and the skewness, is zero. Kurtosis ignores rescaling, so every normal has kurtosis three.
That is the yardstick. B's eight point one is far above it, and A's one is below.
Kurtosis minus three is called the excess: forty-six ninths for B.

## 4. Demonstration

What does that gap mean in days? Minus three is three sigma for B.
B has that loss one day in ten: twenty-five days in a year of two hundred fifty.
Step nineteen's band says a normal stays inside three sigma ninety-nine point seven percent of the time, so zero point zero zero two seven falls outside.
By symmetry, half of that, zero point zero zero one three five, is below minus three.
Times two hundred fifty: zero point three three seven five of a day. Twenty-five against a third: the far loss is about seventy-four times as common as a normal says.
Does adding days fix it? For independent days, third central moments add, while sigma cubed grows like n to the three halves: the skewness is divided by root n.
The fourth central moment of the sum is n times one day's, plus three n times n minus one, times sigma to the fourth.
Divide by the sum's variance squared, n squared sigma to the fourth, and the excess kurtosis is one day's divided by n.
Take B over a hundred days: the standard deviation is ten, and the skewness is minus eight thirds over ten, minus zero point two six seven.
The excess kurtosis is forty-six ninths over a hundred: zero point zero five one. Nearly normal.
But the total is a hundred thirds minus ten thirds times L, the number of loss days: each loss day still moves it down by ten thirds. Sums look normal, but one bad day is still one bad day.
A second way to get fat tails: mix volatilities. Calm days are normal with variance one.
One day in ten is wild: normal with variance nine. Every single day is still normal, with mean zero.
The mixture's variance is nine tenths plus nine tenths: one point eight.
For a normal, the fourth moment is three sigma to the fourth: three on calm days, two hundred forty-three on wild ones.
So the mixture's fourth moment is nine tenths times three plus one tenth times two hundred forty-three: twenty-seven.
The kurtosis is twenty-seven over one point eight squared: eight point three, twenty-five thirds. A normal with that variance has three, and the far tail above it is why.
One check before quoting any of these: does the moment even exist?
Take a tail where the chance of exceeding x is x to the minus three halves, for x at least one.
The density is minus the slope of that chance: a times x to the minus a minus one, with a equal to three halves.
The k-th moment is x to the k times the density, integrated: a times x to the k minus a minus one, from one up.
That integral is a over a minus k when k is below a, and infinite otherwise. The mean, k equal one, is three.
But k equal two is above three halves, so the second moment is infinite: no variance, no standard deviation, no skewness.
A sample variance of such data keeps jumping. The same tail with exponent six has a finite variance.

## 5. Back to the question

So what else do you ask? Say: same mean and standard deviation, so I look at the third and fourth central moments.
A has skewness zero and kurtosis one. B has skewness minus eight thirds and kurtosis seventy-three ninths, about eight, against the normal's three.
B wins nine days in ten, but its losses are the large ones. And I ask whether the tail has these moments at all.

## 6. Recap

Skewness and kurtosis are the third and fourth central moments, over sigma cubed and sigma to the fourth. The normal has skewness zero and kurtosis three.
Equal mean and standard deviation do not mean equal risk: B wins often and loses big, with skewness minus eight thirds and kurtosis seventy-three ninths.
For n independent copies, the skewness is divided by root n and the excess kurtosis by n. A mix of volatilities is fat-tailed even when each day is normal.
A moment of a tail with chance x to the minus a exists only when k is below a. With a at most two, there is no variance and no standard deviation to quote.
The page has the binomial shape of rare counts, and the interview problems; the chapter drill rebuilds these in code and has a timed set.
