# How to tackle an interview question

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- say the seven moves of the routine, in order, out loud;
- solve the broken stick puzzle by drawing it as an area in a square;
- solve a game that restarts, like Alice and Bob's dice game, with a one-line equation.

**Concepts used.**
- The seven-move routine: TAUGHT HERE (sections 2 and 3, applied again in section 5).
- Probability as a count or an area of equally likely cases: TAUGHT IN STEP 1 (counting pairs), extended HERE to area.
- Independent events and multiplying chances: TAUGHT IN STEP 1.
- "Any point equally likely" for a random break point: TAUGHT HERE, in plain words.
- Probability as an area in a square, and symmetry cutting the work in half: TAUGHT HERE.
- A game that restarts gives an equation for the chance: TAUGHT HERE.
- Simulation as a check: TAUGHT HERE (an idea only; the notebook runs it).
- Fractions, areas of triangles, and solving a one-line equation: ASSUMED (school maths).

**Thread.**
1. The question: what do you do with a puzzle you have never seen? A stick puzzle is the example, a dice game the second test; the routine is the answer.
2. Intuition: moves one to three (restate, guess, extreme case) set the target on the stick before any algebra.
3. Derivation: moves four and five (draw, symmetry) turn the stick into an area.
4. Demonstration: move six is deferred out loud to the second puzzle, and move seven (check) tests the answer with a simulation.
5. Back to the question: the same routine, on a puzzle that looks nothing like the stick, solves it with moves two, three and six; so the routine, not the trick, is what carries over.
6. Recap: the seven moves, and what each puzzle taught.

## 1. The question

An interviewer hands you a puzzle you have never seen. What do you do?
Here is one. Break a stick at two random points. What is the chance that the three pieces make a triangle?
Before any algebra, there is a routine that works on puzzles like this one. It has seven moves, and you say each one out loud.
We will run it on the stick first, and then on a second puzzle that looks nothing like it.

## 2. Intuition

First, restate. The two break points are independent, and each can land anywhere along the stick, all places equally likely.
A triangle needs every piece shorter than the other two together. The pieces add to one, so each must be under one half.
Second, guess before you calculate. One long piece seems common, so the answer is less than a half.
Third, try an extreme case. Break the stick twice near the same end, and one piece is almost the whole stick.
That makes no triangle. So triangles need the breaks spread out.

## 3. Derivation

Fourth, draw it. Like the grid of pairs in step 1, every stick is a point in a square: first break across, second break up.
Every point is equally likely, so instead of counting pairs, the probability is an area.
Fifth, look for symmetry. Take the first break to be the smaller one. The other half of the square is its mirror image.
The pieces are x, y minus x, and one minus y. Each one must be under one half.
That cuts out a triangle with corners at zero and a half, a half and a half, and a half and one.
Its area is one eighth. The mirror half adds another one eighth, so the probability is one quarter.

## 4. Demonstration

Move six, small cases or working backwards from the end of a game, waits for the second puzzle. Seven, check: break eight hundred sticks at random, and plot each as a dot.
Light up the dots that make a triangle. They fall inside the two triangles.
The lit share lands close to one quarter.
One quarter is below our guess of one half, and it agrees with the extreme case. The check passes.

## 5. Back to the question

Now the second puzzle: no drawing needed, but the routine still carries over. Alice and Bob take turns rolling a die, Alice first.
The first to roll a six wins. What is Alice's chance?
Guess first. Going first helps, so a little over a half.
Try an extreme case. If sixes were certain, Alice would win every time.
Sixth, a small case. Look at one round. Alice wins at once with chance one sixth.
Bob can win in the same round, with chance five over thirty-six.
Otherwise both miss, five sixths times five sixths, twenty-five over thirty-six, and the game starts over.
Starting over is the key. Call Alice's chance a. Then a equals one sixth plus twenty-five over thirty-six times a.
Solving gives a equals six over eleven, about zero point five four five.
That is a little over a half, as guessed. The restart turned the whole game into one line.

## 6. Recap

So faced with a puzzle you have never seen, run the seven moves: restate, guess, extreme case, draw, symmetry, small cases, check. Out loud.
Many puzzles are an area in a square once you draw them.
A simulation is the quickest way to know your answer is right.
A game that restarts in the same state gives a one-line equation.
The page has the broken stick demo, and the notebook has the exercises.
