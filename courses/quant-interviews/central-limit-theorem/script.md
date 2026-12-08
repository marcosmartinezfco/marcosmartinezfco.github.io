# Sums of many small pieces: the CLT and normal approximations

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- turn a sum of many independent pieces into a probability in one line: mean, standard deviation, cut halfway between whole numbers, normal tail, and say why you may;
- say the central limit theorem, and give the moment-generating-function sketch of why a standardised sum tends to a standard normal;
- size a sample for an average with n at least 1.96 sigma over epsilon, squared, and say how fast the normal becomes good (skewness over root n, excess kurtosis over n) and where it fails.

**Concepts used.**
- Mean and variance of a die, variances of independent draws add, the standard deviation of a sum is sigma root n, the even and odd game and its exact chance of ending behind: TAUGHT IN STEP 20 (variance).
- The standard normal, standardising, capital phi, the ninety-five percent band at 1.96: TAUGHT IN STEP 19 (normal-distribution).
- The moment generating function, its series, and e to t squared over two for a standard normal: stated in STEP 21 (moments-and-tails), proved in STEP 27 (change-of-variables); that independent sums multiply generating functions and that the function determines the distribution: STEP 28 (sums-and-convolutions).
- The convolution, which gives the exact chances of a sum of dice: TAUGHT IN STEP 28.
- A sum of n independent draws has skewness over root n and excess kurtosis over n; one bad day is still one bad day: TAUGHT IN STEP 21.
- The standard deviation of a sample mean, sigma over root n: TAUGHT IN STEP 22 (sample-moments).
- The binomial count: TAUGHT IN STEP 11 (binomial).
- Chebyshev's bound (and its use to size a sample), the Cauchy, and the one-over-root-n scale of an average's error: TAUGHT IN STEP 34 (markov-and-chebyshev) and STEP 36 (law-of-large-numbers); here only recalled in a line each.
- Promises paid here: step 19 and 20 (sums look normal, a chance off a standard deviation), step 21's unexplained "sums look normal", step 34 (the shape gets the chips game close to 0.0176) and step 36 (the shape of the gap around an average; the CLT fails for the Cauchy).
- The central limit theorem, the continuity correction, the sample size for an average, how good and where it fails: TAUGHT HERE.
- The limit of one plus x over n, to the n, as e to the x: ASSUMED (school maths).

**Thread.** The opening question is "a hundred dice: the chance the sum is above three hundred seventy?".
1. The question: the mean and the swing are known, the chance needs the shape; three earlier videos left that for this chapter.
2. Intuition: exact sums of one, two, three, five and ten dice, standardised, grow into the bell.
3. Derivation: standardise any independent sum, show by generating functions that it tends to the bell, then cut halfway between whole numbers to answer the dice.
4. Demonstration: is the answer right (the exact sum), then three detours that use the same tool: the even and odd game, how many trades pin an average, and a lumpy strategy where the bell comes late.
5. Back to the question: the answer said as in an interview.
6. Recap, and where the practice is.

## 1. The question

Roll a hundred fair dice and add them up. What is the chance that the sum is above three hundred seventy?
Step twenty's rules give the mean and the swing. One die has variance thirty-five over twelve, so a hundred dice have mean three hundred fifty and variance two hundred ninety-one point seven.
That is a standard deviation of seventeen point zero eight. Three hundred seventy is twenty above the mean, more than one standard deviation up.
But how likely is that? The mean and the spread do not say. The shape of the sum does.
Earlier videos left this for chapter ten. Step nineteen said that why sums of other draws look nearly normal is chapter ten.
Step twenty said that reading a chance off a standard deviation needs the central limit theorem. Step twenty-one said that sums look normal, without saying why.
Step thirty-four promised that the shape would get the chips game close to its exact chance, and step thirty-six asked what shape the gap around an average has. This lesson pays all of them.
Our plan: watch the shape of a sum appear, say why it must, then use it on these dice and on three more questions.

