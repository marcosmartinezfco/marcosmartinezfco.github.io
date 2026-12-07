# Variance: the swing of a game and the square-root law

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- say how wide the swing of a game is: the variance as the average squared distance from the mean, computed by the shortcut "average of the square, minus the square of the average";
- add up the swing of independent plays: variances add, so a hundred plays swing by ten times one play, not a hundred times, and one payout doubled has four times the variance;
- find the variance of a binomial count, a Poisson count and a wait for the first success, and answer "the mean is fifty; is the edge safe?" with the standard deviation.

**Concepts used.**
- Average payout, the average of a function of a payout (LOTUS), linearity (the average of a sum is the sum of the averages): TAUGHT IN STEP 13 (expected-value). That video named one gap for a later chapter, "the average of g of X is not g of the average", saying that for a square the gap is the variance: this video pays that.
- The even and odd chips game: only on step 13's page, not in its video, so its rules are restated here.
- Independent draws, chances multiply: TAUGHT IN STEP 9 (conditioning-traps).
- The binomial, a count of independent yes or no tries: TAUGHT IN STEP 11 (binomial). An indicator and the binomial's average n times p: TAUGHT IN STEP 14 (indicators).
- The restart equation for a wait, the geometric average one over p, the thousand slices of a minute that give the Poisson with mean three: TAUGHT IN STEP 15 (waiting-times), which gave only their averages; their spreads are paid here.
- Step 19 (normal-distribution) said in one line that independent normal days add their variances and not their standard deviations, and that chapter six develops it, without a reason: this video gives the reason, for any independent payouts.
- Variance, standard deviation, the shortcut, scaling, the sum rule and the square-root law, the trap of doubling against adding, the binomial, geometric and Poisson variances: TAUGHT HERE.
- Reading a chance off a standard deviation (the central limit theorem, chapter ten) and dependent sums (covariance, chapter seven): named only, not used.
- Squares, square roots, expanding a bracket: ASSUMED (school maths).

**Thread.** The opening question is "a hundred rolls are worth fifty chips: how big is the swing, and is the edge safe?".
1. The question: the worth is only half the answer; we need the swing of one roll, then of a hundred.
2. Intuition: distances from the average cancel, so square them; the average square is the variance and its root the standard deviation.
3. Derivation: a shortcut from linearity; scaling; independence kills the cross term, so variances add and a hundred rolls swing like root a hundred; a trap on the way.
4. Demonstration: two thousand seeded games show the spread and the chance of ending behind; then a detour with the same tools: a follow-up game, then the counts and waits of earlier steps, whose spreads were left open.
5. Back to the question: the answer said as in an interview.
6. Recap, and where the practice is.

## 1. The question

A game from a prep site's Jane Street guide: roll a fair die. An even number wins three chips, an odd number loses two.
Each roll is worth half a chip, so a hundred independent rolls are worth fifty.
But how big is the swing of that total, and is the edge safe?
Step thirteen priced games by their average and left one gap for a later chapter: for a square, the average of g of X is not g of the average, and that gap is the variance.
This is the spread: we measure one roll, then add up a hundred.

## 2. Intuition

Put the two payouts on a line: three and minus two, each with chance a half. The average, a half, sits between them.
The swing is how far a payout lands from that average.
Three is two and a half above it, and minus two is two and a half below.
Average those signed distances and they cancel to zero, one above and one below. So square the distances first.
Squares are never negative, and a far payout counts for much more than a near one.
The variance is the average squared distance from the average. Here both squares are twenty-five over four, so the variance is twenty-five over four.
Squared chips are not chips.
The square root brings us back: the standard deviation, two and a half chips, is the swing of one roll.
Measuring distances needs the average first. A shortcut gets the variance from squares alone, and it will carry us to a hundred rolls.

## 3. Derivation

Call the average mu. Expand the square: payout minus mu, squared, is the payout squared, minus two mu times the payout, plus mu squared.
Now average each piece, by step thirteen's linearity.
Mu is a fixed number, so the middle piece is two mu times the average payout, which is mu again.
Two mu squared comes off and one mu squared goes on, leaving minus mu squared.
So the variance is the average of the payout squared, minus the square of the average.
Check it on the game. Squaring each payout gives nine and four, which average thirteen over two.
That is step thirteen's LOTUS: square each payout, then average.
Thirteen over two minus a quarter is twenty-five over four, the same as the distances gave. The standard deviation is five over two.
Two more facts lead to a hundred rolls. Adding a fixed amount to every payout moves the payouts and the average together.
So the distances do not change.
Multiplying every payout by a multiplies the distances by a, and so the variance by a squared.
Now add two payouts, X and Y. Write each as its average plus a distance: call the distances A and B, and square the sum.
The squared sum has the squared distance of X, the squared distance of Y, and a cross term:
twice the product of the two distances.
Average it. The first two pieces are the variances. For the cross term we need the average of a product.
When X and Y are independent, step nine's chances multiply, so the table of products factors.
The average of the product is the product of the averages. Here p of a and p of b are the chances of each distance.
Each average distance is zero: the average payout minus mu is zero. So the cross term is zero, and independent variances add.
Say independent every time. Without it the cross term stays, and chapter seven calls it covariance.
A hundred independent rolls have a hundred times twenty-five over four, six hundred twenty-five, so a standard deviation of twenty-five.
For n copies the variance is n times one copy's, and the standard deviation is root n times one copy's.
The average grows like n, the swing only like root n.
Step nineteen stated this for normal days without a reason. This zero cross term is the reason, and it holds for any independent payouts.
A warning: two dice added and one die doubled both average seven, but they do not swing alike.
One die squares to ninety-one over six on average, minus forty-nine over four: variance thirty-five over twelve.
Two independent dice add to thirty-five over six.
The doubled die is scaled by two, so its variance is four times thirty-five over twelve, thirty-five over three.
It copies its own error, so its variance is twice as big.

