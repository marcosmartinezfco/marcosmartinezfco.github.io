# The normal, standardised: the integral behind every at-the-money call

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- price an at-the-money call on a normal price in one line: standardise, then the average of the larger of Z and zero is one over root two pi, so the call is about zero point four standard deviations;
- say the normal values by heart: capital phi of one, the one, two and three standard deviation bands, and the points one point six four five, one point nine six and two point five seven six;
- price a sum of independent normal days, and avoid the trap of adding standard deviations.

**Concepts used.**
- A fair price as an average payout, and the average of a function of a variable (LOTUS): TAUGHT IN STEP 13 (expected-value), used here with an integral instead of a sum.
- A density, its area as probability, and capital phi as the chance below a point: STEP 16 (densities-and-uniform) gives the density and its area; the normal's capital phi is TAUGHT HERE in one line.
- Mean, standard deviation, standardising, the normal density, the one integral, the call, put and straddle, the cut-off points and sums of normals: TAUGHT HERE.
- Variance: said here in one line (the standard deviation squared) and only for sums of normals; it is developed in chapter six and the sum rule is proved in chapter eight. NOT taught in an earlier step.
- Derivatives with the chain rule, the integral of a derivative, e to a power: ASSUMED (school maths). The Gaussian integral behind root two pi: stated, with the chapter drill checking it numerically.

**Thread.** The opening question is "what is an at-the-money call worth on a normal price?".
1. The question: the worth is an average payout; the plan is to standardise, then find the one integral.
2. Intuition: the bell, the spread, only the right half pays; standardising turns the question into "the average of Z with negative values counted as zero".
3. Derivation: the density, LOTUS with an integral, the trick that z times phi is minus phi prime, and so one over root two pi; the dollar spread gives the prep-site rule; the put and straddle follow by mirror.
4. Demonstration: a detour to make follow-ups fast: the values to know, then a sum of days with the standard deviation trap. The page's tail days and out-of-the-money call are left to the page.
5. Back to the question: the call is worth eighty cents, said as in an interview.
6. Recap, and where the practice is.

## 1. The question

A question reported on prep sites: a stock's price tomorrow, call it S, is normal, with mean one hundred and standard deviation two dollars.
What is an at-the-money call worth? That is a call whose strike, the price it lets you buy at, is one hundred. Ignore interest.
The call pays the price minus one hundred when that is positive, and nothing otherwise. Its worth is the average payout.
Our plan: shrink every normal to one standard bell, then find the one integral that every option question hides.

## 2. Intuition

A normal is the bell curve. Its mean, the centre, is one hundred. The price is most likely near it and rarely far.
The standard deviation, two dollars, sets the spread: about how far the price typically lies from the centre.
The call pays only when the price ends above one hundred, so only the right half of the bell matters.
Every normal is the same bell, moved and stretched. Subtract the mean, divide by the standard deviation, and call the result Z.
Z counts standard deviations from the mean. It is the standard normal: mean zero, standard deviation one. The price is one hundred plus two Z.
So the payout is two times the larger of Z and zero. We need the average of that, a pure number.

## 3. Derivation

The standard normal has density phi of z: e to the minus z squared over two, divided by root two pi.
A density's area is a chance, so the total area must be one, and the root two pi makes it so. A polar-coordinates trick proves it, and the chapter drill checks it numerically.
The average of a function of Z is an integral: the function times the density, added over every z. It is step thirteen's LOTUS, with an integral.
Our function is zero on the left, so only the right half remains: the integral from zero to infinity of z times phi of z.
Now the trick. Differentiate phi: the chain rule brings down a minus z, so phi prime of z equals minus z times phi of z.
So z times phi of z is minus phi prime. Its integral from zero to infinity is phi of zero minus phi at infinity, which is zero, so the integral is phi of zero.
At zero, phi is e to the zero over root two pi: one over root two pi, zero point three nine eight nine. That is the height of the peak.
So the average payout is the standard deviation, call it sigma, times zero point three nine eight nine. For sigma equal two, that is zero point seven nine seven nine dollars.
In general, sigma is the dollar standard deviation at expiry: the price, times the volatility, times the square root of the time left.
So sigma over root two pi is the rule from the prep sites: zero point four times S, times the volatility, times root T.
That rule is Black-Scholes's at-the-money value to first order, so for short-dated options the two models nearly agree.
A put, which pays when the price ends below the strike, is the mirror image of the call, so it has the same worth.
A straddle is a call plus a put at one strike. Its worth is twice the call: two over root two pi sigma, about zero point eight sigma.

## 4. Demonstration

That settles the call. To answer follow-ups fast, you need a few normal values by heart. Capital phi of z is the chance that Z is below z.
Capital phi of one is zero point eight four one three. By symmetry, the chance of lying within one standard deviation is twice that, minus one: about sixty-eight percent.
Within two standard deviations is about ninety-five percent, and within three about ninety-nine point seven percent.
Outside two standard deviations, both sides together, is zero point zero four five five: about one in twenty-two.
The cut-off points: five percent above is one point six four five, two and a half percent is one point nine six, half a percent two point five seven six.
One more follow-up you will get: sums. Daily profit and loss is normal, with mean zero and standard deviation one hundred.
Over five independent days, what is the chance that the total is below minus three hundred?
Independent normals add to a normal: the means add and the variances add. The variance is the standard deviation squared; chapter six develops it.
Five days give five variances: five times one hundred squared. The standard deviation is one hundred root five, two hundred twenty-three point six.
Not five hundred. Variances add, standard deviations do not, so the spread of a sum grows like root n, not like n. That is the trap.
Minus three hundred is minus one point three four two standard deviations, and the chance is zero point zero eight nine nine: about nine percent.
We stated that sums of normals are normal, with the proof in chapter eight. Why sums of other draws look nearly normal is chapter ten.

## 5. Back to the question

Back to the stock: the payout is two times the larger of Z and zero, so the call is worth two over root two pi, zero point seven nine seven nine dollars: eighty cents.
In the interview, say: standardise; the payoff is sigma times the larger of Z and zero, whose mean is phi of zero, about zero point four.
Sigma is the dollar standard deviation, S times volatility times root T, so this is the zero point four S vol root T rule: eighty cents.

## 6. Recap

Standardise any normal to Z. Know capital phi of one, zero point eight four one three, and the sixty-eight, ninety-five and ninety-nine point seven percent bands.
Know the points one point six four five, one point nine six and two point five seven six, for five, two and a half and half a percent.
The one integral: the average of the larger of Z and zero is phi of zero, one over root two pi, because z times phi of z is minus phi prime.
An at-the-money call is worth about zero point four sigma, and a straddle about zero point eight sigma.
Independent normals add means and variances, so the spread of a sum grows like root n, not like n.
The page has the worked variants, tail days and out-of-the-money calls, and the interview problems; the chapter drill rebuilds these in code and has a timed set.
