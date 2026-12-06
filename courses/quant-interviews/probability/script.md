# Probability

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- say what a probability means: a long-run share;
- use the three rules, "or" adds, "and" multiplies, "at least one" is one minus "none", and say when each is allowed;
- answer the birthday question by counting the complement.

**Concepts used.**
- Probability as a long-run share: TAUGHT HERE (section 2).
- Equally likely cases and counting pairs: TAUGHT HERE (section 3).
- Outcomes that cannot happen together, and the "or" rule: TAUGHT HERE (section 3).
- Independent events, and the "and" rule: TAUGHT HERE (section 3).
- The complement rule, one minus the chance of none: TAUGHT HERE (section 3), used in sections 4 and 5.
- Fractions and multiplying fractions: ASSUMED (school maths).

**Thread.**
1. The question: how many people before a shared birthday is more likely than not? Counting birthday lists directly is hopeless, so we say out loud that we first learn the rules on something small, dice, and then come back.
2. Intuition: to use dice we need to know what a probability means: a long-run share, seen on a die.
3. Derivation: with two dice every pair is equally likely, which gives the three rules. Rule three is flagged as the one birthdays need.
4. Demonstration: the rules answer a dice question (at least one six), and the complement beats the tempting wrong answer.
5. Back to the question: the same complement move, now on birthdays, gives twenty-three.
6. Recap: the page's summary.

## 1. The question

Here is a classic interview question. How many people must be in a room before two of them sharing a birthday is more likely than not?
Your first guess is probably far too high, and listing every possible set of birthdays is hopeless.
So let us learn the rules on something small first: dice. Then we come back and answer it.
First, what does a probability actually mean? Take one die.

## 2. Intuition

Roll a fair die. The chance of a six is one in six. But what does that mean?
It means that over many rolls, about one roll in six is a six.
Watch the share of sixes as the rolls pile up. Early on, it jumps around.
After a few thousand rolls, it settles close to one sixth.
A probability is a long-run share. That is all it is.

## 3. Derivation

With two dice, there are thirty-six pairs, and each one is equally likely.
So a probability is a count of pairs, divided by thirty-six.
Rule one, or. Take one die: a five or a six is two faces out of six, so one sixth plus one sixth, one third.
We may add because a roll cannot be a five and a six at once.
Rule two, and. Now both dice show a six: just one pair out of thirty-six.
That is one sixth times one sixth. We may multiply because the dice are independent: one tells us nothing about the other.
Rule three saves the most work, and it is the one birthdays will need.
The chance something happens is one minus the chance it does not.

## 4. Demonstration

Now, what is the chance of at least one six with two dice?
The tempting answer adds: one sixth plus one sixth, one third.
But look at the pairs. Six pairs have a six on the first die, and six on the second.
The pair six and six is in both groups. Adding counts it twice.
Use the complement instead. No six needs both dice to miss: five sixths times five sixths, twenty-five over thirty-six.
So at least one six is one minus twenty-five over thirty-six: eleven over thirty-six, about zero point three one.
Count the lit pairs: eleven out of thirty-six. The rule and the count agree.

## 5. Back to the question

Back to birthdays. A shared birthday is hard to count, but no shared birthday is easy, so we use rule three.
The second person misses the first person's day with chance three hundred sixty-four over three hundred sixty-five.
The third misses both with three hundred sixty-three over three hundred sixty-five, and so on down the room.
Multiply those chances to get no match, and subtract the product from one.
With twenty-two people, the chance of a match is about zero point four eight.
With twenty-three, it is about zero point five one. So the answer is twenty-three.
In an interview, say the complement out loud as soon as you hear at least.

## 6. Recap

A probability is the share of times something happens in the long run.
Add for or when outcomes exclude each other. Multiply for and when events are independent.
For at least one, count the complement: one minus the chance of none.
Check an answer by listing the equally likely cases, or by simulating.
The page has the dice demo, and the notebook has the exercises.
