# How to tackle an interview question

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Opening question.** "Flip a fair coin until the pattern heads heads or the pattern tails heads
appears. What is the chance that heads heads comes first?" Source, on screen only: Akuna Capital
trader rounds, reported on Glassdoor (thin evidence).

**The one idea.** A routine for any unseen puzzle, said out loud: restate, guess, small case, draw,
symmetry, work backwards, check. The coin race is its worked example. No extension: the routine
itself is the generalisation, and the broken stick and the dice race stay on the page.

**Learning targets.** After this video you can:
- say the seven moves of the routine, in order, and say what each one is for;
- run them on the coin race and get one quarter, explaining why the guess of a half was wrong;
- say why the routine works and name the kinds of puzzle it applies to.

**Concepts used.**
- The seven-move routine: TAUGHT HERE.
- A pattern race (flip until one pattern appears; the first to appear wins): TAUGHT HERE.
- Two fair flips give four equally likely outcomes, each a half times a half: ASSUMED (school maths).
- A simulation as a check (play the game many times, count the share): TAUGHT HERE, as an idea only.
- Working backwards: NAMED ONLY, in one line (start from the end, where the answer is known).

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
   backwards, in one line), and say why the routine works: the middle moves turn an unseen puzzle
   into a smaller one you can see, the guess and the check catch mistakes, and saying it aloud lets
   the interviewer follow you.
   Where it applies: probability puzzles, games you price, brainteasers.
5. Back to the question: the answer, the interview way: heads heads first with one quarter, tails
   heads three quarters, because any tails hands the race to tails heads.
6. Recap: the routine names the rule: restate, guess, try small, draw, use symmetry, work backwards,
   check, out loud. One closing line points to the page.

**Chapters.** 1 · The coin race · 2 · Small case · 3 · Check · 4 · The routine.

**The general rule.** On screen as one column: restate → guess → small case → draw → symmetry →
work backwards → check, said out loud. Applies to probability puzzles, games you are asked to
price, and brainteasers.

**Numbers and where each is computed on screen.** A half times a half = one quarter, on the tree;
three outcomes of one quarter = three quarters; the simulated share of eight hundred races (seeded,
shown as a count and a share, said "about a quarter").

**Cut to the page and drill.** The broken stick (a chance as an area is a second idea); the Alice
and Bob dice race, its restart equation and the two-dice rule change; the expected waits (four flips
for tails heads, six for heads heads, fourteen for heads heads heads); heads heads heads against
tails heads heads and Penney's game; Jane Street's advice (shown on screen as a source line at most,
not read); the three interview problems; how to drill and the two logs.

## 1. The question

Flip a fair coin until the pattern heads heads, or the pattern tails heads, appears. What is the chance that heads heads comes first?
By the end you can answer it, and you will have a routine for puzzles you have never seen.
The plan: the coin race, a small case, a check, and then the routine itself.

## 2. Intuition

Start by saying the problem back. The coin is flipped again and again, and the first of the two patterns to appear wins.
That is the first move: restate. It catches a misread question before any work is wasted.
Second move: guess, out loud. The two patterns look alike, so a half seems fair.
A guess gives you something to check, and lets the interviewer hear how you think.

## 3. Derivation

Third move: try a small case. When can heads heads win at all?
Say a tails appears. The first heads after it lands right behind a tails, so it completes tails heads.
So once a tails appears, tails heads is certain to win. Heads heads needs the first two flips to be heads, heads.
Fourth move: draw it. Two flips give four outcomes, each as likely as the others.
Each flip is a half, so each outcome is a half times a half: one quarter.
Only the outcome heads, heads is a win for heads heads: one quarter.
The other three each hold a tails, so tails heads wins them: three times one quarter, three quarters.

## 4. Demonstration

One quarter is far from the guess of a half, so check it. That is the last move.
Play the race on a computer eight hundred times, and light up every game heads heads wins.
Heads heads wins about a quarter of them, not a half.
The guess was wrong, and the check caught it. Correcting yourself out loud is exactly what an interviewer wants to see.
Look at what we did: restate, guess, a small case, a drawing, and a check.
Two moves had no work to do here. Symmetry: find a swap that leaves the problem unchanged, and solve only half of it.
And work backwards: start from the end of the game, where the answer is known, and fill in back to the start.
Slot them in, and you have the routine: seven moves, in this order.
It works because the middle moves turn a puzzle you have never seen into a smaller one you can see, the guess and the check catch your mistakes, and saying it out loud lets the interviewer follow you.
It is not about coins: use it on probability puzzles, on games you are asked to price, and on brainteasers.

## 5. Back to the question

So heads heads comes first with probability one quarter, and tails heads with three quarters.
In an interview, give the reason in one line: any tails hands the race to tails heads.

## 6. Recap

Facing a new puzzle: restate, guess, try a small case, draw it, look for symmetry, work backwards, and check.
Use it on any probability puzzle, pricing game or brainteaser, and say every move out loud, the wrong guess included.
The page has a broken stick and a dice race to try the routine on.
