# The multinomial: counts that must add up

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- write the chance of any set of counts from many independent trials that land in several categories (the multinomial), and see that each count alone is a binomial;
- show that two counts of the same trials have covariance minus n times p one times p two, by indicators, and turn it into a correlation, here minus one fifth for sixes and ones in sixty rolls;
- say what one count tells you about another: given the sixes, the ones are a smaller binomial with a lower average.

**Concepts used.**
- Choosing k positions out of n, and n choose k: TAUGHT IN STEP 4 (counting). Choosing in turn and multiplying the choices: TAUGHT IN STEP 4.
- Independent rolls, so chances multiply: TAUGHT IN STEP 9 (conditioning-traps). "Given" something, a chance inside a smaller world: TAUGHT IN STEP 7 (conditioning).
- The binomial, a count of independent yes or no tries: TAUGHT IN STEP 11 (binomial). A count as a sum of indicators, and an indicator's average is its chance: TAUGHT IN STEP 14 (indicators).
- The variance of a binomial count, n times p times one minus p: TAUGHT IN STEP 20 (variance).
- Covariance as the average of a product minus the product of the averages, correlation as covariance over both standard deviations, covariance being linear in each argument, and the variance of a sum or difference with its covariance term: TAUGHT IN STEP 24 (covariance-and-portfolios), recalled in a line here. The hat matches of that step use the same indicator move; this video does not rely on them.
- The multinomial chance, the covariance of two counts, the correlation of two counts, lumping, and the conditional law of one count given another: TAUGHT HERE.
- Square roots, fractions and decimals: ASSUMED (school maths).

**Thread.** The opening question is "sixty rolls of a fair die: how are the number of sixes and the number of ones related? Give the covariance and the correlation."
1. The question: guess the sign first; the plan is the joint law of the counts, then the covariance by indicators, then what one count tells about the other.
2. Intuition: the sixty rolls are shared, a six is never a one, so the counts fight; to say how hard, we need the joint law of all the counts.
3. Derivation: the multinomial chance by counting orders; each count is binomial; then the covariance from indicators, the correlation, and the conditional law (which the demonstration checks).
4. Demonstration: two hundred thousand seeded runs show the lean and the conditional averages; then a detour, because follow-ups change one rule: three unequal categories, and a difference of two counts.
5. Back to the question: the answer said as in an interview.
6. Recap, where the practice is, and what comes next.

## 1. The question

You roll a fair die sixty times. How are the number of sixes and the number of ones related?
Give the covariance and the correlation. Every face has chance one sixth, and the rolls are independent.
Call the counts N six and N one. If N six comes out high, do you expect N one to be high or low?
Covariance, from step twenty-four, is the average of the product of the two counts, minus the product of their averages.
Our plan: the joint law of all the counts, then the covariance by indicators, then what one count tells us about the other.

## 2. Intuition

Write the sixty rolls in a row. Each roll lands on exactly one face, so each square gets one colour.
Here is one seeded run: fifteen sixes in peach, seven ones in lavender, and the other faces grey.
Each count alone averages sixty times a sixth, ten. That is step eleven's binomial: a six or not, sixty times.
But the counts share the sixty rolls, and a roll that is a six is never a one.
So when the sixes run high, fewer rolls are left for the ones. One run proves nothing, but we expect a negative covariance.
To say how negative, we first need the joint law of all the counts together: the multinomial.

## 3. Derivation

