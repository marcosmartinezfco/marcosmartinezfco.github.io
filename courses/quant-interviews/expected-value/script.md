# Expected value

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. The question

A casino lets you pay four pounds to roll a die and keep the pounds shown.
Is it worth playing? Interviewers ask this to see whether you can price a game.
The first step is always the same: what does the game pay on average?
To answer, we first need the average of a die.

## 2. Intuition

Roll a fair die, and the faces one to six each turn up a sixth of the time.
Give each face a weight equal to its chance: one sixth each.
Now find the point where this row of weights balances.
It balances at three point five, a value the die never shows.

## 3. Derivation

Each face counts as its value times its chance.
One times one sixth, plus two times one sixth, and so on up to six times one sixth.
Add them: twenty-one over six, which is three point five.
That is the rule: multiply each outcome by its probability, and add up.
Load the die, so a six comes up half the time and the other faces share the rest. The balance point slides to four point five.

## 4. Demonstration

Now play the game many times, and keep the average payout so far.
A single play jumps anywhere from one to six.
The average so far settles close to three point five.
Each play costs four pounds, so the profit per play settles close to minus fifty pence.
The gap between the stake and the average payout is the loss.

## 5. Back to the question

Back to the casino. The die pays three point five on average.
The stake is four pounds, so the expected profit is three point five minus four.
That is minus zero point five: you lose fifty pence a game on average.
A game is fair when the expected profit is zero, so the fair price is three pounds fifty.

## 6. Recap

The expected value is the long-run average: each outcome times its probability, added up.
It need not be a value the game can actually produce.
Expected profit is the expected payout minus the stake, and a game is fair when it is zero.
Say the expected value first, then the spread.
The page has the loaded die and the running average, and the notebook has the exercises.
