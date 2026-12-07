# Densities and the uniform: simulate anything from one uniform number

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "turn a uniform number into one with density two x" in one line, take its square root, and defend it by the CDF;
- state the general recipe, invert the CDF, and use it for a point in a disk (radius root U, not U) and for an exponential;
- read probabilities off lengths and areas: the meeting problem is seven sixteenths, and pi is four times the hit rate of a quarter disk.

**Concepts used.**
- Probability as an area in a square, with the two coordinates independent and uniform: TAUGHT IN STEP 1 (interview-method, the broken stick).
- Independent events, chances multiply: TAUGHT IN STEP 9 (conditioning-traps).
- The CDF, the chance of "at most k", and the corner trick for a maximum: TAUGHT IN STEP 10 (random-variables, section 3); restated here for a continuous number.
- Stopping values as the average of the larger of a roll and a number: TAUGHT IN STEP 2 (backward-induction), relabelled as LOTUS in step 13; here only named.
- Density, its area as a chance, its slope relation to the CDF, the uniform density one over b minus a: TAUGHT HERE (section 2 and 3).
- Universality of the uniform, the inverse CDF as a recipe: TAUGHT HERE (section 3).
- The exponential: only its CDF is used, as an example; STEP 18 (exponential-and-waiting) teaches it.
- Areas of triangles and circles, squares and square roots, natural log and e, the slope of x squared: ASSUMED (school maths).
- Simulation: only the seeded dots of the pi picture; the chapter drill codes the simulations.

**Thread.** The opening question is "turn a uniform number into one with density two x".
1. The question: it needs a meaning for density, the CDF that describes it, and one trick; the trick then serves a disk and a wait, and the meeting and pi are areas on a square.
2. Intuition: a uniform makes probability a length; a density is a curve whose area is a chance; for two x, a quarter of the draws must land below a half, and a square root does that.
3. Derivation: the CDF of two x is x squared; root U has that CDF; the argument works for any increasing CDF, which is universality.
4. Demonstration: the recipe on a disk (the trap) and an exponential, then two area problems on a square: the meeting and pi.
5. Back to the question: the answer, said aloud.
6. Recap: the page's summary and where the practice is.

## 1. The question

You have a function that returns a uniform random number between zero and one.
Use it to produce a random number whose density is two x.
The same kind of question is reported as an optional simulate-it-in-Python step in HRT's probability phone screen.
To answer it we need what a density is, the CDF that describes it, and one trick; then a disk, a wait, and areas on a square.

## 2. Intuition

A uniform number between zero and one is equally likely anywhere, so the chance of landing in an interval is its length.
Draw it as a flat curve at height one. That is a density: a curve whose area over an interval is the chance of landing there.
On an interval from a to b the flat height is one over b minus a, so a probability is a length over a length.
A single point has chance zero, so the height is not a chance and can exceed one.
The density two x is a line from zero up to two. Its triangle has base one and height two: area one, as a chance must be.
Below one half, the triangle has base a half and height one, so area a quarter.
So a quarter of our numbers must land below a half.
A uniform below a quarter must be pushed up to below a half, and a square root does it: the root of a quarter is a half.

## 3. Derivation

The running area under a density is the CDF, step ten's chance of at most x: F of x.
For two x, the area up to x is a triangle with base x and height two x: half of that, F of x is x squared.
Now take X equal to the square root of U. X is at most x exactly when U is at most x squared.
A uniform is below x squared with probability x squared, a length. So the chance that root U is at most x is x squared.
That is the CDF we wanted. The density is the slope of the CDF, so root U has density two x.
In general, if F is continuous and increasing and U is uniform, then F inverse of U has CDF F.
Apply F to both sides of the inequality: an increasing F keeps it.
Then a uniform is below F of x with probability F of x.
That is the universality of the uniform: to simulate anything whose CDF you can invert, sample U and invert.
An aside for chapter eight: two independent uniforms are both below x with chance x squared, so their larger is distributed like root U.
Step two's stopping values averaged the larger of a roll and a number; for a uniform roll that takes an integral, and the next step needs none.

## 4. Demonstration

First, a uniform point in the unit disk. The tempting recipe takes the radius equal to U and the angle two pi times a second uniform.
Here are forty draws, with U evenly spaced to keep the picture clean. The points pile up near the centre.
Within radius a half sit half of the points, but only a quarter of the disk's area.
The chance of landing within radius r must equal the area share, r squared. That is our CDF again, so the radius is root U.
The same forty values of U through a square root spread evenly: ten of forty within radius a half, a quarter, as the area says.
Second, an exponential, the waiting time of step eighteen. Its CDF is one minus e to the minus lambda x, where lambda is the rate.
Invert it: x is minus the log of one minus u, over lambda. One minus U is also uniform, so minus log U over lambda works too.
For lambda equal to two, X above one means U below e to the minus two. The chance is zero point one three five three.
Third, two people each arrive at a uniform time within one hour and wait fifteen minutes. What is the chance they meet?
Independent uniform arrival times make a point uniform on the unit square, as in step one's broken stick: a chance is an area.
They meet when the two times differ by less than a quarter of an hour. They miss when the gap is more.
The misses are two corner triangles, each with both legs three quarters: area one half times three quarters squared.
Two of them make nine sixteenths. So they meet with chance one minus nine sixteenths, seven sixteenths.
Fourth, estimate pi. Draw uniform points in the unit square and count those inside the quarter disk, x squared plus y squared below one.
The quarter disk has area pi over four and the square has area one, so the hit rate is pi over four: four times it estimates pi.
The error shrinks like one over root n, as chapter ten shows, so each extra digit, an error ten times smaller, costs a hundred times more points.

## 5. Back to the question

You have a uniform and want density two x. Say it: the CDF is x squared. Invert it: sample U and return the square root.
Then the check: the square root of U is below x exactly when U is below x squared, which has probability x squared.

## 6. Recap

A density integrates to one, its running integral is the CDF, and uniform probabilities are length ratios.
Universality: F inverse of U has CDF F. For density two x, F is x squared and X is the square root of U.
A uniform point in a disk has radius root U, not U: probability follows area.
An exponential is minus the natural log of U over lambda. Independent uniforms live on a square, where a meeting is an area: seven sixteenths.
Estimate pi by four times the hit rate of the quarter disk; each extra digit costs a hundred times the points.
The page has no demo. The chapter drill's first section codes all of these with seeded simulations, checks every page number, and sets an exercise.
