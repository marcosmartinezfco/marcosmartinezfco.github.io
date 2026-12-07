# Nobody gets their own hat

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- add up the chance that at least one of several overlapping events happens, by adding the singles, subtracting the pairs, adding the triples, and so on;
- show that in the hat problem the k-th term is one over k factorial, whatever the number of guests;
- answer "nobody gets their own hat": eleven thirtieths for five guests, about one over e for any number.

**Concepts used.**
- Counting orders of hats (n factorial) and choosing k guests (n choose k, as the ordered picks n factorial over n minus k factorial, divided by k factorial): TAUGHT IN STEP 4 (counting).
- Probability as favourable over equally likely, "at least one is one minus none", disjoint events add: TAUGHT IN STEP 5 (probability).
- The three rules of a probability function (empty is zero, everything is one, disjoint events add): TAUGHT HERE, a few seconds, after the hat question.
- The overlap of two events, the union ("at least one") and the two-event rule: TAUGHT HERE.
- The alternating rule for many events: TAUGHT HERE, stated and used, not proved (the two-event picture shows the first step).
- The alternating series adding up to one over e: ASSUMED (school maths).

**Thread.**
1. The question: n guests, random hats, nobody matched; does the chance fall to zero as n grows? Inclusion-exclusion answers it.
2. Intuition: flip to "at least one match"; those events overlap, so adding double counts; the two-event fix, and the three rules behind it.
3. Derivation: the alternating rule for many events; in the hat problem every term is one over k factorial, free of n.
4. Demonstration: four and five guests by the rule and by direct counting, the chances settle at one over e; then the same rule with unequal overlaps (divisors of numbers up to a hundred).
5. Back to the question: eleven thirtieths for five guests, about thirty-seven percent for any n.
6. Recap: alternate; the hat terms do not depend on n.

## 1. The question

n guests check their hats and get them back at random. What is the probability that nobody gets their own hat?
And as n grows, does that probability fall to zero, or settle somewhere?
It is de Montmort's matching problem, and the answer is a surprise: it stops depending on n.
The tool is inclusion-exclusion. First the idea, then four guests, then five, then the limit.

## 2. Intuition

Nobody means not even one, so flip it: the chance of nobody is one minus the chance that at least one guest gets their own hat.
Call A one the event that guest one gets their own hat, A two the same for guest two, and so on up to A n.
We want the chance that at least one of them happens, and the union, written with a cup, means exactly that.
The trouble is overlap: one arrangement can match guest one and guest two together, so adding their chances counts it twice.
So for two events, add the chances and subtract the overlap, written with a cap, once.
Underneath, probability follows three rules: the empty event has probability zero, and the whole sample space has probability one.
The third: events that cannot happen together add up. These rules are the full definition the last step promised: they allow unequal weights, like a biased coin, and they license every step here.

## 3. Derivation

For many events the rule alternates: add the singles, subtract the pairs, add the triples, and so on. We state it without proof; the picture showed the two-event step.
Now the hats. Fix any k guests and ask that all of them get their own hat.
The other n minus k hats can then come back in any order: n minus k factorial arrangements out of n factorial, all equally likely.
There are n choose k ways to pick those k guests, so the k-th term is n choose k times that chance.
From step four, n choose k is the ordered picks, n factorial over n minus k factorial, divided by k factorial. Write it that way and everything cancels except one over k factorial.
That is the surprise: the k-th term is one over k factorial, whatever n is.
So the chance of at least one match is one, minus a half, plus a sixth, and so on; nobody matching is one minus that.

## 4. Demonstration

Check with four guests. The terms are one, a half, a sixth and a twenty-fourth, with alternating signs.
They sum to fifteen twenty-fourths, so nobody matches with probability nine twenty-fourths: zero point three seven five.
A direct count agrees: of the twenty-four orders of four hats, exactly nine leave nobody with their own hat: three eighths.
With five guests there is one more term, and forty-four of the hundred and twenty orders have no match: eleven thirtieths.
Two guests give one order in two, three guests two in six, a third.
The chances bounce a little and settle: zero point five, zero point three three three, zero point three seven five, zero point three six seven.
Those are the sums of an alternating series that, in school maths, adds up to one over e: about zero point three six seven nine.
So the chance of at least one match tends to one minus one over e, about zero point six three two one.
The same rule works when the overlaps are unequal. How many of the numbers one to a hundred divide by two, three or five?
Singles: fifty divide by two, thirty-three by three, twenty by five, which is one hundred and three.
A number divisible by two and three divides by six. Pairs: sixteen by six, ten by ten, six by fifteen, thirty-two to subtract.
The one triple, divisible by thirty, has three numbers.
So one hundred and three, minus thirty-two, plus three is seventy-four, leaving twenty-six with none of the three.

## 5. Back to the question

For five guests, nobody gets their own hat with probability eleven thirtieths: forty-four of the hundred and twenty orders.
From five guests on it is about one over e, thirty-seven percent, so at least one match is about sixty-three percent.
It does not fall to zero, because every term is one over k factorial, and no term knows n.

## 6. Recap

For overlapping events: add the singles, subtract the pairs, add the triples, and keep alternating.
In the hat problem the k-th term is one over k factorial, so nobody matching tends to one over e.
The page has a plot of five thousand shuffles of a hundred hats, the exactly-one-match trap and the four-suits hand, and the drill checks every number.
