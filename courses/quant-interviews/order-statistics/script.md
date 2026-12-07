# Order statistics: the k-th smallest of n uniforms

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "four independent uniform numbers: the expected largest, second largest and smallest?" with four fifths, three fifths and one fifth, and say why in one breath: four points cut the stick into five pieces of average one fifth;
- get the largest by its CDF, the k-th smallest by symmetry with a fifth point (no integral) or by counting, and know that it is a Beta;
- price an auction, a range, a best-of-offers and the median of three from the same pieces, and know the longest of the pieces needs a different argument.

**Concepts used.**
- Counting arrangements, n factorial: TAUGHT IN STEP 4 (counting). Splitting draws into groups, n factorial over the factorials of the group sizes: TAUGHT IN STEP 25 (multinomial-counts).
- A broken stick as uniform points, and a chance as a length or an area: TAUGHT IN STEP 1 (interview-method) and STEP 16 (densities-and-uniform).
- Independent draws, chances multiply; the CDF, "at most k", and the corner trick for a maximum (two dice): TAUGHT IN STEP 9 (conditioning-traps) and STEP 10 (random-variables).
- The CDF of root U is x squared, and the aside that the larger of two uniforms has that law: TAUGHT IN STEP 16 (densities-and-uniform), which pointed to this chapter; paid here.
- The tail sum, the average of a payout as the sum of the chances of reaching each level: TAUGHT IN STEP 13 (expected-value); here only its continuous version, the area above the CDF.
- The staging of a maximum of waits (the first of several ends after one over the number of waits, then the rest restart): TAUGHT IN STEP 18 (exponential-and-waiting, for two waits); extended here to four. The Poisson process and its exponential gaps: STEP 18.
- Symmetry of iid draws, every ordering equally likely, so every rank equally likely: TAUGHT IN STEP 17 (iid-symmetry).
- The Beta family, its density, its mean a over a plus b and the fact that it is the a-th smallest of a plus b minus one uniforms: STATED IN STEP 29 (gamma-and-beta), which promised this step's reason; the reason is TAUGHT HERE. The share of Gamma waits being Beta and independent of the total: STATED IN STEP 29, used here.
- The k-th smallest as an order statistic, the density by counting, the mean k over n plus one, the n plus one pieces and their equal average (subtracting neighbours), the median of three, the Poisson arrivals as sorted uniforms (stated), the longest of the pieces (stated, from the Beta-Gamma idea): TAUGHT HERE.
- Integrals of powers of x, areas under simple curves, the log of n: ASSUMED (school maths).

**Thread.** The opening question is the four uniforms: largest, second largest and smallest.
1. The question: the largest has a quick route; for the others we need the picture of points cutting a stick.
2. Intuition: dots on a stick, five pieces, a seeded simulation whose averages sit at the fifths; a guess to prove.
3. Derivation: the largest by its CDF (and the smallest by a mirror) confirms the guess; a fifth point and symmetry proves it for every k, and subtracting neighbours gives the equal pieces; counting gives the density and pays step twenty-nine's debts.
4. Demonstration: auction, range, offers, median of three, Poisson arrivals, and a detour, said aloud, for the longest piece, which the pieces' averages cannot give; then the largest of ten under three laws.
5. Back to the question: the spoken answer.
6. Recap, and where the practice is.

## 1. The question

You draw four independent uniform numbers between zero and one. What are the expected values of the largest, the second largest and the smallest?
Questions of this kind are reported on prep sites and Glassdoor with no rules given, so we state ours: independent, and uniform.
Sort the four draws. The k-th smallest is called an order statistic: the smallest is first, the largest is fourth.
The largest has a quick route through the CDF. For the middle ones we need a picture: the draws cutting a stick into pieces.

## 2. Intuition

Here is the stick from zero to one, with four draws as dots. Sorted left to right, they are the first to fourth smallest.
Four dots cut the stick into five pieces: one before the first dot, three between neighbours, and one after the last.
Draw again and the dots land elsewhere. The pieces change, but there are always five.
Now repeat twenty thousand times, seeded, and average the position of each sorted dot. Where do the averages land?
They land near one fifth, two fifths, three fifths and four fifths, as if the five pieces all had the same average length.
That is our guess: five pieces of average one fifth, so the k-th smallest sits k pieces up. Now to prove it.

## 3. Derivation

