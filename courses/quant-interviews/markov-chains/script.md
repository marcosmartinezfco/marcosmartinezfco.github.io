# Conditional expectation and Markov chains

**Learning targets.** After this video you can:
- write one equation per state for a waiting problem and solve it, to get the expected flips until two heads in a row;
- say what a Markov chain is: the next step depends only on the current state;
- compare patterns (HH takes 6 flips, HT 4, HHH 14) and state the gambler's ruin answers from £3 to £10.

**Concepts used.**
- Expected value, and averaging over cases by their chances: TAUGHT IN STEP 5 (expected-value).
- Working backwards: NAMED IN STEP 2, TAUGHT HERE. Checking by simulation: TAUGHT IN STEP 2 (interview-method).
- Independence of fair coin flips: TAUGHT IN STEP 1 (probability).
- Expected number of steps as a sum over the first step: TAUGHT HERE (first-step analysis).
- States, Markov chain, absorbing state (done): TAUGHT HERE.
- The matrix form (I minus Q) e equals one: TAUGHT HERE as notation only, shown for two heads as the same two equations stacked; matrix algebra is a later lesson and is not used.
- Gambler's ruin: three tenths TAUGHT HERE from a fair game keeping the average fortune at three (expected value, step 5); twenty-one, start times distance to the goal, TAUGHT HERE as a stated result worth remembering.
- A fair game: the expected change in fortune per bet is zero: TAUGHT HERE, from expected value.
- Fractions and solving two linear equations: ASSUMED (school maths).

**Thread.** The opening question is the wait for two heads in a row.
1. The question: a wait with no fixed length; the way in is to name the states and write one equation for each.
2. Intuition: draw the states and arrows; a run walks through them; the next step depends only on the current state, which is a Markov chain.
3. Derivation: one equation per state, then solve; this answers the question, six flips.
4. Demonstration: simulate to see six is right; then the same method on harder chains: the matrix form for two heads, the other patterns, and gambler's ruin with its own states picture.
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
Q holds the chances of moving between the unfinished states, and e the expected flips from each. For two heads, here it is.
Its two rows are exactly our two equations, and solving them gives six and four.
Heads then tails needs only four flips: once you hold a head, it is never lost. Three heads in a row needs fourteen.
One more chain: a gambler with three pounds bets one pound on each fair flip, and stops at zero or ten.
Each state is the fortune. A flip moves it up or down one pound, each with chance a half.
Here is one walk. The fortune wanders until it hits a wall.
The game is fair, so the average fortune stays at three. Ending at ten with chance w, or at zero, gives ten w equals three.
So the chance of reaching ten pounds is three tenths.
Worth remembering: bets equal the start times the distance to the goal, three times seven, since ten minus three is seven. That is twenty-one.

## 5. Back to the question

The question asked for the expected flips until two heads in a row. Name the states: the start, and one head.
Write one equation for each state, and solve them. The answer is six.
The usual follow-up asks for heads then tails, which takes only four.
Once you hold a head, more heads keep you holding it, and a tail finishes the game. So for this chain, E one is two, and E zero is four.
Beware the race: flip until H H or H T shows up. Each wins half the time, because the flip after the first head decides it.

## 6. Recap

First-step analysis: condition on the first step, then write one equation per state and solve.
A Markov chain forgets its past. The next step depends only on the current state.
Two heads in a row take six flips on average, heads then tails four, three heads fourteen.
For a chain, I minus Q times e equals one gives the expected steps from every state at once.
Gambler's ruin from three pounds to ten on a fair coin: win chance three tenths, expected bets twenty-one.
The page has the walk demo, and the notebook has the exercises.
