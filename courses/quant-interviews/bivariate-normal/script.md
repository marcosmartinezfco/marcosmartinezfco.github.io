# The bivariate normal: both up on the same day

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "two correlated normal stocks: how likely are both up?" in a minute: build the second stock from the first plus independent noise, see the answer as the angle of a wedge, and get one third at correlation one half, in general one quarter plus arc sine rho over two pi;
- say how one jointly normal stock behaves once the other has moved (mean rho x, variance one minus rho squared), and the spread of their sum and the size of their maximum;
- say why uncorrelated does not mean independent, why it does for a jointly normal pair, and why Y equal S times X is the trap that looks like a counterexample.

**Concepts used.**
- The standard normal, a sum of independent normals is normal, a call plus a put at strike zero is twice the average of the larger of Z and zero (the average size of Z): TAUGHT IN STEP 19 (normal-distribution).
- Variance, scaling squares, independent variances add: TAUGHT IN STEP 20 (variance).
- Correlation as covariance over the two standard deviations, covariance linear in each slot, independent means covariance zero, Var X plus Var Y plus two Cov: TAUGHT IN STEP 24 (covariance-and-portfolios). The expansion of S with D (the covariance of a sum with a difference) is done here in one line.
- Independent, the chance of two events multiplies: TAUGHT IN STEP 9 (conditioning-traps). Independent draws have a joint density that is the product of the two densities: stated here in one line, as the picture needs it.
- Jointly normal (every mix of the two is normal), the build Y equals rho X plus root one minus rho squared times Z, the angle argument, the conditional law, the sum and the maximum, the dice and the sign-flip counterexamples: TAUGHT HERE. That every jointly normal pair with standard margins is built this way, and that uncorrelated is independent for such a pair in general: stated, with the book (Blitzstein 7.5) as source.
- Sine, cosine and their inverses, degrees and radians, a dot's shadow along an arrow: ASSUMED (school maths).

**Thread.** The opening question is "how likely is it that two correlated normal stocks are both up?".
1. The question: independent stocks would give one quarter; the plan is to build one stock from the other plus independent noise, so that the chance becomes an angle.
2. Intuition: two independent normals make a round cloud, and a round cloud gives every wedge its angle over three hundred sixty degrees; then the build of the second stock, with its variance and correlation checked.
3. Derivation: the build is a direction in the plane; both up is the overlap of two half-planes, a wedge of one hundred twenty degrees; one third, and in general a formula with its end cases checked.
4. Demonstration: a million simulated days; a tighter pair; then follow-ups answered by the same build: the conditional, the sum, the larger of the two; and the trap, uncorrelated against independent.
5. Back to the question: the answer said as in an interview.
6. Recap, and where the practice is.

## 1. The question

Two stocks' daily returns, call them X and Y, are jointly normal, each with mean zero, and their correlation, rho, is zero point five.
How likely is it that both are up on the same day? Step twenty-five promised this question. Each is up half the time, so independent stocks would give one quarter.
Correlation, from step twenty-four, scores how much two returns move together. Here it is positive, so expect more than a quarter.
Our plan: build Y from X plus fresh independent noise, and then the chance turns into a picture of angles.

## 2. Intuition

Jointly normal means every mix of X and Y, like two X plus three Y, is itself normal. Together they make one oval, bell-shaped cloud.
Start with two independent standard normals, X and Z: mean zero, standard deviation one, from step nineteen. Plot X across and Z up.
Each day is one dot. Independence means the two densities multiply, and the exponents add up to minus x squared plus z squared, over two.
That is the squared distance from the centre. So the density is the same all around any circle: the cloud looks the same in every direction.
By symmetry, any wedge holds its angle over three hundred sixty degrees of the dots. A ninety degree wedge holds a quarter.
Now build the second stock: Y equals rho X plus the square root of one minus rho squared, times Z.
For rho one half, that is half of X plus root three over two of Z, which is zero point eight six six Z.
Check it. Scaling squares the factor and independent variances add, from step twenty, so Y has variance rho squared plus one minus rho squared: one.
And a sum of independent normals is normal, from step nineteen. So Y is a standard normal, like X, just not independent of it.
Its covariance with X is rho times X's variance, since Z is independent of X. With both standard deviations one, the correlation is rho.
Any mix of X and Y is a mix of X and Z, so the pair is jointly normal. We state, without proof, that every such pair with standard margins is built this way.
Their scales do not matter: scaling a return never changes whether it is up.

## 3. Derivation

