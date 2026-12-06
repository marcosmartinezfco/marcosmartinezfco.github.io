# Counting

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. The question

Here is a classic question. How many five-card hands are a full house?
A full house is three cards of one rank and two cards of another.
There are over two and a half million hands, far too many to list.
So we must count without listing. First, three counting tools.

## 2. Intuition

Five runners, three medals. The first place has five choices, the second four, the third three.
Five times four times three is sixty podiums. Here, order matters.
Now pick a team of three runners instead. Here, order does not matter.
Look at the podiums. A, B, C in any order is the same team.
Regroup the sixty podiums by who is on them. Every team shows up six times: three times two times one.
So there are ten teams. Sixty divided by six gives ten.

## 3. Derivation

As a formula, the first pick has n options, then n minus one, down to n minus k plus one. That is n factorial over n minus k factorial.
When order does not matter, divide by k factorial. That is n choose k. Three of five gives sixty over six, ten.
The third tool shares identical items. Share three identical coins among five people.
Line the coins up as stars, and put four bars between them to mark where each share ends.
Every arrangement of three stars and four bars is a different way to share.
So the question is which three of the seven slots hold stars. That is seven choose three, thirty-five ways.
Ask one question first: does order matter? If yes, permutations. If no, combinations.

## 4. Demonstration

Now the full house. Build the hand in steps, and multiply the choices.
Step one: the rank of the three cards. There are thirteen ways.
Step two: which three of that rank's four suits. Four choose three is four ways.
Step three: the rank of the pair, different from the first. There are twelve ways.
Step four: which two of that rank's four suits. Four choose two is six ways.
Multiply: thirteen times four times twelve times six is three thousand seven hundred forty-four full houses.

## 5. Back to the question

The total is fifty-two choose five: two million, five hundred ninety-eight thousand, nine hundred sixty hands.
So the chance of a full house is three thousand seven hundred forty-four over that, about zero point zero zero one four four.
That is about one hand in six hundred ninety-four. A rare hand should be a tiny share of the total.
When a count is too big to list, shrink the problem. Share three coins between two people.
List every case: three and zero, two and one, one and two, zero and three. Four cases, and four choose three is four.

## 6. Recap

With equally likely outcomes, a probability is a count divided by a count.
When order matters, use permutations. When it does not, divide by k factorial to get combinations.
To share identical items, use stars and bars.
Build a hand in steps and multiply. Check a formula on a small case.
The page has the counting demo, and the notebook has the exercises.
