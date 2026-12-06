# How to tackle an interview question

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. The question

Here is a classic puzzle. Break a stick of length one at two random points.
What is the chance that the three pieces make a triangle?
Before any algebra, there is a routine that works on puzzles like this one.
It has seven moves, and you say each one out loud.

## 2. Intuition

First, restate. The two break points are independent, and each is uniform along the stick.
A triangle needs every piece shorter than the other two together. The pieces add to one, so each must be under one half.
Second, guess before you calculate. One long piece seems common, so the answer is less than a half.
Third, try an extreme case. Break the stick twice near the same end, and one piece is almost the whole stick.
That makes no triangle. So triangles need the breaks spread out.

## 3. Derivation

Fourth, draw it. Every stick is a point in the unit square: the first break across, the second break up.
Every point is equally likely, so the probability is an area.
Fifth, look for symmetry. Take the first break to be the smaller one. The other half of the square is its mirror image.
The pieces are x, y minus x, and one minus y. Each one must be under one half.
That cuts out a triangle with corners at zero and a half, a half and a half, and a half and one.
Its area is one eighth. The mirror half adds another one eighth, so the probability is one quarter.

## 4. Demonstration

Seventh, check. Break eight hundred sticks at random, and plot each one as a dot.
Light up the dots that make a triangle. They fall inside the two triangles.
The lit share lands close to one quarter.
One quarter is below our guess of one half, and it agrees with the extreme case. The check passes.

## 5. Back to the question

Now an interview question. Alice and Bob take turns rolling a die, Alice first.
The first to roll a six wins. What is Alice's chance?
Guess first. Going first helps, so a little over a half.
Try an extreme case. If sixes were certain, Alice would win every time.
Sixth, a small case. Look at one round. Alice wins at once with chance one sixth.
Bob can win in the same round, with chance five over thirty-six.
Otherwise both miss, five sixths times five sixths, twenty-five over thirty-six, and the game starts over.
Call her chance a. Then a equals one sixth plus twenty-five over thirty-six times a.
Solving gives a equals six over eleven, about zero point five four five.
That is a little over a half, as guessed. The restart turned the whole game into one line.

## 6. Recap

Restate, guess, try an extreme case, draw, use symmetry, try small cases, and check. Out loud.
Many puzzles are an area in a square once you draw them.
A simulation is the quickest way to know your answer is right.
A game that restarts in the same state gives a one-line equation.
The page has the broken stick demo, and the notebook has the exercises.
