# How to tackle an interview question

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- say the seven moves of the routine, in order, out loud, and run them on a coin race;
- solve a race between two coin patterns by looking at what can happen after the first flips;
- solve a game that restarts with a one-line equation, and change one rule of it in that equation.

**Concepts used.**
- The seven-move routine (restate, guess, small case, draw, symmetry, work backwards, check): TAUGHT HERE.
- Working backwards from the end: TAUGHT IN STEP 2 (the next lesson); this video only names it and defers it.
- A pattern race, and why a tails kills the chance of heads heads: TAUGHT HERE.
- Multiplying the chances of two flips, and counting what you do not want: ASSUMED (school maths; chapter 1 teaches them properly).
- "Any point equally likely" for a random break point, and probability as an area in a square: TAUGHT HERE, in plain words.
- A game that restarts gives an equation for the chance: TAUGHT HERE.
- Simulation as a check: TAUGHT HERE (an idea only; the drill runs it).
- Fractions, areas of triangles, solving a one-line equation: ASSUMED (school maths).

**Thread.**
1. The question: a firm-style coin race, and the routine that answers it; a stick and a dice race come after as variants.
2. Intuition: restate, guess and the small case show that heads heads can only win at the very start.
3. Derivation: a tree of the first two flips turns that into one quarter against three quarters.
4. Demonstration: move seven, check, plays eight hundred races and shows the guess of a half was wrong.
5. Back to the question: "does the routine carry over?" The stick and the dice race run it on puzzles that look nothing like coins, and the section closes by answering the opening question.
6. Recap: the routine, and what each puzzle taught.

## 1. The question

Flip a fair coin until the pattern heads heads, or the pattern tails heads, appears. What is the chance that heads heads comes first?
Questions like this are reported from trader interviews at Akuna Capital, on Glassdoor. The evidence is thin, so read it as the kind of question asked.
Do not start calculating. Start with a routine of seven moves, said out loud: restate, guess, small case, draw it, symmetry, work backwards, check. Working backwards is the next lesson.

## 2. Intuition

First, restate. A fair coin is flipped until one of the two patterns shows up, and the first pattern to appear wins.
Second, guess out loud. The two patterns look alike, so a half seems fair.
Third, try a small case. When can heads heads win? Only if the very first two flips are heads, heads.
If a tails ever shows up, the first heads after it completes tails heads. From then on, heads heads can no longer win.

## 3. Derivation

Fourth, draw it. After two flips there are four equally likely outcomes: heads heads, heads tails, tails heads, and tails tails.
Only heads heads is a win for heads heads. Each flip is a half, so its chance is a half times a half: one quarter.
In the other three outcomes, a tails has already appeared, so tails heads is certain to come first. That is the other three quarters.
So heads heads wins one quarter, and tails heads three quarters.

## 4. Demonstration

Symmetry and working backwards add nothing here, so skip to the seventh move: check. Play the race eight hundred times on a computer, and mark every race that heads heads wins.
Heads heads wins close to a quarter of the races. The guess of a half was wrong, and the check caught it.
Correcting yourself out loud is what interviewers want. Jane Street's own advice for its trading interviews: be methodical, communicate, correct your mistakes, and ask why.

## 5. Back to the question

Does the routine carry over? Try a puzzle with no coins. Break a stick at two random points. Do the three pieces make a triangle?
Restate: the pieces add to one, and a triangle needs each piece shorter than the other two together. So every piece must be under one half.
Draw it. Each stick is a point in a square: first break across, second break up, and every point is equally likely, so a chance is an area in this square.
Symmetry: take the first break, x, as the smaller. Each piece under a half means x under a half, the second break, y, over a half, and the gap, y minus x, under a half.
That cuts out a triangle of area one eighth. Its mirror image doubles it, so the chance is one quarter.
A third puzzle. Alice and Bob take turns rolling a die, Alice first, and the first six wins. What is Alice's chance?
Small case: one round. Alice wins it with one sixth. Bob wins only if Alice misses first: five sixths times one sixth, five thirty-sixths.
Both miss with five sixths times five sixths, twenty-five thirty-sixths, and the game restarts.
After a restart Alice is back where she began, so her chance is a again: a equals one sixth plus twenty-five thirty-sixths times a. So a is six elevenths, about zero point five four five.
Now change one rule: Bob rolls two dice, and a six on either wins. Only the restart term changes: both miss with five sixths times twenty-five thirty-sixths.
The rest of the equation stays, and a drops to thirty-six ninety-firsts, about zero point three nine six.
So, back to the opening question: heads heads comes first with probability one quarter, found by restating, guessing, a small case, a tree, and a check.

## 6. Recap

Say the routine out loud: restate, guess, small case, draw, symmetry, work backwards, check. A corrected guess still shows how you think.
A race between patterns is settled by what can happen after the first flips, not by how alike the patterns look.
A game that restarts in the same state gives a one-line equation.
Changing one rule of a solved problem is the usual follow-up. Change it in the equation.
The page has the broken stick demo and interview problems, and the drill has the exercises.
