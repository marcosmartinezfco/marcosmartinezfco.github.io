# Work backwards from the end of the game

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- compute an expected value with the formula: each value times its probability, added up;
- price "roll a die, you may roll once more" by putting the best decision into the payout table;
- say why the extra roll adds value, and extend the table to three rolls by working backwards.

**Concepts used.**
- Probability of one face of a fair die, one sixth: ASSUMED (school maths).
- Expected value as a probability-weighted average, and the law of large numbers as the link to long-run averages: TAUGHT HERE (chapters 4 and 10 go deeper).
- The keep-or-roll-again rule, backward induction, V k and the stop-or-carry-on rule: TAUGHT HERE.
- American options and early exercise: NAMED ONLY, as a place the rule is used; taught in a later course.

**Thread.**
1. The question and the goal: what would you pay for a die with one re-roll?
2. Intuition: expected value, defined, computed with the formula in a table, checked by simulation.
3. Derivation: the decision rule, every outcome of two rolls in a grid, each row squeezed into its average (the "worth" column), four and a quarter, and why it beats three and a half.
4. Demonstration: three rolls with the same table; why the work starts at the end (backward induction); V k; the general rule, value = max(stop now, carry on), and where interviews use it.
5. Back to the question: the two answers.
6. Recap: best decision in each outcome then expected value; stop versus carry on; carry-on values from the end.

## 1. The question

You roll a die and are paid its face in pounds. You may roll once more, but then you must keep the second roll. What would you pay to play?
By the end you can price this game, say why the second roll adds value, and extend it to three rolls.
First we need one tool: expected value.

## 2. Intuition

Expected value is a weighted average: each possible payout, weighted by its probability.
Here it is as a formula.
A fair die shows each face with probability one sixth. So write each face, times one sixth.
Each row gives its share: one times one sixth is one sixth, two times one sixth is two sixths, and so on, up to six sixths.
Now add them: each row's term flies into one sum.
All six terms are sixths, so add the tops: one plus two, up to six, over six.
The tops add to twenty-one. Twenty-one sixths is three and a half.
That is the theoretical value. Now play: by the law of large numbers, the average of many rolls gets close to it. After ten thousand simulated rolls, it sits at three and a half.

## 3. Derivation

Now the second roll. You have rolled once and see a face. Should you keep it, or roll again?
If you roll again, you get a fresh die, and a fresh die is worth three and a half: the number we just computed.
So keep any face above three and a half, and roll again on a one, two or three.
What does that rule pay? List every way the game can go: first roll down the side, second roll across the top.
Roll a four, five or six and you keep it, so the second roll does not matter: the row pays that face, whatever comes next.
Roll a one, two or three and you roll again, so you are paid the second roll: one up to six, each with probability one sixth.
Now squeeze each row into its average: what that first roll is worth. The top three rows average three and a half.
The bottom rows pay the same number six times, so they are worth four, five and six.
Now average the worth column, one sixth per row.
Three rows of three and a half make three times three and a half.
That is ten and a half, and four, five and six make fifteen.
Twenty-five and a half over six is four point two five.
The game is worth four and a quarter, and the average line moves up.
Why more than three and a half? Compare the two columns row by row. The top three rows went up, and no row went down.
The second roll is an option: you use it only when it helps, so it can only raise the average.

## 4. Demonstration

Now three rolls. Put the new roll in front: if you roll again after it, you are playing the two-roll game, worth four and a quarter.
So the bar is higher: on this new first roll, keep only a five or six.
One to four are now worth four and a quarter each; five and six keep their face.
Average the new column.
Four rows of four and a quarter, plus five and six.
That is seventeen plus eleven.
Twenty-eight over six: about four point six seven.
Each extra roll adds less: the first one added three quarters, the next only five twelfths, about point four two.
Look at what we did: we solved one roll first, then put each new roll in front of it.
So the one-roll game is your last roll: one roll left, no second chance, so you take whatever comes up, worth three and a half.
Each number is what it is worth to stand at that roll and play well from there. The more rolls still to come, the more it is worth.
You play from left to right, but the numbers fill in from right to left, because each one needs the value of carrying on, which sits to its right. That is backward induction.
Count the rolls left, k. Then V k uses V k minus one: the value one roll later.
So V k is the larger of stopping with your roll and carrying on with V k minus one, averaged over the six faces.
And the rule is not about dice: whenever you can stop or carry on, the value is the larger of the two.
Interviewers use it for any game where you may stop: dice and card games, options you may exercise early, priced back from expiry, or when to exit a trade.

## 5. Back to the question

With two rolls, keep a four or more. The game is worth four and a quarter, so pay up to four pounds twenty-five.
With three rolls, keep a five or six on the first roll, then a four or more: fourteen thirds, about four point six seven.

## 6. Recap

So, to price a game with choices: put the best decision into each outcome, and take the expected value.
The best decision is the larger of stopping and carrying on.
And those values fill in from the end.
The page has a twenty-sided die and a pirate puzzle to try yourself, and the drill checks every number.
