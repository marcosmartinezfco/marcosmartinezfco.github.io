# Exponential waits and the bus paradox

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "buses come at random, one every ten minutes; how long do you wait, and how long ago did the last bus leave?": ten and ten, so the gap you land in is twenty, against five for a timetable;
- say where the exponential comes from (a geometric wait cut into ever finer slices), that its tail is e to the minus lambda t and its mean one over lambda, and why it has no memory;
- race independent exponentials (rates add, each wins with its share of the rate) and use no memory after the first arrival for the larger of two waits;
- say why you land in long gaps, and read the wait off E of G squared over two E of G.

**Concepts used.**
- Conditional chance, "A given B" as A and B over B: TAUGHT IN STEP 7 (conditioning video).
- Independent events, chances multiply: TAUGHT IN STEP 9 (conditioning-traps video).
- The tail sum for an average: TAUGHT IN STEP 13 (expected-value video); here its continuous form, an integral, is school maths (ASSUMED).
- The slices of a minute, the geometric wait one over p with its restart, the Poisson count and its pmf, merged streams adding rates (desks three plus two): TAUGHT IN STEP 15 (waiting-times video).
- The limit of one minus lambda h to the power t over h, school integrals (the integral of e to the minus lambda t, E of G squared for an exponential): ASSUMED (school maths); the E of G squared integral is quoted, not derived.
- The exponential law, its tail and mean, no memory, the Poisson process as exponential gaps, the minimum and the race, the larger of two waits, the bus paradox, the length-biased gap and the formula E of G squared over two E of G (stated, then checked on two cases): TAUGHT HERE.
- The CDF as one minus the tail: TAUGHT IN STEP 16 (densities-and-uniform video, which promised "the waiting time of step eighteen" and its CDF); this video pays that promise and builds the tail from slices.

**Thread.** The opening question is the bus: how long do you wait, and how long ago did the last bus leave?
1. The question: reports give no rules, so we state them as slices of time; the tempting answer is five.
2. Intuition: one run of random buses; you land in a long gap; a timetable gives five, so random buses should give more, and we need the law of the wait.
3. Derivation: the wait is a geometric wait in slices, whose tail is e to the minus lambda t, its mean one over lambda, and it has no memory; so your wait and the time since the last bus are both ten, the gap you land in is twenty, and the length-bias formula says why.
4. Demonstration: a seeded simulation agrees; then, because interviewers change the rules, the race of two lines and the larger of two waits.
5. Back to the question: the spoken answer.
6. Recap, and where the practice is.

## 1. The question

Buses arrive at random, one every ten minutes on average. You walk up at a random moment.
How long do you wait on average, and how long ago did the last bus leave?
Reports of this question, from an Optiver round, give no rules, so we state ours.
As in step fifteen, cut time into tiny slices of h minutes, each holding a bus independently of the others.
The chance of a bus in a slice is lambda h, where the rate lambda is one tenth per minute.
The tempting answer is five, half of the ten-minute gap. Let us look at what random buses do.

## 2. Intuition

Here are one hundred minutes of random buses, one tick each. Some gaps are short and some are long.
You walk up at a random moment, marked here. Your wait runs forward to the next bus; the time since runs back.
You landed in the longest gap of the run. Long gaps cover more of the timeline, so a random moment falls in them more often.
A timetable, one bus exactly every ten minutes, gives you anywhere from zero to ten minutes with equal chance: five on average.
So we expect more than five with random buses, since you land in long gaps. How much more depends on the law of the wait.

## 3. Derivation

Write T for the wait until the next bus. No bus for t minutes means all t over h slices are empty.
Each slice is empty with chance one minus lambda h, so the chance that T exceeds t is that to the power t over h.
Cut finer and finer and this settles on e to the minus lambda t. Step fifteen had rate three and one minute: e to the minus three.
So the chance that T exceeds t is e to the minus lambda t. A wait with this tail is called exponential: the law step sixteen sampled, and one minus this tail is its CDF.
Its average uses step thirteen's tail sum, with the sum made continuous: add the tail e to the minus lambda t over all times t.
That school integral is one over lambda: at rate one tenth, ten minutes. It matches step fifteen's geometric wait: one over lambda h slices of h minutes.
Now suppose you have already waited s minutes. The chance of t more is conditional, from step seven: both events over the given one.
Past s plus t implies past s, so the top is e to the minus lambda times s plus t; the bottom is e to the minus lambda s.
The ratio is e to the minus lambda t, the same as a fresh wait. The exponential has no memory, like step fifteen's restart.
A bus process built from independent slices is called a Poisson process: counts in a window are Poisson, and gaps between buses are independent exponentials.
Back at the stop: slices after you arrive are independent of the past, so by no memory your wait is a fresh exponential. Mean ten.
Run the film backwards. The slices before you have the same chance, so the time since the last bus is also exponential, mean ten.
So the gap you landed in is ten plus ten: twenty minutes, twice the average gap of ten. That is the paradox.
Why is it twice? A moment lands in a gap with chance proportional to its length g, so each gap g counts g times.
The landed gap therefore averages E of G squared over E of G, for G a random gap. Inside it you land evenly, so your wait is half.
So the average wait is E of G squared over two E of G. We state this and check it on the two cases we have.
A timetable has G equal to ten: a hundred over twenty is five, as we said.
An exponential has E of G squared equal to two over lambda squared, a school integral. Divided by two over lambda: one over lambda, ten.

## 4. Demonstration

Algebra says ten, ten and twenty. Now play it: a seeded simulation of many random buses and many random arrival moments.
The average wait is about ten, the time since the last bus about ten, the gap you land in about twenty. A timetable gives five.
Interviewers change the rules, and the same slices answer. First, two bus lines race.
Line A averages ten minutes, line B fifteen, independent. The chance that neither has come by time t is the product of their tails, from step nine.
The rates add, as step fifteen's desks did: one tenth plus one fifteenth is one sixth. The first bus of either line averages six minutes.
The first bus comes in some slice, and there it is A's with chance its share of the rate: one tenth over one sixth, three fifths.
Next, two independent waits of mean one: how long until both have arrived? Rates add, so the first arrives at rate two: after one half on average.
Then, with no memory, the other wait starts afresh: one more. One half plus one: three halves.

## 5. Back to the question

Back to the bus stop. No memory: the wait for the next bus is a fresh exponential gap, ten minutes.
Run the film backwards: the last bus left ten minutes ago, on average. So the gap you landed in is twenty, twice the average gap.
Long gaps catch more people. A fixed timetable would give five; random buses give ten, with the same average gap.

## 6. Recap

The exponential has tail e to the minus lambda t, mean one over lambda, and no memory; a Poisson process has independent exponential gaps.
Independent exponentials race: rates add, and each wins with its share of the rate.
After the first arrival the other wait starts afresh, so the larger of two waits of mean one averages one half plus one.
You land in long gaps more often: the wait is E of G squared over two E of G; ten for exponential gaps, five for a timetable.
The page has the variants and interview problems; the chapter drill, continuous random variables, simulates the bus and the race, with exercises and a timed set.
