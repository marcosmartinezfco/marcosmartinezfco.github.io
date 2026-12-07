# Covariance and portfolios: how to split money between two stocks

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- say what covariance and correlation are (how much two returns move together), compute covariance as "the average of the product, minus the product of the averages", and know that correlation always lies between minus one and one;
- write the variance of a weighted sum with its cross term, `a` squared times one variance, plus `b` squared times the other, plus two `a` `b` times the covariance, and the variance of n variables as n variances plus one covariance per ordered pair;
- answer "two stocks with volatilities of twenty and thirty percent and correlation zero point two five: what split minimises the volatility?" with three quarters and eighteen point three seven percent, check it, and say what changes when the correlation is high;
- spot the traps that follow: correlated days are not independent days, and diversification has a floor; and use covariance for differences (b may be negative) and as linear in both slots.

**Concepts used.**
- The average of a sum is the sum of the averages, and the average of a function of a payout: TAUGHT IN STEP 13 (expected-value).
- Independent means the chance of both is the product of the chances: TAUGHT IN STEP 9 (conditioning-traps).
- Variance, standard deviation, scaling, the sum rule for independent plays, the cross term "twice the average of A times B", and the independent case where the cross term is zero: TAUGHT IN STEP 20 (variance). That video said "chapter seven calls it covariance", and this video pays that promise.
- Five independent days with standard deviation one hundred, total below minus three hundred has chance zero point zero eight nine nine, capital phi: TAUGHT IN STEP 19 (normal-distribution). That a sum of jointly normal variables is normal: STATED IN STEP 26 (bivariate-normal), cited here, not used before it is said.
- Two-dimensional LOTUS, the average of a function of a pair, and that for independent variables the average of the product is the product of the averages: TAUGHT IN STEP 23 (joint-distributions), whose last line says covariance starts from the average of X times Y; this video starts there.
- Covariance, its shortcut, linearity in each slot, the sum rule with its cross term (and with b minus one, for a difference), symmetry, the sum of n variables, correlation and its bounds, volatility as the standard deviation of a return, the best split of two assets, and the diversification floor: TAUGHT HERE.
- Setting a derivative to zero, a cosine and a square root, squares of sums: ASSUMED (school maths).

**Thread.** The opening question is "two stocks, twenty and thirty percent, correlation zero point two five: what split minimises the volatility?".
1. The question: the variance of a mix needs how much two returns move together, which step twenty left open; so we need covariance first.
2. Intuition: plot pairs of returns around their averages; the product of the two distances is positive in two quarters and negative in two, and its average is the covariance; dividing by the standard deviations gives correlation.
3. Derivation: the shortcut, linearity, the sum rule with its cross term, the bound on correlation, then the weighted variance of two stocks and the weight that minimises it.
4. Demonstration: the numbers for the question, a simulation, a check by covariances and three sanity checks; then two detours with the same tools: correlated days and many assets.
5. Back to the question: the answer said as in an interview.
6. Recap, and where the practice is.

## 1. The question

Prep sites report questions of this kind for D. E. Shaw and for Squarepoint; the numbers here are the course's own.
Two stocks have annual volatilities of twenty percent and thirty percent, and a correlation of zero point two five.
You split your money: a share w in the first stock, and one minus w in the second. A negative share means selling that stock short.
What split minimises the volatility of the portfolio, and what is that volatility?
Volatility is the standard deviation of the return, so we need the variance of w times the first return, plus one minus w times the second.
Step twenty gave the variance of a sum only for independent plays, and left a cross term for chapter seven.
These stocks move together, so we pay that debt now.
First we need a number for how much two returns move together. Then the weights follow.

## 2. Intuition

Take two returns, X and Y, and plot one day's pair as a point. Draw the average of each: a cross in the middle.
Pick a point. Its distance from the average of X is A, and from the average of Y is B.
Step twenty's cross term was twice the average of A times B.
Where A and B have the same sign, A times B is positive: both returns are above their averages, or both below.
Where the signs differ, A times B is negative: one return is above its average while the other is below.
These returns lean together, so the positive products win, and the average of A times B is positive. That average is the covariance.
Swap in returns that ignore each other, and the quarters balance: positive and negative products cancel, and the covariance is about zero.
Covariance depends on the units, so divide by both standard deviations. The result is the correlation, rho, a pure number.
When returns lean together, a sum swings wider than the independent rule says, and when they lean apart, narrower. The cross term will carry exactly that.

## 3. Derivation

Now the algebra. Call the averages mu X and mu Y. Then A is X minus mu X, and B is Y minus mu Y.
Covariance is the average of A times B.
Expand the product: X times Y, minus mu Y times X, minus mu X times Y, plus mu X times mu Y.
Average each piece by linearity. Each middle piece gives mu X times mu Y, and so does the last, so two come off and one goes on.
So covariance is the average of the product, minus the product of the averages. The first term is step twenty-three's two-dimensional LOTUS.
If X and Y are independent, the average of the product is the product of the averages, so the covariance is zero. That was step twenty's vanishing cross term.
Next, adding. The distance of a X plus b Y from its average is a A plus b B.
Averaging is linear, so covariance is linear in each slot. It is also symmetric, A times B is B times A, so the second slot works the same.
And the covariance of a variable with itself is its variance, since A times A is A squared.
Now take the variance of a X plus b Y as its covariance with itself, and expand both slots: four terms.
Two of the four terms are a squared times the variance of X, and b squared times the variance of Y.
The other two are a b times the covariance, in either order.
The two cross terms are equal, so they make twice a b times the covariance. This is the sum rule.
With a and b both one, it is step twenty's rule with its cross term named. For independent returns the last term vanishes.
The weights may be negative: with b equal to minus one, the variance of X minus Y is the two variances minus twice the covariance.
With n variables the same expansion gives n variances, plus one covariance for each ordered pair of different variables: n times n minus one of them.
Now a bound. Divide X and Y by their standard deviations, so each has variance one, and their covariance is rho.
The sum rule gives the variance of the sum as two plus two rho, and of the difference as two minus two rho.
Variances are never negative, so rho is at least minus one and at most one. Correlation always lies in that range.
Back to the portfolio: weight w on the first stock, one minus w on the second. The sum rule gives its variance as a function of w.
Differentiate with respect to w, and set the result to zero.
Collect the w terms on one side and solve: that is the best weight, in terms of the volatilities and the correlation.
The bottom is the coefficient of w squared in the variance. By the sum rule with b minus one, it is the variance of X minus Y, so it is positive: the curve is a bowl, and this is its lowest point.

