# Sums and convolutions: draw until the total passes one

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "draw independent uniform numbers until the total passes one: how many draws on average?" with e, and say why: the chance of still going after n draws is one over n factorial;
- write the density of an independent sum as a convolution, read it off a picture for two uniforms (a triangle), and build the sum of n uniforms from it one draw at a time;
- add independent Poisson counts (rates add, and given the total one part is binomial) and independent normals (means and variances add), and find the density of two exponentials added.

**Concepts used.**
- The unit square for two independent uniforms, a chance as an area: TAUGHT IN STEP 1 (interview-method, the broken stick) and used again in STEP 23 (joint-distributions).
- Choosing k out of n: TAUGHT IN STEP 4 (counting).
- Conditional chance as "both over the given one": TAUGHT IN STEP 7 (conditioning). The law of total probability, adding over the ways something can happen: TAUGHT IN STEP 8 (bayes).
- Independent chances multiply: TAUGHT IN STEP 9 (conditioning-traps).
- The binomial and the check that its chances add to one by expanding a sum to the n: TAUGHT IN STEP 11 (binomial).
- The tail sum for a whole-number count (sum over k from one of the chance of being at least k): TAUGHT IN STEP 13 (expected-value). The wait to beat the first, whose tail terms one over n add up without limit: TAUGHT IN STEP 17 (iid-symmetry).
- The Poisson count and its formula, and merged desks adding rates (reached there by slices of a minute): TAUGHT IN STEP 15 (waiting-times).
- A density, area as chance, and the density as the slope of the CDF: TAUGHT IN STEP 16 (densities-and-uniform). The exponential tail e to the minus x: TAUGHT IN STEP 18 (exponential-and-waiting); its density is the slope of that CDF, said in line 48.
- The normal density phi and capital phi, and the statement that independent normals add their means and their variances, with the proof left for chapter eight: TAUGHT IN STEP 19 (normal-distribution), the proof is paid HERE.
- The average of a product of independent numbers is the product of the averages: TAUGHT IN STEP 20 (variance, the cross term).
- The moment generating function, the average of e to the t X: TAUGHT IN STEP 21 (moments-and-tails), which stated e to t squared over two for a standard normal; STEP 27 (change-of-variables) proves it by completing the square.
- The chance that two independent standard normals sum above two, point zero seven eight six, quoted without proof: STEP 26 (bivariate-normal). Explained HERE.
- The convolution formula, the density of a sum of uniforms, the corner volume one over n factorial, the sum of independent Poissons and the conditional binomial, the sum of independent normals by completing the square and by generating functions, the sum of two exponentials: TAUGHT HERE. That a generating function near zero determines the distribution is stated, with the book as proof.
- Induction, the series for e, the binomial theorem, completing the square, the antiderivative of s e to the minus s: ASSUMED (school maths).

