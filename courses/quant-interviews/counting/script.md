# Counting

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- count full houses (and similar hands) by building the hand in steps and multiplying the choices;
- choose between permutations and combinations by asking whether order matters;
- share identical items with stars and bars, and check a count on a small case.

**Concepts used.**
- Probability as a count divided by a count, for equally likely outcomes: TAUGHT IN STEP 1.
- Multiplying choices step by step: TAUGHT HERE (section 2, five runners and three medals).
- Order matters or not, permutations and combinations: TAUGHT HERE (sections 2 and 3).
- Factorial, and "n choose k": TAUGHT HERE (section 3).
- Stars and bars: TAUGHT HERE (section 3); it is not needed for the full house and the video says so, then checks it on a small case in the same section.
- Card ranks and suits (thirteen ranks, four suits, fifty-two cards): ASSUMED (everyday knowledge).
- Multiplying and dividing whole numbers: ASSUMED (school maths).

**Thread.**
1. The question: how many five-card hands are a full house? Far too many hands to list, so we need to count without listing, and we learn the tools on something small first.
2. Intuition: five runners and three medals show multiplying choices; a team, where order does not matter, is the same count divided by the orderings. A hand of cards is like a team.
3. Derivation: the same two moves as formulas, permutations and combinations, with the one-question rule for choosing between them. Then stars and bars, flagged as a detour (the hand does not need it), checked on a small case.
4. Demonstration: build the full house in four steps with the tools, order never mattering inside a hand.
5. Back to the question: the answer, its chance, and a sanity check on size, closing on the build-in-steps, check-small habit.
6. Recap: the page's summary.

## 1. The question

Here is a classic question. How many five-card hands are a full house?
A full house is three cards of one rank and two of another, like three kings and two sevens.
There are over two and a half million hands, far too many to list one by one. We will see where that number comes from.
So we must count without listing. Let us learn the tools on something small first: five runners and three medals.

## 2. Intuition

Five runners, three medals. The first place has five choices, the second four, the third three.
Five times four times three is sixty podiums. Here, order matters.
Now pick a team of three runners instead, where order does not matter. A hand of cards works like a team.
Look at the podiums. A, B, C in any order is the same team.
Regroup the sixty podiums by who is on them. Every team shows up six times: three times two times one.
So there are ten teams. Sixty divided by six gives ten.

## 3. Derivation

Picking k of n different things in order is a permutation: n options, then n minus one, down to n minus k plus one.
That product is n factorial over n minus k factorial, where factorial means multiplying a whole number down to one.
When order does not matter, divide by k factorial. That is n choose k. Three of five gives sixty over six, ten.
Ask one question first: does order matter? If yes, permutations. If no, combinations.
A third tool shares identical items. The hand does not need it, but interviews love it, so here is a quick detour.
Share three identical coins among five people. Line the coins up as stars, and put four bars between them to mark where each share ends.
Every arrangement of three stars and four bars is a different way to share.
So the question is which three of the seven slots hold stars. That is seven choose three, thirty-five ways.
Check it on a small case: three coins between two people.
List every case: three and zero, two and one, one and two, zero and three. Four cases, and four choose three is four.

## 4. Demonstration

Now the full house. Build the hand in steps, and multiply the choices. Order never matters inside a hand.
Step one: the rank of the three cards. There are thirteen ways.
Step two: which three of that rank's four suits. That is four choose three, like the team count: four ways.
Step three: the rank of the pair, different from the first. There are twelve ways.
Step four: which two of that rank's four suits. Four choose two is six ways.
Multiply: thirteen times four times twelve times six is three thousand seven hundred forty-four full houses.

## 5. Back to the question

So the answer is three thousand seven hundred forty-four full houses, out of fifty-two choose five hands in all.
That total is two million, five hundred ninety-eight thousand, nine hundred sixty hands.
So the chance of a full house is three thousand seven hundred forty-four over that, about zero point zero zero one four four.
That is about one hand in six hundred ninety-four. A rare hand should be a tiny share of the total.
That is the habit for any count too big to list: build it in steps, check the method on a small case, then scale up.

## 6. Recap

With equally likely outcomes, a probability is a count divided by a count.
When order matters, use permutations. When it does not, divide by k factorial to get combinations.
To share identical items, use stars and bars.
Build a hand in steps and multiply. Check a formula on a small case.
The page has the counting demo, and the notebook has the exercises.
