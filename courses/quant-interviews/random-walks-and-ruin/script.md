# Gambler's ruin and martingales

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- name a martingale and say why a fair coin's fortune is one;
- find the chance of ruin and the mean length of a fair game between two walls, from the fortune and from its square minus the number of flips, and check that the fine print of step thirty-three holds;
- change one rule at a time: a biased coin, an unbounded house, walls on either side of the start;
- say why a fair walk gets ahead by one with probability one yet takes forever on average.

**Concepts used.**
- Fractions, a straight line through two points, the area of a rectangle, powers: ASSUMED (school maths).
- The restart equation and a first-step equation: TAUGHT IN STEP 1 (interview-method).
- The tail sum, and a wait for a first success of chance p lasting one over p on average: TAUGHT IN STEP 15 (waiting-times).
- Taking out what is known, and a mean given the past: TAUGHT IN STEP 31 (conditional-expectation).
- A stopping time: TAUGHT IN STEP 32 (random-sums).
- A fair game, "stopping keeps the mean", its three conditions (a rule that uses only the past, a finite expected duration, bounded steps) and the indicator proof for at most fifty-two changes: TAUGHT IN STEP 33 (fair-games).
- The name martingale and its definition, the square of the fortune minus the number of flips, the product of the biased coin, the stopped mean past bounded stops, ahead by one with probability one: TAUGHT HERE (steps thirty-three and thirty-two's debts, said as paid).

**Thread.**
1. The question: eight dollars against twelve on a fair coin; the chance of winning and the mean length. Two promises from step thirty-three are due on the way.
2. Intuition: the fortune is a fair game, so by step thirty-three the mean at the end is the start, and twenty times the chance is eight. That leans on three conditions, so we check them next.
3. Derivation: check the conditions, confirm the chance by first steps, find the length from the square minus the flips, pay the stopped-mean debt, then change the coin, because an interviewer will.
4. Demonstration: the exact game played out flip by flip, then the variants that change one rule each, and the walk that gets ahead by one.
5. Back to the question: the answer in the order you say it aloud.
6. Recap: the page's summary and where the rest is.

## 1. The question

You hold eight dollars and play a fair coin for one dollar a flip against someone who holds twelve, until one of you is broke.
What is your chance of ending with all twenty dollars, and how many flips does the game last on average?
The same kind of gambler's ruin is reported for Qube and HRT, on Glassdoor and a prep site. The rules here are the course's own.
Step thirty-three left two debts for this chapter: a proof of the stopped mean for games with no last flip, and that a fair walk gets ahead with probability one. We pay both on the way.

## 2. Intuition

Your fortune moves up one dollar or down one with equal chance, so from any amount its average next value is the amount you have now.
That is a fair game, as in step thirty-three. The proper name is a martingale: for a value we call M, the next one, given the past, averages to the current one.
The game stops when a wall is hit, at zero dollars or at twenty. Step thirty-three says that a fair game keeps its mean when it is stopped, under three conditions we check soon.
Take it for now. Then the mean fortune at the end is still eight. The end is twenty with some chance w, and zero otherwise.
So twenty times w is eight, and w is two fifths. Your chance is your share of the twenty dollars.
That settles the chance, if the three conditions hold. We check them, and then find the length, which needs a second fair game.

## 3. Derivation

The first condition: the rule uses only the past. The game ends when a wall is reached, and you see that happen as it happens.
The second: a finite expected duration. From any amount, twenty heads in a row reach the top wall, which has chance at least one over two to the twenty.
Cut the game into blocks of twenty flips. Each block ends it with chance at least two to the minus twenty.
So the number of blocks has a mean of at most two to the twenty, by step fifteen's one over p.
The game lasts at most twenty flips per block, so its mean length is finite.
The third: bounded steps. Each flip moves the fortune by exactly one dollar. All three hold, and the two fifths stands.
A first-step check agrees. Let h i be your chance of winning from i dollars.
One flip leads to i minus one or i plus one dollars, each with chance a half, so h i is the average of its two neighbours.
If every value is the average of its neighbours, the steps between neighbours are all equal, so the values lie on a straight line.
The line starts at zero at the zero wall, where you are broke, and ends at one at the twenty wall. So h i is i over twenty, and h eight is two fifths.
Solving all nineteen equations for the inner amounts by computer gives the same line.
Now the length. The fortune alone does not tell us, but its square does. Call the fortune S. After a flip the square is S plus X, all squared, where X is plus one or minus one.
Expand it: S squared, plus two S X, plus X squared. Given the past, S is known, so it comes out of the average, as in step thirty-one, and X averages zero.
So the middle term averages zero, and X squared is always one. The square rises by exactly one per flip on average.
So the square of the fortune minus the number of flips so far is a martingale. Stopped at a wall, after a number of flips we call T, it keeps its start: eight squared, sixty-four.
At the end the square is four hundred if you reached twenty, chance two fifths, and zero if you are broke. So its mean is one hundred sixty.
One hundred sixty minus the mean number of flips is sixty-four, so the mean number of flips is ninety-six.
In general it is i times N minus i, here eight times twelve: the area of a rectangle with the two stacks as its sides.
The steps of this second martingale are not one dollar. Inside the walls each change is two S X, at most two N, which is forty here. Still bounded.
Now the first debt, the stopped mean for a game with no fixed last flip. Stop at the wall or at flip n, whichever comes first.
That stop is bounded, by n. Step thirty-three's indicator proof added at most fifty-two changes; it works for any fixed number, so the stopped mean is the start.
Now let n grow. The stopped value tends to the value at the wall. We may take that limit inside the mean, which is a standard result of analysis that we use without proof.
It needs one bound: every stopped value stays within c times T of the start, where T is the number of flips and has a finite mean. For the fortune, c is one.
For the square minus the flips, c is forty here. So the conditions are enough, and the debt is paid.
But the interviewer will change the coin. Heads, up one, has chance p, and tails, down one, has chance q, which is one minus p.
Call r the ratio q over p. Then r to the power of the fortune S is a martingale, even though the coin is not fair.
After a flip it is r to the S plus one with chance p, and r to the S minus one with chance q.
Factor out r to the S: p r plus q over r is q plus p, which is one. So the next value averages r to the S.
Stop it at the walls, zero and N, starting from i. It ends at r to the N with chance w, and at one otherwise.
The three conditions hold again: the stop uses only the past, and r to the S stays between one and r to the N.
Blocks of N flips, each ending the game with chance at least p to the N, give a finite mean length.
So its mean is w r to the N plus one minus w, and by the stopped-mean rule that equals r to the i.
Solve for w: it is one minus r to the i, over one minus r to the N. As r tends to one, this tends to the fair case's i over N.
The fortune has a drift of p minus q per flip, so the fortune minus that drift times the number of flips is a martingale.
Same checks: steps at most one plus the drift, mean length finite. Stopped, its mean is i, so N w minus the drift times the mean length equals i.
So the mean length is N w minus i, over p minus q.

## 4. Demonstration

First, the question's own game, played out exactly. Start at eight, and spread the chance over the dollar amounts after each flip.
After ten flips the chance is still spread near eight. Only a sliver, about one percent, has reached the zero wall.
After forty, some has been absorbed at both walls, and what is left is flattening out.
After one hundred and fifty, about four fifths has landed at the walls, and their shares are still creeping up to their final values.
After a thousand flips, the chance at twenty is two fifths, and the chance at zero is three fifths, to three decimal places.
The mean length is the sum, over the flips, of the chance that the game is still on. That is the tail sum of step thirteen.
Add up those chances over the thousand flips: ninety-six, to the first decimal place. The two fifths and the ninety-six are confirmed.
Change one rule: the coin favours you, heads with chance two thirds. You hold two dollars and stop at zero or four.
Here r is one half. The chance is one minus one quarter, over one minus one sixteenth: four fifths.
The mean length is four times four fifths, minus two, over one third: eighteen fifths. With a fair coin, the same walls give one half and four.
Change another: a fair coin, starting at zero, with walls five below and five above.
Shift everything up by five: start at five, walls at zero and ten, so the mean exit time is i times N minus i, five times five, twenty-five flips, and each wall comes first with chance one half.
Walls three below and seven above shift to start three, walls zero and ten: three times seven, twenty-one flips, and the chance of the upper wall is three tenths.
Change the house: you hold three dollars and the other side has unlimited money. Heads has chance three fifths. What is the chance you are ever broke?
Put a wall at N. You reach it before zero with chance one minus r cubed, over one minus r to the N, where r is two thirds.
As N grows, r to the N goes to zero, so you escape with chance one minus r cubed. You are ruined with chance r cubed: eight twenty-sevenths.
Make the coin unfavourable: heads with chance two fifths. Now r is three halves, above one, so r to the N explodes and the escape chance goes to zero. Ruin has probability one.
Now the second debt. Put the walls at minus N and plus one, and start at zero: that is i equal to N, out of N plus one.
The chance to reach plus one first is N over N plus one. With N equal to ten, ten elevenths. The mean duration is ten times one, the distances to the two walls: ten.
Let the lower wall go off to minus infinity. Never getting ahead is no likelier than hitting minus N first, which is one over N plus one for every N.
So never getting ahead has chance zero: a fair walk gets ahead by one at some time with probability one.
That is the fact step thirty-three said chapter eleven would prove.
And the wait to get ahead lasts at least as long as the game with the lower wall, whose mean is N, for every N.
So the wait averages more than any N: infinite. That is step thirty-three's claim, and its argument now has the probability one it needed.

Now the debt from step thirty-eight. The bug on a line from zero to four took sixteen steps, and on a line from zero to six, thirty-six.
Its distance from zero is a fair walk that bounces off zero: it moves like the absolute value of a fair walk on minus n to n, and reaches n exactly when that walk hits a wall.
So the mean hitting time is n times n, which is n squared: sixteen is four squared, thirty-six is six squared. This pays step thirty-eight.

## 5. Back to the question

So what is your chance, and how long is the game? Say it in this order. Your fortune is a fair game, and the game ends at a wall, which keeps the mean at eight.
It ends at twenty or at zero, so twenty times the chance is eight: two fifths.
For the time, the square of the fortune minus the number of flips is fair too. Its start is sixty-four, so four hundred times two fifths minus the flips is sixty-four: ninety-six.
Name the fine print: the stop uses only the past, the mean length is finite, and the steps are bounded.

## 6. Recap

A martingale has the same mean at every time: the next value, given the past, averages to the current one.
A stop that uses only the past, with a finite mean duration and bounded steps, keeps the start as its mean.
A fair walk between zero and N from i wins with chance i over N and lasts i times N minus i flips on average, from the fortune and its square minus the flips.
A biased coin has the martingale r to the S, with r equal to q over p, giving the chance one minus r to the i over one minus r to the N.
Against an infinite house, ruin has chance r to the i when r is below one, and chance one when r is at least one.
A fair walk gets ahead by one with probability one, yet the wait averages forever: walls at minus N and plus one give N over N plus one and a mean of N, and chapter nine's two debts are paid.
The page adds the stock that is sold at zero and its expected peak, and the drill computes every number here.
