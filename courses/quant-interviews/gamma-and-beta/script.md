# Gamma and Beta: the n-th arrival and a coin you do not know

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "a coin has an unknown chance of heads, every chance equally likely; seven heads in ten flips; what is the chance the next flip is heads, and how likely is it that the chance is above a half?": two thirds, and two hundred twenty-seven over two hundred fifty-six;
- say what a Beta belief is, update it by adding the head and tail counts, and read the next-flip chance off its mean;
- turn "is the n-th arrival after t?" into a Poisson count, and price a wait for the third bus;
- use, as a stated fact, that the share of two independent Gamma waits is Beta and independent of their total.

**Concepts used.**
- Probability as a count over a count, and a flat density with chance as area under it: TAUGHT IN STEP 5 (probability) and STEP 16 (densities-and-uniform).
- Conditional chance, Bayes' rule as prior times likelihood, and the law of total probability: TAUGHT IN STEP 7 (conditioning) and STEP 8 (bayes).
- "Independent given p": the flips share a hidden p, so their chances multiply only once p is known; used as in step 8's trades given the day. Bare "independent" is step 9's product rule (conditioning-traps).
- The binomial count of successes in independent tries: TAUGHT IN STEP 11 (binomial).
- The average of a sum is the sum of the averages, and an average over cases: TAUGHT IN STEP 13 (expected-value).
- The r-th success takes r over p, the Poisson count of arrivals: TAUGHT IN STEP 15 (waiting-times).
- Exponential gaps, the Poisson process and a Poisson count in a window: TAUGHT IN STEP 18 (exponential-and-waiting).
- The sum of two independent exponentials has density s e to the minus s (the second arrival): TAUGHT IN STEP 28 (sums-and-convolutions); this video pays that step's promise of the Gamma.
- The integral of a power of x on zero to one (for the two mean checks): ASSUMED (school maths).
- Beta of a and b, adding the counts, the mean a over a plus b (stated, checked on two cases), Beta as the a-th smallest of a plus b minus one uniforms (stated), the Beta tail as a binomial sum, Gamma of n and the rate as the n-th arrival time and its Poisson tail, and the Beta-Gamma statement (stated, checked by simulation, never proved here): TAUGHT HERE.

**Thread.** The opening question is the unknown coin.
1. The question: the tempting answer, seven tenths, ignores what we believed before; we need to hold a belief about p itself and update it.
2. Intuition: a belief is a curve over p; each flip multiplies it by p or one minus p and rescales; ten flips give a curve proportional to p to the seventh times one minus p cubed.
3. Derivation: that curve is a Beta of eight and four, and the rule is to add counts; the next flip uses the mean; the tail above a half is a binomial sum. Then a detour, said aloud: the Gamma family, a clock instead of a coin, and the way the two families meet.
4. Demonstration: an update with a prior of two and two, two heads in a row, the third bus, and a simulation of the Beta-Gamma statement.
5. Back to the question: the spoken answer.
6. Recap, and where the practice is.

## 1. The question

A coin has an unknown chance p of heads. Before you flip it, every p between zero and one is equally likely.
You flip it ten times and see seven heads.
What is the chance the next flip is heads, and how likely is it that p is above a half?
This is Laplace's rule of succession, a classic. Given p, the flips are independent: each lands heads with chance p.
The tempting answer is seven tenths, the share of heads so far. It forgets what we believed before the flips.
So we need to hold a belief about p itself, and a rule to update it. The tool is the Beta distribution.

## 2. Intuition

Draw our belief about p as a curve over zero to one: a density, as in step sixteen. Before any flip it is flat.
Flip once and see heads. Heads is more likely when p is large, by a factor of p itself: the chance of the evidence, given p.
So multiply the curve by p, then rescale so the area is one again. That is step eight's Bayes rule: prior times likelihood.
A tail multiplies by one minus p instead. Watch all ten flips, seven heads and three tails: the curve leans right, then narrows.
The order does not matter, since multiplications commute. After the ten flips the curve is proportional to p to the seventh, times one minus p cubed.
Its peak sits at seven tenths. But the curve has a longer tail on the left, so its average is lower.

## 3. Derivation