## 2. Intuition

Start with one die: six equal bars, flat. To compare sums of different sizes, standardise as in step nineteen: subtract the mean, divide by the standard deviation.
Every sum then has mean zero and standard deviation one.
Add a second die. Step twenty-eight's convolution gives the chance of each total, and the bars form a triangle with seven the likeliest.
With three dice, the corners are already rounded.
With five dice, a bump: the middle is likeliest and both ends are thin.
Now lay step nineteen's standard bell over the bars. With ten dice they sit almost on the curve.
These are exact chances, from multiplying out every way the dice can fall, not a simulation.
A die is flat and symmetric, so it might be special. The claim of this video is that it is not: whatever one draw looks like, the standardised sum heads for the same bell.
First, why; later, a lopsided draw to test it.

## 3. Derivation

Take independent draws X one to X n, each with the same mean mu and the same variance sigma squared. Call their sum S n.
By step twenty, the sum has mean n mu and variance n sigma squared, so its standard deviation is sigma root n.
Standardise it: subtract n mu and divide by sigma root n. Call the result Z n. It has mean zero and variance one, whatever the draws looked like.
The central limit theorem: for large n, Z n is close to a standard normal. It needs only a mean and a finite variance, and the shape of one draw does not matter.
Why? We use step twenty-one's tool, the average of e to the t times the variable, with t a number we choose: the generating function. Step twenty-eight showed that independent sums multiply them.
Write Z n as n equal pieces added: each is one standardised draw, Y, divided by root n. Y has mean zero and average square one.
Step twenty-one's series gives the generating function of Y: one, plus s times the mean, plus s squared over two times the average square.
With mean zero and average square one, that is one plus s squared over two, plus smaller terms.
Z n is n pieces, each Y over root n, so we multiply n copies, each with s equal to t over root n.
That gives one plus t squared over two n, plus smaller terms, all to the power n. The next term carries t cubed over n root n.
So the smaller terms vanish faster than one over n. School maths: one plus x over n, to the n, tends to e to the x. Here x is t squared over two, giving e to t squared over two.
That is the generating function of a standard normal, stated in step twenty-one and proved in step twenty-seven.
Step twenty-eight said a generating function determines the distribution; a further theorem, stated here, says that when generating functions converge, so do the distributions. So Z n tends to a standard normal.
Two honest notes. The sketch assumes the generating function exists; the theorem itself needs only a finite variance, and the book proves it.
And it says nothing yet about how large n must be.
Undo the standardising and the statement reads: S n is about normal with mean n mu and variance n sigma squared, and the average is about normal with mean mu and variance sigma squared over n.
Now the dice: n is one hundred, mu is three and a half and sigma squared is thirty-five over twelve, which gives the mean three hundred fifty and standard deviation seventeen point zero eight we found at the start.
A die sum is a whole number, so its chances are a staircase of bars one unit wide, each centred on its number.
Above three hundred seventy means three hundred seventy-one or more, and the bar of three seventy-one starts at three seventy and a half.
So cut the curve there, halfway between whole numbers. This is the continuity correction.
Then Z is twenty and a half over seventeen point zero eight, which is one point two zero zero four.
The tail of the standard normal beyond that is zero point one one five zero. About eleven and a half percent.

## 4. Demonstration

