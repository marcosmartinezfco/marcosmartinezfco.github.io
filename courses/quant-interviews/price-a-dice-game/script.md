# Price a dice game

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- price a dice game with one re-roll, "re-roll the lower die at three or less, about eight point two four", and say how much one game swings, about two point three;
- make a market on it: a bid and an ask around the fair value, the chance of ending a hundred trades behind, the requote after a die is revealed, and why a spread must cover more than noise;
- answer an interviewer's rule change in one line: a cost per re-roll, eight-sided dice, a second re-roll.

**Concepts used.**
- Restate, guess, check by simulation: TAUGHT IN STEP 1 (interview-method). Work backwards, "a fresh try is worth the value of the game that is left": TAUGHT IN STEP 2 (backward-induction).
- Thirty-six equally likely pairs of dice: TAUGHT IN STEP 5 (probability). The grid, "at most k" for a maximum, and k squared over thirty-six: TAUGHT IN STEP 10 (random-variables).
- Linearity and the tail sum, the sum over k of the chance of at least k: TAUGHT IN STEP 13 (expected-value).
- Standard normal chances: TAUGHT IN STEP 19 (normal-distribution). Its one percent point, two point three two six, is not in that step; it is stated here as a table value.
- Variance as the average square minus the square of the average, two plain dice at thirty-five over six, variances of independent plays add, standard deviation grows like root n: TAUGHT IN STEP 20 (variance).
- The average given a revealed piece, and the next quote: TAUGHT IN STEP 31 (conditional-expectation). The quote is a fair game: TAUGHT IN STEP 33 (fair-games).
- Mean, standard deviation and the normal for a sum of many independent pieces: TAUGHT IN STEP 37 (central-limit-theorem).
- A symmetric walk between two walls, mean exit time the product of the distances: TAUGHT IN STEP 40 (random-walks-and-ruin).
- A bid, an ask and a spread; one trade at a time against a stranger: TAUGHT HERE, in plain words.
- Fractions, squares and roots: ASSUMED (school maths).

**Thread.** The opening question is the interview itself: "what would you pay, make me a market, now I change a rule".
1. Goal: the game, the three asks, and the plan to answer them with the tools of the first block.
2. Method, price: backward induction says which die to re-roll; the grid of thirty-six pairs gives the two averages that add up to the price, which a check confirms.
3. Method, swing: a price is half the answer, so the variance gives the swing, which the market needs.
4. Method, market: the swing sets how much noise a spread must pay for; then the first die is revealed and the quote moves.
5. Result: the spread must also cover an informed trader, and the inventory limit; then the three rule changes, each one input of the same function.
6. What it means: the answer in the order you say it aloud, and the step that used each tool.

## 1. Goal

You roll two fair dice and are paid the sum, in pounds. You may pick one die and re-roll it once, keeping the new value.
What would you pay to play? Then make me a market on it. Then I change a rule.
Dice games with changing rules are reported on prep sites and Glassdoor for Jane Street, and a market on two dice for Citadel Securities. The reports give no rules, so these rules are ours.
This is the finale of the first block, so it uses its tools, and says which step each one comes from.
We want a price you can defend, a quote you can survive, and a one-line answer to each rule change.
Start as step one's routine says: restate, and guess. Two dice, pay the sum, one re-roll of one die.
Two plain dice are worth seven, so the guess is a bit more. The check comes after the price.

## 2. Method

