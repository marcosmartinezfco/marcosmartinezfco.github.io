# Binomial: counting successes

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- turn "exactly k of n independent tries" into one formula: choose which tries succeed, then multiply the chances;
- explain why those chances add to one, why two independent counts with the same chance add, and why counting failures is binomial too;
- answer a first-to-four series by playing all seven games, and "exactly two primes in six draws" aloud.

**Concepts used.**
- Choosing k positions out of n, and n choose k: TAUGHT IN STEP 4 (counting). Vandermonde's identity: TAUGHT IN STEP 4 (counting, the committee story).
- Probability as favourable over total, and chances of events that cannot happen together adding: TAUGHT IN STEPS 5 and 6 (probability, inclusion-exclusion).
- A random variable as a number given to each outcome, and its PMF as the list of P(X = k): TAUGHT IN STEP 10 (random-variables).
- Independent trials, whose chances multiply: TAUGHT HERE (sections 2 and 3, in a line, from the card going back; the formal product rule for independent events is the subject of step 9).
- A success, a failure, and the binomial story (n independent trials, the same chance p, count the successes): TAUGHT HERE (section 2).
- The binomial PMF, by counting patterns: TAUGHT HERE (section 3).
- That the chances add to one, with the binomial theorem written out by expanding p plus one minus p: TAUGHT HERE (section 3).
- Counts add, and n minus X counts failures: TAUGHT HERE (section 4).
- Playing all the games of a series: TAUGHT HERE (section 4).
- Decimals and fractions: ASSUMED (school maths).

**Thread.**
1. The question: six draws with replacement from cards one to eighteen, exactly two primes. The tool is the binomial.
2. Intuition: seven primes, so each draw succeeds with p, independent because the card goes back; counting the successes is the binomial story.
3. Derivation: one pattern has a chance, choosing the positions counts the patterns, and together they give the PMF; why it adds to one.
4. Demonstration: the whole PMF for six draws; two facts from the story (counts add, failures are binomial); then a detour that shows the same tool on a series: play all seven games.
5. Back to the question: seven eighteenths, fifteen patterns, about zero point three one six four, and why it needs the card to go back.
6. Recap: the page's summary.

## 1. The question

Cards numbered one to eighteen are in a bag. You draw a card, note it and put it back, six times.
What is the chance that exactly two of the six cards are prime?
Prep sites report a question of this kind that asks for the average number of primes.
We want the whole distribution; averages wait for chapter four.
The tool is the binomial: first its story, then its formula, then a second job for it on series.

## 2. Intuition

Look at the cards. The primes are two, three, five, seven, eleven, thirteen and seventeen: seven of the eighteen.
So each draw is a prime with chance seven eighteenths. Call that chance p, and call drawing a prime a success.
Because the card goes back, every draw faces the same bag. Each draw is a fresh trial with the same p, independent of the others.
Six independent trials, and we count the successes. Call the count X: a random variable, a number for each six-draw outcome, as in step ten.
That story is the binomial: n independent trials with the same chance p, counting the successes.
We write X is Bin of n and p, here with n equal to six.

## 3. Derivation

Take one pattern of six draws: the first two prime, the other four not.
A draw that is not prime, a failure, has chance one minus p, which is eleven eighteenths.
The draws are independent, so the chances multiply: p twice, and one minus p four times.
Any other pattern with two primes, say the second and fifth draws, multiplies the same numbers in a different order, so it has the same chance.
How many such patterns are there? Choose which two of the six draws are prime: six choose two, fifteen, from step four.
Different patterns cannot happen together, so their chances add: fifteen times p squared times one minus p to the fourth.
For n trials and k successes, the same argument gives n choose k, times p to the k, times one minus p to the n minus k.
That is the PMF, step ten's list of the chance of each count k.
Do the chances for k from zero up to n add to one? They must: every outcome has exactly one number of successes.
Algebra agrees. Expand p plus one minus p, n times over: each factor picks success or failure, and grouping by successes gives these same terms.
So the total is p plus one minus p, to the power n, which is one. That is the binomial theorem.

## 4. Demonstration

Here is the whole list for six draws: one bar for each count from zero to six.
The tallest bar is two, at about zero point three one six four. That is our answer, and the most likely count.
The bars add to one, as promised.
Now two facts that come straight from the story.
Take our count X of the first six draws, and six more draws with their own count Y.
Together that is twelve independent draws with the same p, so X plus Y is binomial with n twelve.
Counts add, as long as the trials are independent and p is the same.
Split the k successes between the two halves: the p's factor out of every term, and what is left is Vandermonde from step four, twelve choose k as a sum over the split.
Second fact: count failures instead. Six minus X counts the draws that are not prime, each with chance one minus p, so six minus X is Bin of six and one minus p.
So two primes is the same event as four non-primes: six choose four equals six choose two, the same fifteen patterns.
The binomial has a second job, on series.
A team wins each game with chance zero point six, independently of the other games, and the series goes to the first to four wins.
Here is the trick: pretend all seven games are played, even after the series is decided. The extra games cannot change who reached four first.
Whoever wins at least four of the seven wins the series, since the other team then has at most three.
So it is binomial, with n seven and p zero point six.
Add the chances of four, five, six and seven wins.
Zero point two nine zero three, zero point two six one three, zero point one three zero six, and zero point zero two eight zero.
The total is zero point seven one zero two, which is eleven thousand ninety-seven over fifteen thousand six hundred twenty-five.
A recursion over first to four gives the same number, with more work. Playing all the games is the faster route.

## 5. Back to the question

Back to the six cards. Seven primes out of eighteen, so p is seven eighteenths.
Choose which two of the six draws are prime: fifteen.
Times seven eighteenths squared, times eleven eighteenths to the fourth: about zero point three one six four. Say it that way aloud.
That works only because the card goes back: independent trials, with the same p every time.
Without putting the card back, the draws depend on each other, so the count is no longer binomial; the next step counts it another way, the hypergeometric.

## 6. Recap

Count the successes in n independent trials with the same chance p.
The chance of k is n choose k, times p to the k, times one minus p to the n minus k.
Those chances add to one; independent binomials with the same p add; and n minus X, the failures, is binomial with one minus p.
For a series, play all the games: whoever wins at least four of seven wins the first to four.
The page also has six coins against five, settled by symmetry, and a dice game whose payoff is linear in a binomial count.
The page has no demo. The chapter drill, after step twelve, has the series with other chances, six coins against five with a biased coin, and timed problems.
