# Joint distributions: reading a region

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "told that X plus Y is below one, are they still independent, and what is the chance X is above a half?" by drawing the region: the point is uniform on a triangle, so a chance is an area share, and the answer is dependent, one quarter;
- say what a marginal is (the joint with the other variable added up), read it off a slice, and test independence with one failing pair of events;
- use the tail rule and two-dimensional LOTUS for follow-ups: the average gap between two uniform numbers is one third, a dice table of the first die against the sum, a point in a disk, and X above Y given X below twice Y.

**Concepts used.**
- Two independent uniform numbers as a point in the unit square, a chance as an area: TAUGHT IN STEP 1 (interview-method, the broken stick) and used again in STEP 16 (densities-and-uniform, the meeting problem: the misses are two corner triangles, nine sixteenths).
- Conditioning as keeping the cases where the evidence holds and dividing by their chance: TAUGHT IN STEP 7 (conditioning).
- Two events are independent when the chance of both is the product of the chances: TAUGHT IN STEP 9 (conditioning-traps); "independent" here always means that rule.
- A flat density has height one over the length, and the area under a density is a chance: TAUGHT IN STEP 16 (densities-and-uniform); one over the area for a pair: TAUGHT HERE.
- The larger and the smaller of two dice are dependent, shown by one failing cell: TAUGHT IN STEP 10 (random-variables).
- The tail sum for a whole-number average, and LOTUS with one variable: TAUGHT IN STEP 13 (expected-value). Its continuous form, an integral of the tail: used in STEP 18 (exponential-and-waiting). LOTUS with an integral: STEP 19 (normal-distribution).
- For independent X and Y the table of products factors: TAUGHT IN STEP 20 (variance), in the proof that independent variances add.
- Joint distribution, marginal, the independence test for a pair of numbers, the tail rule for a never-negative number, two-dimensional LOTUS: TAUGHT HERE.
- Covariance (the average of XY minus the product of the averages): named only in the last line; STEP 24 (covariance-and-portfolios) teaches it, and step 20's promise that "chapter seven calls it covariance" is paid there.
- Areas of triangles, the integral of a polynomial, the area under the marginal of a disk as root three over two pi plus a third, the centroid of a triangle: ASSUMED (school maths; the disk integral is said to be school maths).

**Thread.** The opening question is "told X plus Y is below one, are they still independent, and how likely is X above a half?".
1. The question: it needs where the pair lives (a joint distribution), what each number does alone (a marginal) and a test for independence; follow-ups then only change the region.
2. Intuition: the pair is a point in the unit square; the condition keeps a triangle; a flat density there has height two, so every conditional chance is an area share.
3. Derivation: the part with X above a half has area an eighth, so one quarter; the slice gives the marginal; the corner above three quarters fails the product rule; then two tools for the follow-ups, the tail rule and two-dimensional LOTUS (a detour, said aloud).
4. Demonstration: the follow-ups: dice (first die against the sum), the average gap between two uniform numbers, a point in a disk, and X above Y given X below twice Y.
5. Back to the question: the answer, said aloud.
6. Recap, and where the practice is.

## 1. The question

X and Y are independent uniform numbers between zero and one. You are told that X plus Y is below one.
Are they still independent? And what is the chance that X is above a half?
The same kind of question is reported on prep sites for SIG, Akuna, DRW, Citadel, Jump and Jane Street.
To answer it we need three things: where the pair lives, what each number does alone, and a test for independence.
Then the follow-ups, a dice table, a distance and a disk, only change the region.

## 2. Intuition

Two independent uniform numbers make a point in the unit square, as in step one's broken stick, and a chance is an area.
A joint distribution says how likely the pair is to land in each part of the plane. Here it is flat, height one.
Now the condition. Step seven's rule: keep only the cases where the evidence holds, and divide by their chance.
X plus Y below one keeps the triangle below the line X plus Y equals one, with corners at zero zero, one zero and zero one.
Its area is a half, so the condition has chance a half. Inside it the point is still equally likely anywhere.
As in step sixteen, a flat density has height one over its size, there a length, here the area: one over a half is two. So every conditional chance is an area share.

## 3. Derivation

