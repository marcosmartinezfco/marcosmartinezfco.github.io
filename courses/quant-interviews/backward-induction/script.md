# Work backwards from the end of the game

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- solve "roll a die, you may roll once more" by starting from the last roll;
- write the value of a game with k rolls left as V k, and compute it from V k minus one;
- run the same table for a twenty-sided die, and solve the five-pirate game from one pirate up.

**Concepts used.**
- Expected value as an average of the faces: ASSUMED (school maths: the average of equally likely faces; chapter 1 teaches it properly).
- Working backwards, the keep-or-roll-again rule and V k: TAUGHT HERE.
- The seven-move routine, of which working backwards is the sixth move: TAUGHT IN STEP 1 (interview-method).
- A vote game where each player maximises his coins: TAUGHT HERE, in plain words.
- Fractions and sums of consecutive whole numbers: ASSUMED (school maths).

**Thread.**
1. The question: a die with one re-roll, then three rolls, and a twenty-sided version; working backwards is the answer.
2. Intuition: with one roll left you have no choice, so solve that first; a fresh try is worth that value, which sets the keep rule.
3. Derivation: average over the faces with the rule applied gives seventeen over four, then the general V k and the three-roll value.
4. Demonstration: the same step on a twenty-sided die fills a table, and the pirates show it works between people too.
5. Back to the question: read the spoken answers off the table.
6. Recap: last decision first; keep what beats the value of the game that is left.

## 1. The question

You roll a die and may roll once more, keeping the second roll. What is the game worth?
And with three rolls? A twenty-sided version is reported on prep sites as a Jane Street question.
The tool is the sixth move of the routine from the last step, working backwards: solve the last decision first, then use it for the one before.
We will do the six-sided die, then the twenty-sided one, and finish with a puzzle about pirates.

## 2. Intuition

Start at the end. With one roll left you have no choice, so the game is worth the average face: three and a half.
Now step back. You roll once, see a face, and may keep it or roll again.
Rolling again is worth exactly the game we just solved: three and a half.
So the rule is simple: keep any face above three and a half. Roll again on a one, two or three.
That is the idea of the whole lesson: a fresh try is worth the value of the game that is left.

## 3. Derivation

Put numbers on it. A one, two or three becomes three and a half, because you roll again. A four, five or six stays.
Average the six outcomes: three times three and a half, plus four, plus five, plus six, all over six.
That is twenty-five and a half over six, which is seventeen over four, or four and a quarter. That answers the two-roll question.
Call the value with k rolls left V k. The same step works every time: V k is the average of the larger of the roll and V k minus one.
With three rolls, the fresh try is now worth four and a quarter, so only a five or six beats it on the first roll.
Four times four and a quarter, plus five, plus six, all over six, is twenty-eight over six: fourteen thirds, about four point six six seven.
On the second roll you are back in the two-roll game, so you keep a four or more.

## 4. Demonstration

Now the same method on a twenty-sided die. Here are the six-sided values, with a row to fill for twenty sides.
One roll is worth the average face, twenty-one over two: ten and a half.
With two rolls, keep any face above ten and a half: eleven to twenty, which add up to one hundred and fifty-five.
The ten faces below are worth ten and a half each, so ten times ten and a half, plus one hundred and fifty-five, over twenty, is thirteen.
With three rolls the bar is thirteen. Keep fourteen to twenty, which add up to one hundred and nineteen.
The thirteen faces up to thirteen are worth thirteen each, so thirteen times thirteen, plus one hundred and nineteen, over twenty, is seventy-two over five: fourteen point four.
Four rolls give fifteen point three three. Each extra roll adds less than the one before.
The same idea solves games between people. Five pirates share a hundred coins; the senior one proposes a split and everyone votes.
Each pirate wants the most coins. A tie passes, and a pirate who would get the same either way votes no. Otherwise the proposer goes overboard.
Work from the end, listing the proposer first. One pirate keeps all hundred. With two, his own vote is enough, so he keeps everything.
With three, he needs one more vote. The third pirate would get nothing in the two-pirate game, so one coin buys him.
With four, a tie passes, so he needs one more vote: one coin to the pirate who would get nothing.
With five, he needs two votes besides his own. Two pirates would get nothing in the four-pirate game, so one coin each: ninety-eight, zero, one, zero, one.
Each pirate costs what he would get in the smaller game, plus one. Buy the cheapest votes you need.

## 5. Back to the question

So the two-roll die: keep a four or more, otherwise roll again. The game is worth seventeen over four.
With three rolls, keep a five or six on the first roll and a four or more on the second: fourteen thirds, about four point six six seven.
And the twenty-sided die with three rolls is worth seventy-two over five, fourteen point four. Say each step out loud.

## 6. Recap

Solve the last decision first, then work back one step at a time.
A fresh try is worth the value of the game that is left, so keep any roll that beats it.
In a game between people, each player's price is what he would get in the smaller game, plus one.
The page has two more variants and the interview problems, and the drill computes every number here.