## 4. Demonstration

Now watch it. Here are two thousand seeded games of a hundred rolls, each one a final total, piled up by size.
The totals centre near fifty, and their sample standard deviation is about twenty-five. The square-root law holds.
A game ends behind when its total is below zero. Zero lies two standard deviations under the average, so we expect few.
With K even rolls, the total is three K, minus two times the hundred minus K: five K minus two hundred.
Behind means five K below two hundred, so fewer than forty even rolls in a hundred.
K is a binomial from step eleven.
Adding its chances for zero up to thirty-nine gives zero point zero one seven six, about one game in fifty-seven.
In the simulation, thirty-four of the two thousand games ended behind, one point seven percent. Close to that exact chance.
Reading that chance off the standard deviation alone needs the central limit theorem, in chapter ten.
That answers the opening game. The rest of this section is a detour with the same tools: a follow-up game, then the counts and waits of earlier steps, whose spreads were left open.
Change one rule: an odd roll loses three, not two. The average is now zero, and the variance is just the average square, nine.
So one roll swings by three and a hundred rolls by thirty. A fair game is not risk free.
Next, counts. An indicator with chance p is one or zero, so its square is itself, and its average square is p.
Its variance is p minus p squared, p times one minus p.
A binomial adds n independent indicators, from step fourteen, so its variance is n times p times one minus p.
A second game: flip five coins, win a dollar per head and lose a dollar per tail.
Call the score S. Its average is zero, so squaring the average tells us nothing.
LOTUS over the thirty-two outcomes does: twenty outcomes score plus or minus one, ten score plus or minus three, two score plus or minus five.
So their squares are one, nine and twenty-five.
The average square is twenty plus ninety plus fifty over thirty-two, which is five.
So the variance is five and the standard deviation two point two four. Check: with H heads, the score is twice H, minus five.
H is a binomial with variance five over four. Scaling by two multiplies it by four, which is five again.
The counts and waits of step fifteen only got their averages. Their spreads come from the same tools.
Step fifteen cut a minute into a thousand slices, each holding a fill with chance zero point zero zero three.
The count is a binomial of mean three.
Its variance is a thousand times zero point zero zero three times zero point nine nine seven: two point nine nine one.
Cut finer, since one minus p tends to one, and the Poisson with mean three has variance three.
For a Poisson the variance equals the mean.
If counts of fills have a variance far above their mean, the fills come in clumps and are not a Poisson stream.
Last, the wait for the first six. Its average is six, by step fifteen. Call the wait T. We need the average of T squared.
By the restart equation, with chance one sixth it is one roll.
Otherwise it is one plus a fresh wait, and that squares to one plus two T plus T squared.
Averaged, that is one, plus two times six, plus the average of T squared: thirteen plus the average.
So the average of T squared is one sixth, plus five sixths of thirteen plus itself.
Solving gives sixty-six, so the variance is sixty-six minus thirty-six, thirty.
The same steps with p in place of one sixth give one minus p over p squared.

## 5. Back to the question

Back to the chips. For one roll the squares average thirteen over two and the average is a half.
So the variance is twenty-five over four.
Assuming independent rolls, variances add: six hundred twenty-five for a hundred rolls, a standard deviation of twenty-five.
The edge of fifty is two standard deviations: real, but not certain. The exact chance of ending behind is one game in fifty-seven.
I would also ask the stake limit, since a swing of twenty-five chips matters against what you can afford to lose.

## 6. Recap

The variance is the average of the square minus the square of the average.
The standard deviation, its root, is back in the payout's units.
Independent variances add, so the swing of n independent payouts grows like root n. One payout doubled has four times the variance, not twice.
A binomial has n times p times one minus p, a geometric one minus p over p squared.
A Poisson has a variance equal to its mean.
After what is it worth, say how wide the swing is, and say that the pieces are independent.
Dependent sums wait for chapter seven, and reading a probability off a standard deviation for chapter ten.
The page has a demo of a die against a coin, and the interview problems.
The chapter drill, moments, rebuilds these with exact fractions and has the exercises and a timed set.
