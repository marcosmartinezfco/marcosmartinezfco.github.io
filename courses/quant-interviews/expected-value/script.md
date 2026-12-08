# Expected value: pricing a game

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- say the fair value of a dice game before anything else: three four-sided dice paid by their sum are worth fifteen halves, paid by the highest, fifty-five sixteenths;
- explain why averages add, even for dependent payouts, by adding cell by cell, and price a highest die with the tail sum;
- price a function of a payout with LOTUS, and say why the average of g of X is not g of the average.

**Concepts used.**
- Outcomes as equally likely cells, and counting sixty-four of them: TAUGHT IN STEP 4 (counting).
- Chance as favourable over total, and the complement: TAUGHT IN STEP 5 (probability).
- Independent dice, whose chances multiply: TAUGHT IN STEP 9 (conditioning-traps), used for dice in STEP 10.
- A random variable, its PMF, and the "at most k" trick for a maximum (every die at most k): TAUGHT IN STEP 10 (random-variables, sections 2 and 3). Grouping outcomes that give the same value: STEP 10, section 4.
- The stopping values of chapter zero, the average of the larger of the roll and a number: TAUGHT IN STEP 2 (backward-induction, section 3).
- Expected value, fair value, a fair die's average, and the average of a times X plus b: TAUGHT HERE (section 2, one line each).
- Linearity, derived cell by cell, with or without independence: TAUGHT HERE (section 3).
- An indicator, one for "reached" and zero for "not": TAUGHT HERE in one line; STEP 14 (indicators) develops it.
- The tail sum and LOTUS, each derived: TAUGHT HERE (section 3).
- Variance: named only, a later chapter.
- Fractions and adding them: ASSUMED (school maths).

**Thread.**
1. The question: three four-sided dice, the fair value of the sum and of the highest. Two tools for those, then a third because follow-ups change the payout.
2. Intuition: the average payout, in one line each for the basics; do averages add? Test the idea on two dice as a grid.
3. Derivation: adding cell by cell proves linearity; the highest is not a sum, so cut a payout into "reached at least k" indicators for the tail sum; then LOTUS, a detour for follow-up payouts.
4. Demonstration: the tail sum on the highest of three dice, checked by listing all outcomes; a pointer to step eleven's primes question, which the next step opens with; LOTUS on a die that pays one over the face.
5. Back to the question: the two numbers, said aloud.
6. Recap: the page's summary, and where the practice is.

## 1. The question

Three four-sided dice. What is the fair value of their sum? And of the highest one?
Prep sites report this as a Jane Street London intern question, with no rules given.
So we state the rule: you are paid the number on the dice. The highest is our own extension.
Interviewers want the fair value first, said as a number, and the reasoning second.
That needs two tools, one for sums and one for a highest die. A third comes at the end, because follow-ups change the payout.

## 2. Intuition

A game's fair value is its average payout: each value times its chance, added up.
A fair four-sided die pays one, two, three or four, each with chance a quarter, so it averages two and a half.
A six-sided die averages three and a half. Paying twice the roll plus one averages twice that, plus one: eight.
Now the sum of three dice. Listing sixty-four outcomes works, but is there a shortcut: do averages simply add?
Test it on two dice. Here are the sixteen outcomes, the first die across and the second up, each cell showing the sum.

## 3. Derivation

The average adds each cell's payout times its chance, one sixteenth. Grouping cells with the same value gives value times chance, as in step ten.
Each cell pays x plus y, the first die's number plus the second's, so the total splits in two: the cells' x values, and the cells' y values.
Each x has a column of four cells, total chance a quarter, so the x part averages two and a half. The y part does the same, row by row.
So the sum averages two and a half plus two and a half, which is five.
That never needed equal cells: a column's total chance is the first die's own chance of x, however the cells inside it are shared.
Let the second die copy the first: only the diagonal cells remain, and their sums, two, four, six, eight, still average five.
That is linearity: the average of X plus Y is the average of X plus the average of Y, for any two payouts.
The highest die is not a sum of the dice, so linearity cannot price it. We must cut a payout into a sum another way.
Take a payout of three. It reaches at least one, at least two and at least three, but not at least four.
Write an indicator for each threshold: one if the payout reaches it, zero if not. A payout of three adds up to three ones.
So the payout is the sum of those indicators.
An indicator averages the chance of its event: one times that chance, plus zero times the rest.
By linearity, a whole-number payout averages the sum, over each threshold k, of the chance it is at least k. That is the tail sum.
Check on one fair six-sided die: six sixths, five sixths, down to one sixth, add to twenty-one sixths, which is three and a half.
The next step builds indicators properly. For a highest die we need one chance: that the highest is at least k.
It fails only when all three dice are below k. The dice are independent, so the chance of failing is k minus one over four, cubed.
So at least k has chance one minus that.
One more tool, because follow-ups change the payout: the average of a function g of the payout. The rule for it is LOTUS, the law of the unconscious statistician.
Each outcome pays g of its value. Outcomes with the same value x have total chance P of X equals x.
Each of them pays g of x, so the average is the sum over x of g of x times P of X equals x.
We never need the distribution of g of X.

## 4. Demonstration

Back to the highest of three four-sided dice. At least one is certain: sixty-four sixty-fourths.
At least two fails only if all three dice show one, so its chance is sixty-three sixty-fourths. At least three: fifty-six. At least four: thirty-seven.
The tail sum adds them: sixty-four, sixty-three, fifty-six and thirty-seven, over sixty-four. That is two hundred twenty over sixty-four, fifty-five sixteenths.
Check another way: the highest is at most k in k cubed outcomes, so it is exactly k in k cubed minus k minus one cubed: one, seven, nineteen and thirty-seven.
Weighting each value by its count gives one, fourteen, fifty-seven and one hundred forty-eight: the same two hundred twenty over sixty-four.
Step eleven's average number of primes is the next step's opening question.
Now LOTUS. A die pays one over the face.
The payouts are one, a half, a third, a quarter, a fifth and a sixth, each with chance a sixth.
Add them: forty-nine twentieths, over six: forty-nine over one hundred twenty, about zero point four zero eight.
One over the average face is one over three and a half: two sevenths, about zero point two eight six. Not the same.
The average of g of X is not g of the average. The gap for a square is the variance, a later chapter.
Chapter zero's stopping values were LOTUS, with g of x equal to the larger of x and a number.

## 5. Back to the question

Three four-sided dice. The sum: each die averages two and a half, so by linearity seven and a half.
The highest: the tail sum adds sixty-four, sixty-three, fifty-six and thirty-seven, over sixty-four: fifty-five sixteenths.
Said aloud: seven and a half, because each die averages two and a half; and three point four three seven five, by the tail sum.

## 6. Recap

Linearity: the average of a sum is the sum of the averages, with or without independence.
A highest or lowest die comes from the tail sum.
For a whole-number payout, the average is the sum over k of the chance that it is at least k.
LOTUS prices a function of a payout from the payout's own distribution, and the average of g of X is not g of the average.
For a game you play again and again, like the page's chips, say the fair value first, then ask for the stake limit and whether you may stop.
The page has no demo. It has the higher of two six-sided dice, a five-coin game priced by LOTUS, and the even and odd chips.
The chapter drill checks the three dice by listing and by the tail sum, and the five-coin game, and adds a timed set.