Start with the largest, as with the two dice of step ten. It is at most x exactly when all four are.
Each draw is at most x with chance x, a length, and the draws are independent, so the chances multiply: x to the fourth.
For two draws that is x squared, the CDF of root U in step sixteen: the larger of two uniforms is distributed like root U.
A number between zero and one averages the area above its CDF curve: step thirteen's tail sum, with area for a sum.
The area under x to the fourth is one fifth, school maths, so the area above is one minus one fifth: four fifths.
For the smallest, all four must exceed x: one minus x, to the fourth. Mirroring every draw turns the smallest into one minus the largest: one fifth on average.
The largest and the smallest match the picture. For the middle ones we need an argument that works for every k.
Add a fifth draw, U, independent of the four. Given the four, U lands below the k-th smallest with chance equal to that value.
Averaging over the four, the chance that U lands below the k-th smallest is the average of the k-th smallest.
Now look at all five. U is below the k-th smallest of the other four exactly when U is among the k smallest of the five.
By the symmetry of step seventeen, U is equally likely to take any of the five ranks, so that chance is k over five.
So the k-th smallest averages k over five. The largest, k equal four: four fifths, as the CDF said. Then three fifths, and one fifth.
Subtract neighbours, counting zero and one as the ends: all five pieces average one fifth, which is what the simulation suggested.
The mean needs no more, but the whole law comes from one count. When is the third smallest of four in a thin window at x?
When one draw is in the window, two are below x and one above. The split count of step twenty-five gives twelve ways.
Each way has chance x squared, times one minus x, times the window width. So the density is twelve x squared times one minus x.
In general, the k-th smallest of n draws has density n factorial over k minus one factorial and n minus k factorial,
times x to the k minus one, times one minus x to the n minus k.
That is a Beta with a equal to k and b equal to n minus k plus one.
So step twenty-nine's statement is proved: Beta of a and b is the a-th smallest of a plus b minus one uniforms.
Its mean, a over a plus b, is k over n plus one: the symmetry answer again, which is the reason step twenty-nine promised.

## 4. Demonstration

Put it to work with a second-price auction. Seven bidders have independent values, uniform on zero to one; the highest wins and pays the second-highest.
What is the expected price, and what does the winner keep? Seven points cut the interval into eight pieces of average one eighth.
The highest value is seven pieces up: seven eighths. The second highest is six pieces up: six eighths, three quarters, the price.
The winner keeps the difference, one piece: an eighth.
Pieces also give ranges. Ten uniform draws leave eleven pieces. The smallest averages one eleventh, the largest ten elevenths: a range of nine elevenths.
Next, five independent offers, each uniform between ninety and one hundred and ten, and you take the best.
Five draws make six pieces, so the best is five sixths up the range: ninety plus twenty times five sixths, one hundred and six point six seven.
Now the median of three. By the same count, it has density six x times one minus x, with mean a half.
Its chance of being below a quarter is the area under that curve up to a quarter. The school integral gives five thirty-seconds.
Waiting hides order statistics too. Given exactly n arrivals of a Poisson process in a window, their times are n uniform points, sorted.
We state it; it follows from step eighteen's exponential gaps. Three buses in an hour come on average at minutes fifteen, thirty and forty-five.
Last, a classic, and a detour: piece averages are not enough. Cut a stick at three uniform points. How long is the longest piece, on average?
The longest is not one fixed piece, so we need more. The four pieces behave like four independent exponentials of mean one, over their total.
The ratio does not depend on the total: the Beta-Gamma idea of step twenty-nine. We state it for pieces; the drill checks it by simulation.
So the longest piece times the total is the largest exponential. The longest piece does not depend on the total, so the average of the product is the product of the averages.
Race the four exponentials, as in step eighteen: the first ends after a quarter on average, then the next of three after a third.
Then a half, then one. The largest averages one plus a half plus a third plus a quarter: twenty-five twelfths.
The total of the four averages four. So the longest piece averages twenty-five twelfths over four: twenty-five forty-eighths, about point five two.
Compare the largest of ten draws under three laws. Uniform on zero to one: ten elevenths, point nine one, with no room above one.
Exponential of mean one: the same staging sum, up to a tenth, two point nine three. It keeps growing like the log of n.
Standard normal: one point five four, found numerically. Picking the best of many noisy draws is the selection problem of Statistics for traders.

## 5. Back to the question

Four uniform draws have expected largest four fifths, second largest three fifths, and smallest one fifth.
Say it in the interview: four points cut the stick into five pieces of average one fifth.
The largest sits four pieces up, the second largest three, the smallest one.
Then add the check: a fifth point, and where it ranks. It is below the k-th smallest with chance k over five.

## 6. Recap

The largest of n uniforms has CDF x to the n and mean n over n plus one; the smallest exceeds x with chance one minus x, to the n.
The k-th smallest of n is a Beta of k and n minus k plus one, with mean k over n plus one, by counting or by symmetry.
The n points cut the stick into n plus one pieces of average one over n plus one: auctions, ranges and best-of-offers follow.
Given exactly n Poisson arrivals, their times are sorted uniforms; the longest of the pieces from three cuts averages twenty-five forty-eighths.
The page has the variants and interview problems. The chapter drill, transformations, simulates all of this, with exercises and a timed set.