The part where X is above a half is a small triangle, with corners at a half zero, one zero, and a half a half.
Its legs are a half, so its area is an eighth. An eighth over a half is a quarter, against a half with no condition.
Another route: above each x the slice of the triangle is one minus x long. Times the density two, that is X's own density.
That is called the marginal: the joint with the other variable added up, or integrated, out. Here it is two times one minus x.
The average of X inside the triangle is a third: the centroid of the triangle, or the integral of x times two times one minus x.
Now independence. Step nine: two events are independent when the chance of both is the product of their chances.
For two numbers it must hold for every pair of events, so one failing pair is enough. Look in a corner.
Take X above three quarters and Y above three quarters. Then X plus Y is over one and a half: outside the triangle, chance zero.
But X above three quarters alone is a triangle with legs a quarter: area one thirty-second, over a half, one sixteenth. Same for Y.
The product is one over two hundred fifty-six, not zero. So they are dependent: knowing X is big tells you Y is small.
Any flat density on a region that is not a rectangle fails like this: some corner has density zero while both marginals are positive there.
Follow-ups change the region, and two tools keep us fast. First, the tail rule: step thirteen's tail sum, made continuous as in step eighteen.
For a number X that is never negative, its average is the area under its tail: the integral of the chance that X exceeds t.
Second, two-dimensional LOTUS: the average of g of X and Y is g times the joint, added over the plane. Step thirteen had one variable.
If X and Y are independent, the table of products splits, as in step twenty: the average of XY is the product of the averages.

## 4. Demonstration

First follow-up: roll two dice. Call the first die X and the sum S, and draw all thirty-six outcomes, X across and S up the side.
Each filled cell has chance one thirty-sixth. The band slants because S is X plus the second die, from one to six.
Given S equals ten, keep one row: three cells, where X is four, five or six. So X is six with chance a third.
Read the columns. In every column the sum seven fills one cell of six, so seven has chance a sixth whatever X is.
Seven also has chance a sixth overall, six cells of thirty-six. So the sum seven is independent of the first die.
The whole sum is not. Sum two has chance one thirty-sixth, but a sixth given X is one, and zero given X is six.
One failing cell proves it, as for step ten's larger and smaller dice. The verdict depends on which sum you look at.
Second follow-up: the average distance between two independent uniform numbers. Back to the square, with the gap between X and Y.
Step sixteen's meeting problem was this square: a gap above a quarter was two corner triangles, legs three quarters, area nine sixteenths.
For any d the misses are two triangles with legs one minus d, so the chance the gap exceeds d is one minus d squared.
The tail rule: the average gap is the integral of one minus d squared from zero to one. School maths: a third.
Two-dimensional LOTUS agrees. Take g equal to the gap, and double the part below the diagonal, where the gap is x minus y.
Integrate x minus y over y from zero to x: x squared over two. Then over x: a sixth. Doubled: a third.
Third follow-up: a point uniform in the unit disk. Is its x coordinate uniform? The slice above x is longest in the middle.
The disk has area pi, so the density is one over pi, and the marginal is the slice, two root one minus x squared, over pi.
X within a half of the centre has the area under that curve. School maths: root three over two pi plus a third.
That is zero point six zero nine zero. A uniform x from minus one to one would give exactly a half, so the disk is thicker in the middle and x is not uniform.
Last follow-up: the chance that X is above Y, given that X is below twice Y. X above twice Y is a triangle of area a quarter.
So the condition has chance three quarters. Inside it, X above Y is the strip between y equals x and y equals x over two.
That strip has area a quarter. A quarter over three quarters: a third.

## 5. Back to the question

Back to the question. Told that X plus Y is below one, keep the triangle, where the density is two.
X above a half is a triangle of area an eighth, over a half: a quarter, not the half it was before.
And they are dependent: both above three quarters has chance zero, but each alone has a sixteenth, so the product is one over two hundred fifty-six.

## 6. Recap

A flat density on a region makes every probability an area share, and a slice's length times the height is the marginal.
Independent means the joint is the product of the marginals everywhere. A region that is not a rectangle fails.
Given X plus Y below one, X above a half has chance a quarter, and the pair is dependent.
The tail rule gives the average gap, a third. Two-dimensional LOTUS averages any function of the pair, and for independent pairs it splits.
The page has no demo; its product-below-a-quarter problem is there to try. Chapter seven's drill, section one, checks its numbers and sets an exercise.
Next step, covariance, starts from this average of X times Y.