Work backwards, as in step two: a fresh die is worth three and a half, so a die you re-roll is worth three and a half.
You can only re-roll one die, and a die showing v gains three and a half minus v on average, most for the lower. So re-roll the lower, only on a one, two or three. The higher die is kept.
So the payout, X, is worth the higher of the two dice, A and B, plus the lower die, or three and a half if that is more. Call that second part L.
To average them we need chances. Step five's thirty-six pairs are equally likely, so lay them out as a grid: first die across, second up.
The higher die is at most k when both are, a k by k corner: k squared cells, as in step ten. At most three is nine cells.
Step thirteen's tail sum adds, over k, the chance the higher is at least k. That is thirty-six minus the corner below it, over thirty-six.
The corners below hold zero, one, four, nine, sixteen and twenty-five cells, so the tops are thirty-six, thirty-five, thirty-two, twenty-seven, twenty and eleven.
So the higher die is worth one hundred sixty-one over thirty-six on average, about four point four seven.
For the lower die, write each cell's lower value. The lower die is exactly k on an L-shaped layer of thirteen minus two k cells: eleven, nine, seven, five, three, one.
Lower at most three covers twenty-seven cells, and there L is three and a half.
Otherwise the lower is a four, five or six, on five, three and one cells: four times five, plus five times three, plus six times one, over thirty-six.
So L averages three and a half times twenty-seven thirty-sixths, which is twenty-one eighths, plus forty-one thirty-sixths: two hundred seventy-one over seventy-two.
Add the two averages. The price is one hundred sixty-one over thirty-six plus two hundred seventy-one over seventy-two: five hundred ninety-three over seventy-two, about eight point two four.
Now check, the last move of step one's routine. Listing all thirty-six pairs and trying every option on each gives five hundred ninety-three over seventy-two.
A million simulated games land within one hundredth of eight point two three six.
A price is half the answer; the other half is the swing, and the market will need it. Step twenty's shortcut: the average square minus the square of the average.
Worked exactly over every outcome, the variance is twenty-six thousand four hundred twenty-three over five thousand one hundred eighty-four, about five point one oh.
Its square root, the standard deviation, sigma, is about two point two six pounds. Here is the payout, two to twelve, against two plain dice, whose variance is thirty-five over six from step twenty.
The re-roll buys eighty-nine over seventy-two, about one point two four pounds of price, and it cuts the swing, because it cuts off the low payouts.
Say it aloud: re-roll the lower die at three or less, the price is about eight point two four, and one game swings about two point three.
Now the market. A market is two prices: a bid, where you will buy the game, and an ask, where you will sell it.
Put them either side of the fair value m, five hundred ninety-three over seventy-two: bid m minus h, ask m plus h. The half-width h is your pay for trading.
The counterparty is a stranger with no information. They sell to you at your bid or buy from you at your ask, with equal chance, one unit, each trade a fresh game, settled when it is rolled.
If you buy at the bid you pay m minus h and collect the payout: you net h plus the payout minus m.
If you sell at the ask you collect m plus h and pay the payout: you net h plus m minus the payout.
So each trade nets h plus or minus the payout's distance from m. The sign is the direction of the trade, independent of the payout, so the noise has mean zero and variance sigma squared, the game's variance.
After n trades, the means add and the variances add, as in step twenty: the mean is n times h, and the standard deviation is sigma root n.
By step thirty-seven's central limit theorem, the net profit is close to normal. That makes this a normal approximation, not an exact value.
Take h equal to one half and a hundred trades. The mean is fifty, and the standard deviation is sigma, two point two five seven seven, times ten: twenty-two point five eight.
A net loss is a profit below zero, which is two point two one four seven standard deviations below the mean. Step nineteen's normal gives chance zero point zero one three four, about one point three percent.
A seeded simulation of twenty thousand sessions agrees to within half a percentage point.
To lose only one time in a hundred, the mean n h must sit z standard deviations above zero, for the right z. So h is z times sigma over root n.
Step nineteen's table had one point six four five for five percent; the same table gives two point three two six, the point with one percent of the normal above it.
So h is two point three two six times two point two five seven seven, over ten: point five two five.
You earn h per trade on average. The spread pays for the noise, not for being right.
Now the interviewer reveals the first die. The fair value becomes the average given that die, which is step thirty-one's conditional expectation.
Given a six, the six stays and the other die plays step two's two-roll game, worth seventeen over four: six plus seventeen over four is ten and a quarter.
Given a one, you re-roll it, so three and a half plus the other die's three and a half: seven.
The same way for each first die gives seven, forty-three sixths, fifteen halves, thirty-three quarters, thirty-seven quarters and forty-one quarters.
Their average is five hundred ninety-three over seventy-two, so the next quote is a fair game, as in step thirty-three: on average, you quote where you quoted before.
The move is not symmetric. A six lifts the fair value by one hundred forty-five over seventy-two, about two point oh one; a one lowers it by eighty-nine over seventy-two, about one point two four.

## 3. Result

The spread must cover more than noise. This is a taste of the next block, not a model: someone who sees the first die trades whenever the requote is more than h from your quote.
Your expected loss per such arrival, with a symmetric quote, is two hundred fifty-seven over four hundred thirty-two at h equal to one half.
It is two ninths at h equal to one, and thirty-seven over four hundred thirty-two at h equal to one and a half.
Nobody informed can profit once h is at least one hundred forty-five over seventy-two, about two point oh one. That is the biggest move, and it is wider than the noise alone suggests.
Then the inventory limit. Buys and sells are equally likely and the position may not pass five either way, so it is a symmetric random walk, as in step forty.
Step forty's walls give an average of five times five: twenty-five trades to reach plus five or minus five, and plus five comes first with chance a half.
So within a hundred trades the position reaches a limit about ninety-nine times in a hundred.
Now the interviewer changes a rule. Each change moves one input of the same backward induction. First: each re-roll costs one pound.
A fresh die is now worth three and a half minus one, which is two and a half. So re-roll a one or a two only. The price is ninety-one over twelve, about seven point five eight.
Second: the dice have eight sides. A fresh die is worth four and a half, so re-roll the lower die at four or less. The price is three hundred forty-one over thirty-two, about ten point six six.
Third: you may re-roll up to twice, one die each time. Work backwards, as in step two. After one re-roll you are in the one-re-roll game, whose value we already know for any pair.
So re-rolling now is worth the average, over the new face, of the one-re-roll game on the kept die and the new one. Each pair takes the larger of its sum and that, re-rolling whichever die gives more.
The price is twelve ninety-five over one hundred forty-four, about eight point nine nine, against eight point two four.
One function gives all three prices, and listing every pair confirms each.

## 4. What it means

Ask what the interviewer wants before the roll, and restate the rules. Say the price and the swing together: fair value eight point two four, swing two point three.
For a market, say the fair value, the width and what trade would change it.
Over a hundred trades the spread has to cover twenty-three pounds of noise, so half a pound each way loses one point three percent of the time.
If someone can see a die, I quote wider. And after any reveal, I requote: the new fair value is the average given what I now know.
A rule change costs one line: ninety-one over twelve, three hundred forty-one over thirty-two, twelve ninety-five over one hundred forty-four.
Backward induction gave the rule, the grid and the tail sum the price, variance the swing, the central limit theorem the quote, conditional expectation the requote, and the walk the limit.
Chapters seven and eight are not used here. The first mock, the next step, is where they come back, and the adverse-selection model is a topic of the market-making lessons that follow.