Take twelve rolls and ask for every face exactly twice. We count orders, as the binomial did.
One particular order, one, one, two, two and so on, has chance one sixth twelve times over, since the rolls are independent.
How many orders? Choose which two of the twelve rolls are ones, sixty-six ways, then which two of the other ten are twos, forty-five.
Then twenty-eight, fifteen, six and one for the remaining faces. Multiplying the six choices gives seven million four hundred eighty-four thousand four hundred.
Written out, the choices telescope into twelve factorial over two factorial, six times over.
The chance is that count of orders, over six to the twelve: zero point zero zero three four three eight.
In general, n independent trials fall in categories with chances p one up to p k, giving counts N one up to N k.
For counts n one up to n k that add up to n, the chance is n factorial over their factorials, times each p to its own count.
That is the multinomial: the binomial's coefficient, for more than two categories.
Lump the other categories into not this one, and a single count is binomial.
The sixes have mean ten and variance twenty-five thirds, from step twenty.
Now the covariance. Give each roll i two indicators, as in step fourteen: I i one is one if the roll is a one.
And I i six is one if it is a six.
Then N one adds the first kind over the rolls, and N six adds the second.
Covariance is linear in each argument, so Cov of N one and N six is a sum over all sixty times sixty pairs of rolls.
Two different rolls are independent, so their covariance is zero. Only the sixty pairs with the same roll survive.
On a single roll, a one and a six cannot both happen, so the product of the two indicators is always zero.
So the covariance of that pair is zero, minus the product of the averages: a sixth times a sixth, minus one thirty-sixth.
Sixty pairs, each minus one thirty-sixth: the covariance is minus sixty over thirty-six, minus five thirds.
In general, for two counts of n trials, it is minus n times p one times p two.
The correlation divides by both standard deviations. The variances are each twenty-five thirds, so minus five thirds over twenty-five thirds is minus one fifth.
In general, the n cancels between the covariance and the two standard deviations.
The correlation is minus the square root of p one p two, over one minus p one times one minus p two.
With only two categories, p two is one minus p one, and the correlation is exactly minus one: heads and tails are perfectly opposed.
One more fact, for the follow-ups. Given m sixes, say which m rolls they are.
The other rolls are still independent, each a fair roll known not to be a six: uniform on the five other faces.
So given m sixes, the number of ones is binomial, with sixty minus m tries and chance one fifth.
Its average is sixty minus m over five, which falls by a fifth for every extra six.

## 4. Demonstration

Now check it. Take two hundred thousand seeded runs of sixty rolls.
Each run puts a dot at its number of sixes across and its number of ones up.
The cloud leans down to the right, and its centre sits at ten sixes and ten ones.
Its sample covariance is about minus one point six seven, and its sample correlation about minus zero point two zero.
Now slice the cloud. For each count of sixes, take the average number of ones among the runs with that many sixes.
Those averages fall along the line sixty minus m over five, the conditional average we derived.
Take m equal to twenty: the other forty rolls make the ones binomial with forty tries and chance one fifth.
The mean is eight and the variance is six point four.
So twenty sixes squeeze the ones from an average of ten down to eight. That is the negative correlation, seen directly.
That answers the opening question. Follow-ups change one rule, so the rest of this section is a detour with the same tools.
First, three categories with unequal chances. Ten trading days, each up, down or flat, with chances a half, three tenths and a fifth.
Five up, three down, two flat: ten factorial over five, three and two factorials gives two thousand five hundred twenty orders.
Times a half to the fifth, three tenths cubed and a fifth squared, that is a chance of zero point zero eight five zero five.
The correlation of the up and down counts is minus the square root of point five times point three, over point five times point seven.
That is minus zero point six five four seven.
Much stronger than the dice: up and down take four fifths of the days, against a third for sixes and ones.
Second, a different question on the dice. Twelve rolls: what is the standard deviation of sixes minus ones?
Each count now has variance twelve times a sixth times five sixths, five thirds, and the covariance is minus twelve over thirty-six, minus a third.
The variance of a difference is the two variances minus twice the covariance.
Five thirds plus five thirds plus two thirds is four, so the standard deviation is two.
Check it roll by roll: a roll adds plus one, minus one or zero, with variance a third, and twelve independent rolls make four.

## 5. Back to the question

Sixty fair rolls: each count has mean ten and variance sixty times a sixth times five sixths, twenty-five thirds.
On one roll, a one and a six cannot both happen, so the product of their indicators is zero.
The covariance of that pair is minus a sixth times a sixth.
Add over sixty rolls: minus sixty over thirty-six, minus five thirds. Divide by twenty-five thirds, and the correlation is minus one fifth.
The two counts fight for the same rolls, so one being high makes the other lower; given twenty sixes, the ones average eight, not ten.

## 6. Recap

The multinomial chance is n factorial over the product of the factorials, times each p to its own count, and each count alone is binomial.
Two counts of the same trials have covariance minus n times p one times p two.
Sixty rolls give minus five thirds, and a correlation of minus one fifth.
Lump categories to get a binomial or a smaller multinomial, and given one count the rest is a smaller multinomial.
The page has no demo. It has three interview problems: sixes and ones, two ones and two twos in six rolls, and sixes minus ones.
The chapter drill, joint distributions, rebuilds these in code, with exercises and a timed set.
Next comes the bivariate normal: two returns that are jointly normal, and the chance that both are up on the same day.
