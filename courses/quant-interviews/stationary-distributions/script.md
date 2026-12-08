# Where does it spend its time? Stationary distributions and return times

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- say what a stationary distribution is, find one from the balance equation pi P equals pi or, faster, from detailed balance, and read it as the share of time spent in each state;
- turn that share into the mean return time, one over pi i, and on a graph get both from the degrees: pi v is the degree over two E, which gives the knight in a corner one hundred sixty-eight moves and a king one hundred forty;
- say what the claim needs: classes, transient and recurrent states, irreducible chains, and what a period does and does not break.

**Concepts used.**
- Average, linearity, the tail sum: TAUGHT IN STEP 13 (expected-value). A wait for a first success of chance p lasts one over p on average (the geometric wait): TAUGHT IN STEP 15 (waiting-times).
- First-step analysis: TAUGHT IN STEP 31 (conditional-expectation) and used in STEP 38 (markov-chains).
- State, the Markov property, the transition matrix P (rows add to one), the volatility chain with calm stays calm nine tenths and volatile stays volatile seven tenths, the ant on the cube with eight corners: TAUGHT IN STEP 38 (markov-chains). This video says in one line what a chain and its matrix are; it does not use step 38's cube numbers.
- The law of large numbers, which needs independent draws: TAUGHT IN STEP 36 (law-of-large-numbers); named here only to say it does not cover a chain.
- Stationary distribution, pi P equals pi, the balance equation, detailed balance and why it implies pi P equals pi, return time one over pi i, a graph with edges and degrees, pi v is degree over two E: TAUGHT HERE.
- Communicating classes, transient, closed and recurrent classes, irreducible, period (the greatest common divisor of the possible return lengths), aperiodic: TAUGHT HERE.
- Fractions, adding along a row, a greatest common divisor, the colours of a chessboard: ASSUMED (school maths).

**Thread.** The opening question is "a knight does a random walk from a corner of a chessboard: on average, how many moves until it is back in that corner?". Step 38 ended by asking where a chain spends its time in the long run; section 1 says this video answers it.
1. The question: sixty-three first-step equations would do it; the plan is to find the share of time in the corner and turn it into a return time.
2. Intuition: on a two-state chain, a simulation shows the share of time settling; the equation pi P equals pi finds it; the visits are spaced one over pi apart, which gives the return time, checked by first steps.
3. Derivation, to find pi for sixty-four squares without solving: detailed balance, why it works, an inventory chain, then a walk on a graph gives pi v as degree over two E; then, before trusting it, the classes of a five-state chain say what the claim needs.
4. Demonstration: the knight's boxes, edges and degrees give one hundred sixty-eight, a simulation agrees; a king and the cube reuse the method; the knight's period shows what a period breaks and what it does not.
5. Back to the question, said as in an interview.
6. Recap.

## 1. The question

A knight starts in a corner of a chessboard and makes a uniformly random legal knight move at every step. On average, how many moves until it is back in that corner?
A puzzle of the same kind as the random-walk questions reported on prep sites for SIG, HRT and Jump. The rules are this page's own: sixty-four squares, every legal move equally likely.
First-step equations, as in step thirty-eight, would need sixty-three unknowns. That step ended by asking where a chain spends its time in the long run: the answer is a shortcut, through the share of time in the corner.

## 2. Intuition

First a small chain, to see both parts. A market is calm or volatile each day. Calm stays calm with chance point nine, and volatile stays volatile with chance point seven.
So calm turns volatile with chance point one, and volatile turns calm with chance point three. Tomorrow depends only on today: a Markov chain, as in step thirty-eight.
Simulate it twice, once starting calm and once starting volatile, and track the share of days spent volatile.
Both runs settle near one quarter, whichever state they start in.
Step thirty-six's law of large numbers needed independent draws, and these days depend on each other, so it does not prove this.
We take it as a fact for chains where every state can reach every other, and say later exactly what it needs. Call the long-run shares pi, the Greek letter, one for each state.
If the shares have settled, one more step must leave them unchanged. With P the table of move chances from step thirty-eight, that is pi P equals pi: a stationary distribution, Blitzstein section eleven point three.
Write it for calm. After a step, calm days that stay calm count point nine, and volatile days that turn calm count point three. So pi calm equals point nine pi calm plus point three pi volatile.
Move point nine pi calm across: point one times pi calm equals point three times pi volatile. What leaves calm each day equals what enters it.
So calm has three times the share of volatile, and the two shares add to one: three quarters calm, one quarter volatile, as the simulation found.
Now the second part, the return time. Over a long run of n days, about n over four of them are volatile: that many visits, spread through the run.
So the gaps between visits average n divided by n over four: four days. In general, the mean return time to state i is one over pi i.
Check it by first steps. From volatile, with chance point seven we are volatile again after one day, and with chance point three we are in calm.
From calm, volatile arrives with chance point one each day: a geometric wait, ten days on average, from step fifteen.
So the return time is one plus point three times ten: four days. One over one quarter is four as well: the two routes agree.

## 3. Derivation