**Thread.** The opening question is "draw uniforms until the total passes one: how many draws on average?".
1. The question: N is above n exactly when the first n draws total at most one, so the plan is to find the law of a sum.
2. Intuition: two draws are a point in the square; the sum is a diagonal cut, and the density of the sum is the width of the cut: a triangle.
3. Derivation: the width becomes a formula, the convolution; applying it one draw at a time gives the corner volume one over n factorial; the tail sum of step thirteen turns those into e.
4. Demonstration: a simulation agrees; then the same tool adds other independent things the interview asks about: Poisson desks, normals (paying step nineteen's promise) and two exponentials, the bridge to step twenty-nine.
5. Back to the question: the answer, said as in an interview.
6. Recap, and where the practice is.

## 1. The question

Draw independent uniform numbers between zero and one, one after another, and stop the first time the running total is above one.
Call the number of draws N: in this run, N is three. What is N on average? It is a classic puzzle, with a famous answer.
Write S n for the total of the first n draws. We keep going past n draws exactly when S n is still at most one.
So our plan is to find the chance that n uniform draws total at most one. That is the law of a sum, today's tool.

## 2. Intuition

Take two draws, X and Y. Together they are one point in the unit square, as in step one's broken stick, and a chance is an area.
Their sum is s along the diagonal line where x plus y equals s. We want the density of the sum at s: how much chance sits near that line.
Take a thin strip around the cut, of thickness d s. Its area is the width of the cut along x, times d s. So for two uniforms, the density of the sum is that width.
Slide the cut from the corner at zero to the corner at two. Its width grows like s up to one, then shrinks like two minus s: a triangle with its peak at one.
Above s equal one and a half, what is left is a corner triangle with legs one half: a half times a half times a half, one eighth. That is the chance that X plus Y is above one and a half.

## 3. Derivation

Now as a formula, for any independent X and Y. For the sum to be s with X near x, Y must be near s minus x.
The chance of that is the density of X at x times the density of Y at s minus x: independent chances multiply, step nine's rule.
Add over every x, by the law of total probability from step eight. The density of the sum is an integral: the convolution.
For two uniforms both densities are one wherever they are not zero, so the integral just measures the width of the cut: the triangle again.
Now n draws. The total of n plus one draws is S n plus one more uniform, so the same formula applies.
Claim: below one, S n has density s to the n minus one, over n minus one factorial. For n equal one that is one: a single uniform.
Add one more uniform, with s at most one. Its value s minus x is between zero and one for every x from zero to s, so its density there is one.
So the new density is the integral of the old one from zero to s: t to the n minus one over n minus one factorial gives s to the n over n factorial.
That is exactly the claim for n plus one, so by induction it holds for every n.
The same integral is also the area under the density of S n, up to s. So the chance that S n is at most s is s to the n over n factorial.
At s equal one: n draws total at most one with chance one over n factorial. One, a half, a sixth, a twenty-fourth, a hundred twentieth.
As a picture: below x plus y equals one, the corner of the square has area one half. In three dimensions the corner of the cube has volume one sixth, and in n dimensions one over n factorial.
Back to N. It is above n exactly when the first n draws total at most one. For n equal to zero, that is certain.
Step thirteen's tail sum: the average of a whole-number count is the sum of the chances of being at least k, for k from one; written from n equal zero, that is the chance it exceeds n.
Those chances are one over n factorial: one, one, a half, a sixth, a twenty-fourth, and so on.
Add them: that is the series for e, school maths. So N averages e, about two point seven one eight three.
Step seventeen's beat-the-first used the same tail sum, with terms one over n, which add up without limit. One over n factorial shrinks so fast that the sum is finite.

## 4. Demonstration

A seeded simulation of a million runs agrees: the average of N is two point seven two, within one hundredth of e.
Three more sums, same tool. First, counts. Desk A fills at rate one and a half a minute, and desk B at two and a half. What is the total in a minute?
For counts the integral becomes a sum. A total of n splits as k fills at A and n minus k at B, and independent desks multiply.
Each desk is Poisson, as in step fifteen: e to the minus the rate, times the rate to the k over k factorial. Write out the product.
The two e factors make e to the minus four. Multiply and divide by n factorial, and k factorial times n minus k factorial makes n choose k.
The sum over k is the binomial theorem, as in step eleven's check that binomial chances add to one: one and a half plus two and a half, to the n. That is four to the n.
So the total is Poisson four: rates add. The chance of no fills at all is e to the minus four, zero point zero one eight three.
Step fifteen reached Poisson five for merged desks by cutting the minute into slices. Here the convolution gives the same kind of result directly, with no limit.
Now suppose the total is three fills. The chance that desk A made k of them is both counts over the chance of the total, as in step seven.
The e factors cancel and the factorials leave n choose k: A is binomial, with n equal to the total and chance one and a half over four, three eighths.
For three fills, exactly one at A has chance three, times three eighths, times five eighths squared: two hundred twenty-five over five hundred twelve, zero point four three nine five.
Next, sums of normals. Step nineteen stated that independent normals add their means and their variances, and left the proof for chapter eight. Here it is.
Take two standard normals. The density of their sum is the integral of phi of x times phi of s minus x, with phi from step nineteen.
Add the exponents: x squared over two plus s minus x squared over two. Completing the square, that equals x minus s over two, squared, plus s squared over four.
The first part is a normal density in x, so its integral is a constant. What remains is e to the minus s squared over four, which is e to the minus s squared over two times two: variance two.
For general normals, use the generating function of step twenty-one, the average of e to the t X. For independent X and Y, e to the t times X plus Y is a product.
The average of a product of independent numbers is the product of the averages, as in step twenty's cross term. So independent sums multiply generating functions.
Write X as mu plus sigma Z. Its generating function is e to the mu t, times that of Z at sigma t, which step twenty-seven proved is e to sigma squared t squared over two.
Multiply two of them, for independent normals: the exponents add. That is the generating function of a normal with mean mu one plus mu two and variance sigma one squared plus sigma two squared.
A generating function that exists near zero determines the distribution. That is stated here, a theorem in the book. So the sum is normal: means add, variances add.
Two independent standard normals sum to variance two, so standard deviation root two.
Above two is root two deviations, so the chance is one minus capital phi of root two: zero point zero seven eight six, the number step twenty-six quoted.
Last, the bridge to the next step. Two independent exponential waits, rate one, have tail e to the minus x from step eighteen, so density e to the minus x: the slope of the CDF. What is the density of their sum?
The convolution runs x from zero to s. The two exponents add to minus s whatever x is, so the integrand is constant: e to the minus s, over a stretch of length s.
So the density is s e to the minus s. It is not exponential: it starts at zero, rises, then falls. It is the wait for two arrivals.
The tail beyond three: the antiderivative of s e to the minus s is minus one plus s, times e to the minus s. At three that leaves four e to the minus three, zero point one nine nine one.
Step twenty-nine builds the wait for the n-th arrival from this sum: the Gamma.

## 5. Back to the question

Back to the question: draw uniforms until the total passes one. How many draws on average? The answer is e.
Said aloud: N is above n exactly when the first n draws total less than one. That is a corner of the n-dimensional cube, volume one over n factorial.
Add the tails: one, one, a half, a sixth, and so on. That is e, about two point seven two draws.

## 6. Recap

The density of an independent sum is the convolution: an integral over x, and for counts a sum over k.
Uniform draws until the total passes one last past n draws with chance one over n factorial, so the tail sum is e.
Independent Poisson counts add their rates, and given the total, one part is binomial. Independent normals add means and variances: step nineteen's promise, paid.
Two rate-one exponentials add to s e to the minus s, the first step toward the Gamma of step twenty-nine.
The page has the worked variants and the interview problems, including the product of two uniforms. Chapter eight's drill, section two, rebuilds these sums in code with seeded simulations, and has the timed set.
