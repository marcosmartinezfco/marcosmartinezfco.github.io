# Conditional expectation and Markov chains

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. The question

You flip a fair coin until you get two heads in a row.
How many flips do you expect to make?
The wait has no fixed length, so guessing is hard.
The trick is to name the states, and write one equation for each.

## 2. Intuition

Draw one circle for each situation: a fresh start, one head in hand, and done.
A head from the start moves you to one head. A tail leaves you at the start.
From one head, another head ends the game. A tail sends you back to the start.
Here is one run. The token moves with each flip, until it reaches done.
The next step depends only on where you stand now. That is a Markov chain.

## 3. Derivation

Let E zero be the expected flips from the start, and E one the expected flips holding one head.
From the start, one flip is used. Then half the time you hold a head, and half the time you are back at the start.
So E zero equals one, plus a half E one, plus a half E zero.
From one head, one flip is used. Half the time you are done, and half the time you are back at the start.
So E one equals one, plus a half times zero, plus a half E zero.
Put the second equation into the first. E zero equals one and a half, plus three quarters of E zero.
So a quarter of E zero is one and a half. E zero is six, and E one is four.
That is first-step analysis: one equation per state, then solve.

## 4. Demonstration

Is six believable? Flip until two heads in a row, again and again, and keep the average.
Watch the running average. It wanders at first, then settles near six.
After three thousand runs, the average is close to six, as the equations say.
For longer chains, write the equations as a matrix: I minus Q, times e, equals one.
Heads then tails needs only four flips on average. Three heads in a row needs fourteen.
The same method solves gambler's ruin. Start with three pounds, bet one pound per flip, and stop at zero or ten.
Here is one walk. The fortune wanders until it hits a wall.
The chance of reaching ten pounds is three tenths. The expected number of bets is three times seven, twenty-one.

## 5. Back to the question

The question asked for the expected flips until two heads in a row. Name the states: the start, and one head.
Write one equation for each state, and solve them. The answer is six.
The usual follow-up asks for heads then tails, which takes only four.
Once you hold a head, more heads keep you holding it. A tail finishes the game.
Beware the race: flip until H H or H T shows up. Each wins half the time, because the next flip decides it.

## 6. Recap

First-step analysis: condition on the first step, then write one equation per state and solve.
A Markov chain forgets its past. The next step depends only on the current state.
Two heads in a row take six flips on average, heads then tails four, three heads fourteen.
For a chain, I minus Q times e equals one gives the expected steps from every state at once.
Gambler's ruin from three pounds to ten on a fair coin: win chance three tenths, expected bets twenty-one.
The page has the walk demo, and the notebook has the exercises.
