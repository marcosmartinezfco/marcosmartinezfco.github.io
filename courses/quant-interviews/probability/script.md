# Probability

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. The question

Here is a classic interview question.
How many people must be in a room before two of them sharing a birthday is more likely than not?
Your first guess is probably far too high. By the end of this video, you will work out the answer yourself.
First, what does a probability actually mean?

## 2. Intuition

Roll a fair die. The chance of a six is one in six. But what does that mean?
It means that over many rolls, about one roll in six is a six.
Watch the share of sixes as the rolls pile up. Early on, it jumps around.
After a few thousand rolls, it settles close to one sixth.
A probability is a long-run share. That is all it is.

## 3. Derivation

With two dice, there are thirty-six pairs, and each one is equally likely.
So a probability is a count of pairs, divided by thirty-six.
Rule one, or. A roll is a five or a six: two of six faces, so one sixth plus one sixth, one third.
We may add because a roll cannot be a five and a six at once.
Rule two, and. Both dice show a six: one pair out of thirty-six.
That is one sixth times one sixth. We may multiply because one die tells us nothing about the other.
Rule three saves the most work. The chance something happens is one minus the chance it does not.

## 4. Demonstration

Now, what is the chance of at least one six with two dice?
The tempting answer adds: one sixth plus one sixth, one third.
But look at the pairs. Six pairs have a six on the first die, and six on the second.
The pair six and six is in both rows. Adding counts it twice.
Use the complement instead. No six needs both dice to miss: five sixths times five sixths, twenty-five over thirty-six.
So at least one six is one minus twenty-five over thirty-six: eleven over thirty-six, about zero point three one.
Count the lit pairs: eleven out of thirty-six. The rule and the count agree.

## 5. Back to the question

Back to birthdays. At least one shared birthday is hard to count. None shared is easy.
The second person misses the first person's day with chance three hundred sixty-four over three hundred sixty-five.
The third misses both with three hundred sixty-three over three hundred sixty-five, and so on.
Multiply those chances, and subtract the product from one.
With twenty-two people, the chance of a match is about zero point four eight.
With twenty-three, it is about zero point five one. So the answer is twenty-three.
In an interview, say the complement out loud as soon as you hear at least.

## 6. Recap

A probability is the share of times something happens in the long run.
Add for or when outcomes exclude each other. Multiply for and when events are independent.
For at least one, count the complement: one minus the chance of none.
Check an answer by listing the equally likely cases, or by simulating.
The page has the dice demo, and the notebook has the exercises.