Look at the plane. The pair rho and root one minus rho squared has squares adding to one, so it is a direction: an arrow.
Its angle is the one whose cosine is rho: at one half, sixty degrees. Y is the dot's shadow along that arrow.
So Y is positive exactly on the arrow's side of the line at right angles to it: a second half-plane, tilted by that angle.
X positive is the right half of the plane. Both up is where the two halves overlap.
The two boundary lines meet at sixty degrees, so the overlap is a wedge of one hundred eighty minus sixty: one hundred twenty degrees.
The wedge holds one hundred twenty of three hundred sixty degrees: one third. Both up has chance one third, against one quarter if independent.
In general the wedge is pi minus arc cosine rho, over two pi.
Arc cosine is pi over two minus arc sine, so that is one quarter plus arc sine rho over two pi.
Check the ends. At rho zero it is one quarter, the independent answer. At rho one it is one half, because the two stocks are then the same.

## 4. Demonstration

Does the picture hold? Simulate a million days with a fixed seed: the share with both X and Y positive comes out point three three three.
A tighter pair, rho point eight: arc sine of point eight is about fifty-three degrees, so the wedge is about one hundred forty-three: point three nine seven six.
Now follow-ups, all from the same build. First, suppose we learn that X equals x. Then Y is rho x plus root one minus rho squared times Z.
And Z is untouched, because it is independent of X.
So given X equals x, Y is normal with mean rho x and variance one minus rho squared: the mean moves and the spread shrinks.
Example: stock A is down two standard deviations and the correlation is zero point six. Before this news, standardised stock B is normal with mean zero.
Now B has mean point six times minus two, minus one point two, and standard deviation root of one minus point three six: point eight.
Zero is one point two over point eight: one point five deviations up. So B is down with chance capital phi of one point five: point nine three three two.
Next, a sum. For correlation one half, how likely is X plus Y above two? A sum of jointly normal variables is normal, the fact step twenty-four used for five correlated days, so we need its variance.
From the build, X plus Y is one and a half X plus point eight six six Z. Variances: two point two five plus point seven five is three.
That is one plus one plus two times one half: the two variances plus twice the covariance, the rule of step twenty-four.
So X plus Y is normal with standard deviation root three, about one point seven three two. Two is one point one five five deviations up.
The chance above two is one minus capital phi of one point one five five: point one two four one.
Independent stocks have variance two, so only point zero seven eight six: the correlation fattens the tail.
One more: the larger of the two. It is their average plus half their gap: X plus Y over two, plus half the size of X minus Y.
The average has mean zero. X minus Y has variance one plus one minus two rho, which is one at one half: a standard normal.
A standard normal's average size is a call plus a put at strike zero, from step nineteen: twice point three nine eight nine.
That is point seven nine seven nine. Half of it is point three nine eight nine, one over root two pi.
Scale that by the standard deviation of X minus Y, root of two minus two rho: the larger one averages root of one minus rho over pi; at independence, point five six four two.
Last, the trap: uncorrelated does not mean independent. Roll two dice, let S be their sum and D their difference.
Covariance is linear in each slot, from step twenty-four. Expanding S with D, the cross terms cancel: the variance of die one minus the variance of die two, zero.
Yet a sum of two forces a difference of zero: chance one in thirty-six.
If they were independent it would be one in thirty-six times six in thirty-six: one in two hundred sixteen.
For a jointly normal pair, uncorrelated does give independent. Our build shows it for standard pairs: at rho zero, Y is just Z.
But beware a counterexample that is not one. X is standard normal, a new S is an independent fair plus or minus one, and Y equals S times X.
By symmetry Y is standard normal too. The covariance: X times Y is S times X squared, with average zero times one, so zero.
Yet the size of Y always equals the size of X, so they are dependent.
No contradiction: the pair is not jointly normal. X plus Y is exactly zero half the time, and a normal is never exactly zero with positive chance.

## 5. Back to the question

Back to the stocks. In the interview, say: build the second stock as half the first plus root three over two of an independent normal.
In the plane of those two independent normals, everything looks the same in every direction, so a probability is an angle.
The two half-planes are sixty degrees tilted, so the overlap wedge is one hundred twenty degrees out of three hundred sixty: a third.

## 6. Recap

A jointly normal pair with standard margins is rho X plus root one minus rho squared Z. Both up is one quarter plus arc sine rho over two pi.
At rho one half that is one third. Given X equals x, Y is normal with mean rho x and variance one minus rho squared.
A sum of jointly normal variables is normal, with variance Var X plus Var Y plus two Cov.
Uncorrelated does not mean independent in general, but for a jointly normal pair it does. Y equals S times X is the trap, and sum and difference of two dice a plain case.
The chapter seven drill has the wedge, conditional, sum, maximum and trap checked in code, a negative correlation to try, and a timed set.
