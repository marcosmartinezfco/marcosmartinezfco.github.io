# Conditional expectation and Markov chains

**Design**

**Learning targets.** After this video you can:
- write one equation per state for a waiting problem and solve it, to get the expected flips until two heads in a row;
- say what a Markov chain is: the next step depends only on the current state;
- compare patterns (HH takes 6 flips, HT 4, HHH 14) and state the gambler's ruin answers from £3 to £10.

**Concepts used.**
- Expected value, and averaging over cases by their chances: TAUGHT IN STEP 5 (expected-value).
- Working backwards and checking by simulation: TAUGHT IN STEP 2 (interview-method).
- Independence of fair coin flips: TAUGHT IN STEP 1 (probability).
- Expected number of steps as a sum over the first step: TAUGHT HERE (first-step analysis).
- States, Markov chain, absorbing state (done): TAUGHT HERE.
- The matrix form (I minus Q) e equals one: TAUGHT HERE as notation only, the same equations stacked; matrix algebra is a later lesson and is not used.
- Gambler's ruin results, three tenths and twenty-one: TAUGHT HERE as stated results, the notebook checks them by simulation.
- Fractions and solving two linear equations: ASSUMED (school maths).

**Thread.** The opening question is the wait for two heads in a row.
1. The question: a wait with no fixed length; the way in is to name the states and write one equation for each.
2. Intuition: draw the states and arrows; a run walks through them; the next step depends only on the current state, which is a Markov chain.
3. Derivation: one equation per state, then solve; this answers the question, six flips.
4. Demonstration: simulate to see six is right; then use the same method on harder chains (the matrix form, other patterns, gambler's ruin).
5. Back to the question: the answer six, the heads-then-tails follow-up, and the race trap.
6. Recap.

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. The question

You flip a fair coin until you get two heads in a row.
How many flips do you expect to make?
Some runs end quickly. Others take sixteen flips, so the wait has no fixed length.
The way in is to name the states you can be in, and write one equation for each.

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
Real questions have longer chains, so we stack the equations into one: I minus Q, times e, equals one.
Q holds the chances of moving between the unfinished states, and e holds the expected flips from each.
Heads then tails needs only four flips on average. Three heads in a row needs fourteen.
The same method handles gambler's ruin: start with three pounds, bet one pound per flip, and stop at zero or ten.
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