Is that right? Multiplying out all hundred dice exactly gives zero point one one five two. The normal is off by two in the fourth place.
Skip the half and cut at three seventy: Z is one point one seven, and the answer is zero point one two zero eight, visibly too big.
The half matters because the step between sums is one, and a staircase bar is one unit wide.
Now the same tool on questions that look different. First, step twenty left a chance for this chapter. Roll a die a hundred times: an even roll wins three chips, an odd roll loses two.
The total is five times the evens minus two hundred, so being behind means at most thirty-nine even rolls out of a hundred.
The count of evens has mean fifty and standard deviation five, by step twenty.
Cut halfway at thirty-nine and a half: Z is minus two point one, and the normal gives zero point zero one seven nine.
Step twenty's exact binomial value was zero point zero one seven six, so the normal is close, as step thirty-four promised. Its Chebyshev guarantee was only a quarter.
Without the half, Z is minus two and the answer is zero point zero two two eight, thirty percent too high.
Second, a sample size. Each trade's profit has standard deviation sigma, thirty cents, and the true mean is unknown. How many independent trades pin the average within epsilon, one cent, with ninety-five percent chance?
By step twenty-two the average has standard deviation sigma over root n, and by the theorem it is about normal.
Step nineteen's ninety-five percent band is one point nine six standard deviations either side. So we need one point nine six sigma over root n at most epsilon.
Solving, n is at least one point nine six sigma over epsilon, squared. That is three thousand four hundred fifty-seven point four, so three thousand four hundred fifty-eight trades.
Halving epsilon costs four times the trades. An error ten times smaller costs a hundred times more, the scale of step thirty-six.
This is not a guarantee, only the normal's answer. A guarantee with no shape assumed needs far more: step thirty-six's Chebyshev method needs eighteen thousand trades.
Whether the mean is above zero at all is a question for a later lesson on tests.
Third, how fast is the normal good? Step twenty-one said the skewness of a sum is one draw's divided by root n, and the excess kurtosis divided by n.
Small values are a rule of thumb that the normal is good enough, not a theorem. A very lopsided draw needs far more terms than a die.
Test it. A strategy wins one dollar on ninety-nine days in a hundred and loses ninety-nine on the other one.
Its mean is zero, its variance ninety-nine, its standard deviation nine point nine five and its skewness minus nine point eight five.
Over a hundred days the total is one hundred minus one hundred times K, with K the number of bad days. One bad day is still one bad day.
Exactly, the total is zero with chance zero point three seven, positive with zero point three six six and negative with zero point two six four.
The normal, cut at minus fifty, halfway between the totals minus one hundred and zero, says zero point three zero eight for negative. Not close.
The sum's skewness is still minus zero point nine eight: a hundred days is not many for a draw this lopsided.
Over ten thousand days the skewness is minus zero point zero nine eight. The exact chance of a negative total is zero point four seven three and the normal says zero point four eight zero. Now it works.
So the theorem hides a speed. A lumpy draw needs thousands of terms, where a die needs ten.
Where does it fail altogether? With no finite variance, such as the Cauchy of step thirty-six, there is nothing to standardise by, as that video said.
With dependence that does not fade, like volatility clustering, the pieces are not independent, so the variance does not add.
And far out in the tail of any sum, where the normal's relative error can be large even when its middle is good.

## 5. Back to the question

So: a hundred dice, the chance above three seventy? Say: the mean is three fifty, the variance a hundred times thirty-five over twelve, about two ninety-two, a standard deviation of seventeen point one.
Above three seventy is three seventy-one or more, so cut at three seventy and a half: Z is twenty and a half over seventeen point one, about one point two.
The tail beyond one point two is about eleven and a half percent. I use the normal because it is a sum of a hundred independent, small, bounded rolls, and the exact answer is eleven point five two percent.

## 6. Recap

The standardised sum of independent draws with a finite variance is close to a standard normal: a sum is about normal with mean n mu and variance n sigma squared, whatever one draw looks like.
For whole numbers, cut halfway: above three seventy is three seventy and a half, which moved zero point one two zero eight to zero point one one five zero, against the exact zero point one one five two.
An average is pinned when n is at least one point nine six sigma over epsilon, squared.
A sum's skewness falls like one over root n and its excess kurtosis like one over n; a very lumpy draw needs thousands of terms.
It fails with no finite variance, with dependence that does not fade, and far out in the tails.
The page has the interview problems: four years of a Sharpe ratio of one, monthly against daily returns and a desk's orders. The chapter ten drill has the exercises and a timed set.