A curve proportional to x to the a minus one, times one minus x to the b minus one, is called Beta of a and b.
The flat curve is Beta of one and one. Ours has a minus one equal to seven and b minus one equal to three: Beta of eight and four.
In general, Beta of a and b after h heads and t tails becomes Beta of a plus h and b plus t. The old numbers act as pseudo-flips.
Now the next flip. Given p it is heads with chance p, so we average p over our belief: the mean of the curve.
That is step eight's total probability again, with a continuum of coin types instead of two. The mean of Beta of a and b is a over a plus b.
We state that formula; for whole a and b, step thirty, order statistics, gives the reason. Two checks: the flat curve has mean one half, one over two.
And Beta of two and one is the curve two x, whose mean is the integral of two x squared: two thirds, two over three. Both match.
So for Beta of eight and four the next flip is heads with chance eight over twelve: two thirds, a little under seven tenths.
The flat start counts as one head and one tail of pseudo-flips, which pulls the estimate back towards one half.
Now the second half of the question: how likely is p above a half? Here is another way to see a Beta.
For whole a and b, Beta of a and b is the a-th smallest of a plus b minus one independent uniform points. We state this; step thirty derives it.
So Beta of eight and four is the eighth smallest of eleven uniform points on the line from zero to one.
It is above a half exactly when at most seven of the eleven points fall below a half.
Each point falls below with chance a half, independently: that is a binomial count, step eleven. Eleven fair flips, at most seven heads.
There are two thousand forty-eight outcomes. Eight or more heads number one hundred sixty-five, fifty-five, eleven and one: two hundred thirty-two. That leaves one thousand eight hundred sixteen.
The chance is one thousand eight hundred sixteen over two thousand forty-eight; dividing top and bottom by eight, two hundred twenty-seven over two hundred fifty-six, zero point eight eight six seven.
That answers the coin. The same counting trick, with a clock instead of a coin, gives the other half of the title, so a detour: Gamma.
Buses come as a Poisson process of rate lambda, as in step eighteen. Call the time of the n-th bus T n.
It is the sum of n independent exponential gaps. Step twenty-eight added two of rate one, density s e to the minus s: this pays its promise. We call the law Gamma of n and lambda.
By step thirteen's sum rule its mean is n over lambda. With geometric gaps, step fifteen's r-th success took r over p.
Now the counting trick. The n-th bus is later than t exactly when fewer than n buses came in the first t minutes.
That count is Poisson with mean lambda t, as in step eighteen.
So the chance that T n exceeds t is the chance that a Poisson of lambda t is below n.
One more fact joins the two families. Take independent Gamma waits X and Y, for a and b arrivals, with the same rate.
Then X over X plus Y is Beta of a and b, and it is independent of X plus Y.
A two-variable change of variables proves it. We do not prove it here: we state it, and check it by simulation.

## 4. Demonstration

First, change the rules. Start from a mild belief near one half, Beta of two and two, and see three heads and one tail.
Add the counts: Beta of five and three, with mean five eighths. The flat start would give Beta of four and two, with mean two thirds.
A stronger prior pulls harder: the estimate stays nearer one half than it does from the flat start.
Second, two in a row. A flat prior, then three heads in five flips. What is the chance that the next two flips are both heads?
The belief is Beta of four and three, so the next flip is heads with chance four sevenths.
Suppose it is heads: the belief becomes Beta of five and three.
The flip after that is heads with five eighths. Multiply: five fourteenths, zero point three five seven one.
It is not four sevenths squared. The flips are independent only given p, and the first head changes what we believe about p.
Third, the buses. They come at rate one tenth per minute, so the third bus arrives after thirty minutes on average: three over one tenth.
It is later than thirty minutes exactly when at most two buses came in thirty minutes: a Poisson count with mean three.
Add the first three terms: one, three and nine halves, times e to the minus three. That is zero point four two three two.
Last, the Beta-Gamma statement, checked by simulation. Take two thousand pairs: X is a Gamma of two and Y a Gamma of three, both at rate one tenth.
Each dot is one pair: the total across, the share X over X plus Y up. The cloud has no tilt: the share ignores the total.
The average share is about zero point four, two fifths, the mean of Beta of two and three. Its correlation with the total is about zero.
Zero correlation is not independence, but it is the check we can run in a minute. The proof is the change of variables we skipped.
Use it. Arrivals come at rate one tenth, and the fifth arrival comes at minute fifty. When did the second arrive, on average?
The second arrival is a Gamma of two; the three gaps after it make a Gamma of three. So its share of the fifth is Beta of two and three.
That share is independent of the fifth's time, with mean two fifths: the second arrival came at fifty times two fifths, twenty minutes.
In one run it can come earlier or later, but on average it is twenty.

## 5. Back to the question

Back to the coin. A uniform prior is Beta of one and one. Seven heads, three tails: Beta of eight and four. Add the counts.
The next flip is heads with the mean: eight over twelve, two thirds, a little under seven tenths, because the prior pulls towards a half.
The chance that p is above a half is the chance of at most seven heads in eleven fair flips: one thousand eight hundred sixteen over two thousand forty-eight, eighty-nine percent.
Seven tenths was the answer with no prior. The Beta keeps what we believed before, and adds what we saw.

## 6. Recap

Beta of a and b lives on zero to one, with mean a over a plus b; a flat prior is Beta of one and one.
After h heads and t tails, Beta of a and b becomes Beta of a plus h and b plus t; the next flip is heads with the new mean.
For whole a and b, Beta of a and b is above x when at most a minus one of a plus b minus one uniforms fall below x: a binomial sum.
Gamma of n and lambda is the n-th arrival time, with mean n over lambda; it is after t when a Poisson of lambda t is below n.
Independent Gamma waits for a and b arrivals, at one rate, give a share that is Beta of a and b, independent of the total.
The page has the variants and interview problems. The chapter drill, transformations, simulates the coin, the buses and Beta-Gamma, with exercises and a timed set.