## 4. Demonstration

Now our numbers. The variances are zero point zero four and zero point zero nine.
The covariance is zero point two five times zero point two times zero point three: zero point zero one five.
The top is zero point zero nine minus zero point zero one five: zero point zero seven five.
The bottom is zero point zero four plus zero point zero nine, minus two times zero point zero one five: zero point one.
So w is zero point zero seven five over zero point one: three quarters in the twenty percent stock, and one quarter in the thirty percent stock.
The variance is nine sixteenths of zero point zero four, plus one sixteenth of zero point zero nine,
plus six sixteenths of zero point zero one five: zero point zero three three seven five.
Its volatility is the square root: eighteen point three seven percent, below both stocks. An even split gives exactly twenty percent.
Check by simulation: two hundred thousand seeded pairs with these volatilities and correlation, and the volatility of each split.
The dots land on the curve, lowest near three quarters, at eighteen point four percent.
A second check, by covariances. The portfolio's covariance with the first stock is three quarters of its variance, plus a quarter of the covariance.
That is three quarters of zero point zero four, plus a quarter of zero point zero one five: zero point zero three three seven five.
With the second stock it is three quarters of the covariance, plus a quarter of its variance: the same zero point zero three three seven five.
That has to be so. The portfolio is Y plus w times X minus Y, so a small step in w moves the variance by twice its covariance with X minus Y.
That is the difference of these two covariances. At the minimum a small step changes nothing, so the difference is zero.
The variance is the portfolio's covariance with itself: three quarters of one covariance plus a quarter of the other. So it equals both.
Three sanity checks to say aloud. Equal volatilities give a fifty-fifty split whatever the correlation, since the top is then half the bottom.
With correlation zero, the weights are proportional to one over the variances, so the calmer stock gets more.
When correlation reaches the ratio of the volatilities, here two thirds, the top and bottom match, and w is one.
Beyond that, the riskier stock's weight goes negative: short it.
That settles the question. Two more uses of the same tools: correlated days, and many assets.
Next, step nineteen's five days. Daily profit and loss is normal with standard deviation one hundred. The days are jointly normal, meaning every mix of them is normal, which step twenty-six develops, so the total is normal.
Every pair of days has correlation zero point two.
The sum rule has five variances and twenty ordered pairs, each pair with covariance zero point two times one hundred squared.
The total's variance is one hundred squared times five plus twenty times zero point two: nine times one hundred squared. The standard deviation is three hundred.
Minus three hundred is now exactly one standard deviation below, so the chance is capital phi of minus one: zero point one five eight seven.
Independent days gave two hundred twenty-three point six and zero point zero eight nine nine. The trap is keeping that because each day seems independent of the next.
Now diversification. Twenty assets, each with volatility twenty percent, every pair with correlation zero point three, held in equal weights of one over twenty.
The variance of the average is one over twenty squared times twenty variances, plus twenty times nineteen covariances.
In units of one asset's variance, that is one plus nineteen times zero point three, over twenty.
That is zero point three three five of one asset's variance, so the volatility is eleven point five eight percent, not twenty.
With more assets the independent part keeps shrinking, but the common part stays. One plus n minus one times rho, over n, falls toward rho.
The floor is twenty percent times the square root of zero point three: ten point nine five percent. Diversification removes the independent part, never the common part.

## 5. Back to the question

Say it aloud: the variance is w squared times zero point zero four, plus one minus w squared times zero point zero nine,
plus two w times one minus w times the covariance, zero point zero one five.
Differentiate and solve: w is zero point zero seven five over zero point one, three quarters. The variance is zero point zero three three seven five, so the volatility is eighteen point four percent.
Check that the portfolio has the same covariance with each stock, which is what a minimum needs. And confirm that short selling is allowed, since the formula can ask for it.

## 6. Recap

Covariance is the average of X times Y, minus the average of X times the average of Y.
Correlation divides by both standard deviations, and always lies between minus one and one.
Independent returns have covariance zero.
The variance of a X plus b Y is a squared variance of X, plus b squared variance of Y, plus two a b covariance.
For n variables, add the variances and every ordered pair's covariance. That gave correlated days and the diversification floor.
The best weight in the first stock is the top over the bottom of the formula: three quarters here, with volatility eighteen point three seven percent.
After "how do I split the money", write the covariance term, differentiate, and check the covariances match.
The page has the interview problems, including the larger and smaller of two uniforms and an alpha against a two-day return. It also has hat matches, and which correlations can coexist.
The chapter drill, joint distributions, has the exercises and a timed set.
