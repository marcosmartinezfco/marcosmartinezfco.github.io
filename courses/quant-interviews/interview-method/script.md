# How to tackle an interview question

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Opening question.** "Flip a fair coin until the pattern heads heads or the pattern tails heads
appears. What is the chance that heads heads comes first?" Source, on screen only: Akuna Capital
trader rounds, reported on Glassdoor (thin evidence).

**The one idea.** A routine for any unseen puzzle, said out loud: restate, guess, small case, draw,
symmetry, work backwards, check. The coin race is its worked example; the broken stick is the one
extension, showing a move the coin race skipped (symmetry) and a different kind of drawing.

**Learning targets.** After this video you can:
- say the seven moves of the routine, in order, and say what each one is for;
- run them on the coin race and get one quarter, explaining why the guess of a half was wrong;
- pick the moves a new puzzle needs, as on the broken stick.

**Concepts used.**
- The seven-move routine: TAUGHT HERE.
- A pattern race (flip until one pattern appears; the first to appear wins): TAUGHT HERE.
- Two fair flips give four equally likely outcomes, each a half times a half: ASSUMED (school maths).
- A simulation as a check (play the game many times, count the share): TAUGHT HERE, as an idea only.
- Working backwards: NAMED ONLY, as the next video.
- A random break point as a point in a square, and a chance as an area there: TAUGHT HERE, in one
  line, for the extension only.
- Area of a right triangle: ASSUMED (school maths).

**Thread.**
1. The question: the coin race, and the promise: answer it, and leave with a routine for any puzzle.
2. Intuition: restate (what wins, when it stops), then guess out loud: the patterns look alike, so a
   half.
3. Derivation: small case, "when can heads heads win?" Only on heads heads at the very start; any
   tails means the next heads completes tails heads. Draw the four two-flip outcomes: one quarter
   against three quarters.
4. Demonstration: check by playing eight hundred races; the share sits near a quarter, so the guess
   was wrong and the check caught it. Then generalise: lay out what we did as a column (restate,
   guess, small case, draw, check), add the two moves this puzzle did not need (symmetry; work
   backwards, the next video), and say why the routine works: each move turns an unseen puzzle into
   a smaller one you can see, and saying it aloud lets the interviewer follow and correct you.
   Where it applies: probability puzzles, games you price, brainteasers.
5. Back to the question: the answer, the interview way: heads heads first with one quarter, tails
   heads three quarters, because any tails hands the race to tails heads. Extension: the broken
   stick, where the drawing is a square of break points and symmetry, skipped in the coin race,
   halves the work: one eighth,
   doubled, one quarter (the same number by coincidence, said in a clause).
6. Recap: the routine names the rule: restate, guess, try small, draw, use symmetry, work backwards,
   check, out loud. One closing line points to the page.

**Chapters.** 1 · The coin race · 2 · Small case · 3 · Check · 4 · The routine (the stick sits in
chapter 4).

**The general rule.** On screen as one column: restate → guess → small case → draw → symmetry →
work backwards → check, said out loud. Applies to probability puzzles, games you are asked to
price, and brainteasers.

**Numbers and where each is computed on screen.** A half times a half = one quarter, on the tree;
three outcomes of one quarter = three quarters; the simulated share of eight hundred races (seeded,
shown as a running count, said "close to a quarter"); stick: legs of a half, area a half times a
half times a half = one eighth, times two = one quarter.

**Cut to the page and drill.** The Alice and Bob dice race, its restart equation and the two-dice
rule change; the expected waits (four flips for tails heads, six for heads heads, fourteen for
heads heads heads); heads heads heads against tails heads heads and Penney's game; Jane Street's
advice (shown on screen as a source line at most, not read); the three interview problems; how to
drill and the two logs.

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