Back to the knight: we need its share in the corner. Solving pi P equals pi for sixty-four squares is heavy, so we look for a shortcut: guess pi, and check one pair of states at a time.
Detailed balance: for every pair of states i and j, pi i times the chance to go from i to j equals pi j times the chance to go from j to i. This is Blitzstein section eleven point four.
Why that is enough: add the balance over every i. The left side adds up to the share arriving at j in one step. The right side is pi j times the chances out of j, which add to one.
So the shares arriving at j equal pi j: that is pi P equals pi. Any guess that balances pair by pair is stationary, once its shares are scaled to add to one.
Try it on an inventory. Stock sits at zero to four units. Each day it goes up one with chance one third and down one with chance two thirds, and at an end it stays put.
Balance between level k and level k plus one: pi k times one third equals pi k plus one times two thirds. So each level up has half the share of the level below.
So pi is proportional to one, a half, a quarter, an eighth, a sixteenth. Times sixteen: sixteen, eight, four, two, one, which add to thirty-one.
The shares are sixteen, eight, four, two and one thirty-firsts. We only checked neighbours: levels that are not neighbours have no direct move, so both of their flows are zero.
A walk on a graph, drawn here as the cube: dots joined by edges, each step taking a uniformly random edge. A dot of degree d, meaning d edges, moves to each neighbour with chance one over d.
Guess pi v is proportional to the degree of v. Each edge adds one at both its ends, so the degrees add to two E, E the edge count: twelve edges, twenty-four. So pi v is degree over two E.
Check balance along an edge from v to w: pi v times one over the degree of v is one over two E, because the degrees cancel, and the same holds from w back to v.
So a random walk on a graph spends time in proportion to degree, and the return time to v is two E over its degree.
Before we trust any of this, the chain must not get stuck anywhere. Say two states communicate when each can reach the other; that splits a chain into classes.
Here is a chain of five states. From zero it goes to one. From one, to zero or to two, half each. From two it stays or goes to three, half each. Three and four swap with certainty.
Zero and one reach each other: one class. Two reaches three, but nothing gets back to two: a class of its own. Three and four are a class too.
A class the chain can leave and never return to is transient: zero and one, and two. A class it cannot leave is closed and recurrent: three and four. Sooner or later the chain is there for good.
Transient states get no share of the long run. The stationary distribution lives on the closed class alone, and balance between three and four makes it a half and a half.
A chain with one class, where every state reaches every other, is called irreducible. That, with finitely many states, is what the shares and the return times need.

## 4. Demonstration

Now the knight, one count at a time. A move goes two squares one way and one square the other, so it fits inside exactly one box of two by three or three by two squares.
Every such box holds exactly two knight moves. Here they are, for a box two squares tall and three wide.
A box of that shape can start in any of seven rows and six columns: forty-two boxes. The same for three tall and two wide: forty-two more. Eighty-four boxes in all.
So the knight's graph has eighty-four times two: one hundred sixty-eight edges. Its degrees add to twice that: three hundred thirty-six.
Write each square's degree on the board. Corners have two moves, the middle has eight, and the sixty-four numbers add to three hundred thirty-six, as the box count said.
The corner's share is two over three hundred thirty-six. Its return time is three hundred thirty-six over two: one hundred sixty-eight moves.
Check by simulation: one seeded run of four hundred thousand knight moves, counting the visits to the corner. The average gap between visits comes out close to one hundred sixty-eight.
Same method, another piece. A king on this board has eight rows of seven horizontal edges, fifty-six, and eight columns of seven vertical edges, fifty-six.
Each of the forty-nine two-by-two blocks has two diagonals: ninety-eight. That is two hundred ten edges, the degrees add to four hundred twenty, and a corner has three: one hundred forty.
The ant on the cube of step thirty-eight: every corner has three edges, there are twelve edges, the degrees add to twenty-four, so every corner has share one eighth. The ant returns to its start in eight steps on average.
One loose end: the knight's colour. Every move flips the colour, so a return takes an even number of moves, and two is possible: out and back. The period, the greatest common divisor of the return lengths, is two.
So after n moves the knight is on one colour only, flipping every move: its distribution never settles. That needs an irreducible chain that is also aperiodic, period one: Blitzstein sections eleven point two and eleven point three.
But the time share and the return time one over pi do not need that, since a long run averages out the flipping. The simulation just showed it: a periodic walk, gaps averaging close to one hundred sixty-eight.

## 5. Back to the question

Back to the knight, said as in an interview. A random walk on a graph spends time in proportion to degree.
Every box of two by three or three by two holds two moves, and there are eighty-four boxes: one hundred sixty-eight edges, and the degrees add to three hundred thirty-six.
A corner has degree two, so the knight is in the corner two over three hundred thirty-six of the time, and it comes back every one hundred sixty-eight moves on average.
The knight alternates colours, so it is periodic, but that does not change the share of time. The answer is one hundred sixty-eight moves.

## 6. Recap

A stationary distribution satisfies pi P equals pi. For an irreducible chain it gives the long-run share of time, and the mean return time to state i is one over pi i.
Detailed balance, pi i times p i j equals pi j times p j i, lets you guess pi and check one pair of states at a time.
On a graph, pi v is the degree over two E: the knight in a corner returns in one hundred sixty-eight moves on average, and a king in one hundred forty.
A period stops the distribution from settling, but not the time shares or the return times. Transient states carry no share.
The page has two more problems of this kind, the running total of a die modulo six and four balls in two urns, and the chapter drill has more to practise on.
