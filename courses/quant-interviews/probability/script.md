# Naive probability, and where it breaks

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- use the naive definition well: count the sample space and the event the same way, with or without replacement;
- answer the birthday question with "at least one is one minus none", and with the pairs shortcut, in one spoken line;
- name the three ways the naive definition fails, and rebuild the sample space when outcomes are not equally likely.

**Concepts used.**
- Probability as favourable over total, for equally likely outcomes: TAUGHT HERE (section 1, in a line; the lesson is about using it well).
- Ordered with replacement and without replacement, and n choose k: TAUGHT IN STEP 4 (counting).
- Sampling without replacement as a chain of shrinking fractions: TAUGHT HERE (section 2, on two cards).
- "At least one is one minus none": TAUGHT HERE (section 3).
- Pairs, n choose two, and the exponential shortcut: TAUGHT HERE (section 3); that one minus a small number is about e to the minus that number, and the logarithm, are ASSUMED (school maths). The video says the pairs are treated as independent, which is only approximately true.
- Multisets are not equally likely: TAUGHT IN STEP 4 (the trap on the counting page), used in section 4.
- The non-naive definition with unequal weights: DEFERRED to the next step (inclusion-exclusion and the axioms); the video only says where naive stops.
- Fractions, multiplying fractions: ASSUMED (school maths).

**Thread.**
1. The question: how many people before a shared birthday is more likely than not? The tool is the naive definition, favourable over total, so the work is to count both the same way.
2. Intuition: two cards from a deck, drawn without replacement, show how to count ordered pairs and how the same answer is a chain of shrinking fractions. The room is the same with one change: replacement.
3. Derivation: for n people the space is ordered with replacement, a match-free room is ordered without replacement, and at least one match is one minus none. Then the speed route: count the pairs, which is why the answer is so small.
4. Demonstration: exact chance and the pair shortcut side by side as the room grows. Then the other half of the lesson: the three ways the naive definition fails, on two dice, multisets, a finite-space clause and a biased coin.
5. Back to the question: the answer, said in one line with its reason, and the spoken trap to avoid.
6. Recap: the page's summary.

## 1. The question

Here is the birthday question. How many people must be in a room before two of them share a birthday is more likely than not? Ignore leap years.
A guess of a hundred or more feels natural, because there are three hundred sixty-five days. The real answer is far smaller.
The tool is the naive definition: when every outcome is equally likely, a probability is favourable over total.
So all the work is counting the favourable cases and all the cases the same way, with the tools from the last step.

## 2. Intuition

First, a small case of sampling. Draw two cards from a deck, without putting the first back. What is the chance both are aces?
Count ordered pairs without replacement: fifty-two choices, then fifty-one, so two thousand six hundred fifty-two pairs.
Both aces: four choices, then three, so twelve pairs. Twelve over two thousand six hundred fifty-two is one in two hundred twenty-one.
The same answer comes one card at a time: four fifty-seconds, then three fifty-firsts. Sampling without replacement is a chain of shrinking fractions.
The room is the same idea with one change. Each birthday is drawn with replacement: any of three hundred sixty-five days, every time.

## 3. Derivation

So for n people, the sample space is ordered with replacement: three hundred sixty-five to the n birthday lists, all equally likely.
No match means every birthday is different: ordered without replacement. Three hundred sixty-five choices, then three sixty-four, then three sixty-three, and so on.
Favourable over total gives the chance of no match. A match is hard to count, but none is easy, so at least one is one minus none.
Check it. With twenty-two people the chance of a match is point four seven five seven. With twenty-three, point five zero seven three.
That product is slow by hand, so here is a speed route. Count the pairs of people: n choose two.
For twenty-three people that is two hundred fifty-three pairs, and each pair shares a birthday with chance one in three hundred sixty-five.
So a pair avoids a match with chance one minus that, which is about e to the minus one over three hundred sixty-five.
Treat the pairs as independent and multiply. That is not exactly true, but close: no match is about e to the minus n choose two over three sixty-five.
Set that to one half. Taking logs, n choose two equals three sixty-five times the log of two: two hundred fifty-two point nine nine nine.
And n choose two for twenty-three people is exactly two hundred fifty-three. The shortcut gives point five zero zero, against the exact point five zero seven.

## 4. Demonstration

Watch the exact chance and the pair shortcut as the room grows. They almost coincide, and both cross one half at twenty-three.
Pairs grow like n squared over two, not like n, and that is why intuition fails.
At thirty people the chance is point seven zero six three; at a hundred, point nine nine nine nine nine nine seven.
Everything so far leaned on equally likely outcomes. The naive definition breaks in three ways. First, roll two dice and add them.
The sum has eleven values, two to twelve, but they are not equally likely. Seven has six of the thirty-six ordered pairs: six over thirty-six, not one in eleven.
The fix is to build the sample space from equally likely pieces: the thirty-six ordered pairs, then count the pairs for each sum.
The same trap hides in counting. The multisets from the last step are not equally likely: a, a, a is one in twenty-seven, but a, a, b is three in twenty-seven.
Second, the space must be finite. That is a clause to know, not a trap you will meet in an interview.
Third, the weights may be unequal, as with a biased coin. Favourable over total would say one half, which is wrong.
That needs the non-naive definition, which the next step states.

## 5. Back to the question

So the answer is twenty-three people. Say it with its reason: two hundred fifty-three pairs, and three sixty-five log two is two hundred fifty-three.
And avoid the spoken trap: fifty-fifty, because it either happens or it does not. A thing that can happen is not thereby equally likely.

## 6. Recap

Naive probability is favourable over total, counted the same way for the event and the whole space.
At least one is one minus none. The birthday answer is twenty-three, from two hundred fifty-three pairs.
It fails when outcomes are not equally likely: two dice, multisets, biased coins. Rebuild the space from equally likely pieces.
The page also has the chess final, where symmetry beats a sum, and a fair decision from a biased coin.
The page has the dice demo and the variants, and the drill at the end of this chapter has the exercises.
