# Counting without listing

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- count the routes of a grid walk as a choice of positions, and the routes that avoid a point by subtracting those through it;
- fill a grid of route counts from the point to the left plus the point below, and read the answer off it;
- fill the four-way sampling table (order or not, put back or not) and say why the counts of multisets drawn with replacement are not probabilities.

**Concepts used.**
- Independent choices multiply: TAUGHT HERE (one line).
- n choose k as ordered picks divided by the orders of the picked set, and n factorial: TAUGHT HERE; school maths only for multiplying whole numbers.
- Story proofs (count one thing two ways): C(n,k) = C(n, n-k), Pascal's rule, Vandermonde: TAUGHT HERE.
- Routes to a point = left + below (Pascal's rule on the grid): TAUGHT HERE.
- Building a table from entries already solved: TAUGHT IN STEP 2 (backward-induction's V_k).
- Stars and bars, multiset, Bose-Einstein: TAUGHT HERE.
- Probability of an outcome as favourable over total: ASSUMED (school maths); equally likely outcomes are the subject of STEP 5 (probability).

**Thread.**
1. The question: the robot grid, 70 routes and how many avoid the centre; the tool is counting, and a trap hides in it.
2. Intuition: a route is a word of four R and four U, so counting routes is choosing four positions out of eight.
3. Derivation: ordered picks divided by their orders give seventy; two story proofs and a third detour for committees say what counting two ways proves.
4. Demonstration: the grid fills itself to seventy; the same tool counts draws of three from five, and the trap shows multisets are not equally likely.
5. Back to the question: six ways in, six ways out, thirty-six through the centre, thirty-four avoid it.
6. Recap: the multiplication rule, story proofs, the four sampling counts, and the trap that leads into the next step.

## 1. The question

A robot walks on a grid from the bottom-left corner to the point four across and four up.
Each step goes right or up. How many different routes are there from corner to corner?
And how many of those routes avoid the centre point, two across and two up?
Path counting is reported at SIG on prep sites; this is the plain grid version, not their exact question.
We will answer it by counting, and then meet a trap in the same tool.

## 2. Intuition

One rule first: if one choice has a options and an independent choice has b, together they have a times b.
Now write a route as a word: R for a step right, U for a step up. Every route has four R and four U.
Here is one route, R R U U R U R U, drawn on the grid.
A route is fixed once you decide which four of the eight positions are R. The other four are U.
So counting routes means counting the ways to choose four positions out of eight, without listing them.

## 3. Derivation

Pick the positions one at a time: eight options, then seven, then six, then five. Multiplying gives sixteen hundred and eighty.
But that counts each set of four positions in every order.
Four positions can be ordered in four times three times two times one: twenty-four ways.
So divide: sixteen hundred and eighty over twenty-four is seventy. That is eight choose four, the ways to choose four from eight.
Seventy routes. Now two stories, because counting one thing two ways is how counting is proved.
Choosing which positions are R fixes the U. With five R and three U, that gives eight choose five equals eight choose three, and n choose k equals n choose n minus k.
Another story: the last step into any point came from the left or from below.
So routes to a point are routes to the point on its left plus routes to the point below.
In choose numbers, that grid rule is Pascal's rule.
The committee story: fix one person. Leave them out and pick k from the other n minus one, or take them and pick k minus one more.
One more committee story, which the robot does not need: four people from five men and seven women.
With k men, pick them from five and the other four minus k from seven, multiply, and add over k.
Or choose the four from all twelve directly: four hundred and ninety-five either way. That is Vandermonde.

## 4. Demonstration

Now watch the grid count itself. Every point on the left edge and the bottom edge has one route: you can only go straight.
Every other point is the point to its left plus the point below, both already filled, like step two's values built from earlier ones.
The far corner fills with seventy, matching eight choose four. And the centre fills with six.
Now the same tool on a different question: draw three items from five.
Two things decide the count: does order matter, and is an item put back?
Order matters, item put back: five options each draw, so five times five times five is one hundred and twenty-five.
Order matters, nothing put back: five options, then four, then three, so sixty.
Order does not matter, nothing put back: divide sixty by the six orders of three items. Ten, five choose three.
Order does not matter, item put back: a draw ignoring order is a multiset.
Write it as three stars, with four bars splitting them among the five items: k stars and n minus one bars.
Seven slots; choose which three are stars: seven choose three is thirty-five. That is Bose-Einstein, also called stars and bars.
Here is the trap. Those thirty-five multisets are not equally likely when you draw with replacement.
Take a, b and c drawn three times with replacement: twenty-seven equally likely ordered outcomes, but only ten multisets.
The three multisets like a, a, a each come from one outcome: one in twenty-seven.
The six like a, a, b each come from three orders, three in twenty-seven, and a, b, c from six: six in twenty-seven.
Check: three times one, plus six times three, plus six, makes twenty-seven over twenty-seven. Counting multisets is counting, not probability.

## 5. Back to the question

Back to the robot: seventy routes in all.
Through the centre: the grid says six ways to reach it, which is choosing two of four steps to go right.
From the centre to the far corner is again two across and two up: six more. Independent, so six times six is thirty-six.
Seventy minus thirty-six leaves thirty-four routes that avoid the centre. That is the answer to say aloud.

## 6. Recap

Independent choices multiply, and a route is a choice of which four of eight steps go right.
Story proofs count one thing two ways: n choose k equals n choose n minus k, Pascal's rule and Vandermonde.
Sampling has four counts, for order or not and put back or not.
With no order and put back, it is n plus k minus one choose k.
But multisets drawn with replacement are not equally likely, so counting them is not probability. The next step builds on that.
The page has the counting demo, sweets, pairings and the interview problems, and the chapter drill after step six checks the counts by listing them.
