# Name the states, write the matrix: hitting times and n steps

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- name the states of a process so that they hold just enough memory, say why they are enough, and, when a sequence is not Markov, put into the state what the future needs;
- lump a chain with symmetry into a few states, and get expected hitting times from one matrix equation, (I − Q)h = 1, and absorption chances from the same system with another right-hand side;
- read the chance of being in state j after n steps off the matrix P to the n, as a sum over the middle states.

**Concepts used.**
- Average, linearity: TAUGHT IN STEP 13 (expected-value).
- A restarting game gives an equation: TAUGHT IN STEP 1 (interview-method); a simulation as a check: TAUGHT IN STEP 1.
- First-step analysis, condition on the first step and add each case's average times its chance: TAUGHT IN STEP 31 (conditional-expectation).
- Conditional chance, "given": TAUGHT IN STEP 7 (conditioning); chances multiply along a path: TAUGHT IN STEP 9 (conditioning-traps).
- State, the Markov property, the transition matrix, the sub-matrix Q, the hitting time, absorption, the chance in n steps as P to the n: TAUGHT HERE.
- A matrix, a row, a column, the product of a row and a column, the identity, solving a small linear system: ASSUMED (school maths).

**Thread.** The opening question is "the ant on a cube: how many steps on average to the opposite corner?".
1. The question: eight corners mean eight unknowns; we want fewer, and one line to write them.
2. Detour, to cut the unknowns: what a state must remember (the Markov property), and the symmetry that lumps the cube into three states; the check of the lumping is promised for section 4.
3. The first-step equations of the three states give the answer; then a detour to write them as one matrix equation, which scales to any chain.
4. Demonstration: a simulation on the real cube pays the promise; the same system on a coin wait; the matrix power for two steps; win by two (chances, not times); a sequence that is not Markov until the state is enlarged.
5. Back to the question, said as in an interview.
6. Recap.

## 1. The question

An ant sits on one corner of a cube. At every step it walks along one of the three edges at its corner, each equally likely.
How many steps does it take, on average, to reach the opposite corner? A Markov chain problem of this kind is reported for Citadel on Glassdoor, with no rules given; these rules are ours.
There are eight corners, so eight unknown averages. We want fewer unknowns, and a way to write them down in one line.
To answer it, we first ask what a state must remember, then lump the cube into a few states, and then write the first-step equations of step thirty-one as one matrix equation.

## 2. What a state must remember

Watch the ant walk. Each time, where it goes next depends on the corner it stands on, and on nothing about how it got there.
That is the Markov property: given the present state, the next step does not depend on the earlier steps. A state is just enough memory to make that true.
Here the corner is such a state, but eight is a lot. Count each corner's distance to the target in edges: the start is three away, three corners are two away, three are one away, the target zero.
Stand on any corner two away. Two of its three edges lead closer, to a corner one away; the third leads back, to the start, three away.
Every corner two away looks the same. From a corner one away, one edge finishes and two lead back to two away. From the start, all three edges lead to two away.
So the chances of moving between distances never depend on which corner of a distance you stand on. That is the symmetry rule, and it lets us lump the corners by distance.
Then the distance alone is a Markov chain: states three, two, one, and zero for done. From three the step always lands on two, so that arrow has chance one.
From two, two thirds go closer and one third goes back. From one, one third finishes and two thirds go back. Lumping is a claim, so we check it later on the real cube.

## 3. The equations, then one matrix

Call E sub d the average number of steps to finish from distance d. We look at one step, then continue from wherever it lands: first-step analysis.
From distance three the step always lands on two. So E three is one step, plus E two.
From two: one step, then two thirds of the time we are at one, and one third of the time back at three. E two is one, plus two thirds E one, plus one third E three.
From one: one step, then two thirds of the time we are back at two, and one third of the time we are done, which adds nothing. E one is one, plus two thirds E two.
Three equations and three unknowns. Put the first and the third into the second: E two is one, plus two thirds of one plus two thirds E two, plus one third of one plus E two.
Collect the terms: E two is two plus seven ninths E two. So two ninths of E two is two, and E two is nine.
Then E three is ten, and E one is seven. From the far corner the ant needs ten steps on average.
That was easy with three states. A bigger chain needs a cleaner way to write the same equations, and the cleaner way is a matrix.
A transition matrix has a row and a column for each state. Entry i, j is the chance to go from state i to state j in one step.
Each row adds to one, since from every state the ant goes somewhere. The finished state keeps itself with chance one, so once there, the ant stays.
Now cut the finished state out. What is left, Q, holds the moves among the states not yet finished, in the order three, two, one.
Only the last row adds to less than one, because only from one can the ant finish.
Put the three averages, the expected hitting times, in a column, h. Each state costs one step, and then continues as Q says: h equals a column of ones, plus Q times h.
Move Q h across: the identity minus Q, times h, equals the ones. The identity has ones on the diagonal and zeros elsewhere.
Read it row by row. The first row says E three minus E two is one: the first equation again. The matrix is the three equations in one line.
Solving gives ten, nine and seven. Check the second row: minus ten thirds, plus nine, minus fourteen thirds is nine minus eight, which is one.

## 4. Demonstration

First, is the lumping honest? Simulate the ant on the real cube, with all eight corners and no lumping: two thousand walks, and the running average of their lengths.
The average settles near ten: here, ten point zero. The lumped chain gave the right answer.
The same system works for any chain. Flip a fair coin until two heads in a row: the states are the start, and one head so far.
From the start, a tail stays at the start and a head moves to one head, each with chance one half. From one head, a head finishes, and a tail goes back to the start.
So Q has rows one half, one half, and one half, zero.
Solving gives six flips from the start and four after one head. Check: half of six minus half of four is one, and four minus half of six is one.
One more chain: a bug on positions zero to four steps to a neighbour with equal chance, and from zero it must step to one. How long from zero to four?
Positions zero to three are the unfinished states. Q gives a half to each neighbour, and from zero it gives chance one to one.
The same system, the identity minus Q times h equals the ones, gives sixteen from zero, and fifteen, twelve and seven from one, two and three. Check the first row: sixteen minus fifteen is one.
Change one rule: the line runs from zero to six, and the answer is thirty-six. Step forty explains why these are squares: sixteen is four squared, thirty-six is six squared.
The matrix also says where the chain is after several steps. A calm day is followed by a calm day with chance nine tenths, and a volatile day by a volatile day with chance seven tenths. Today is calm.
What is the chance that it is volatile in two days? Write the chances as a matrix P, calm first: nine tenths, one tenth; then three tenths, seven tenths.
Add over tomorrow's state. Through calm: nine tenths, then one tenth, nine hundredths. Through volatile: one tenth, then seven tenths, seven hundredths. Together sixteen hundredths, four twenty-fifths.
That sum over the middle state is exactly a row times a column in the matrix product.
So the chance of going from i to j in two steps is entry i, j of P squared; each further step multiplies by P, so in n steps it is entry i, j of P to the n.
Now two interview problems where the states are less obvious. At deuce, the first player two points ahead wins, and the server wins each point with chance three fifths. These rules are ours.
What is the chance the server wins from deuce, and how many further points are played on average? Three states: deuce, ahead, behind.
From deuce the server goes ahead with chance three fifths, and behind with two fifths.
From ahead, the server wins with three fifths, else it is back to deuce. From behind, back to deuce with three fifths, else the server loses.
Here we want chances, called absorption chances, not times. Call w the chance the server wins, from deuce, ahead and behind.
From each state, w is the chance of winning at once, plus the move chances times w.
So the right-hand side is not ones, but the chance of winning in one step: zero from deuce, three fifths from ahead, and zero from behind.
Solving gives nine thirteenths from deuce, fifty-seven sixty-fifths from ahead and twenty-seven sixty-fifths from behind. Check the ahead row: minus eighteen sixty-fifths, plus fifty-seven sixty-fifths, is thirty-nine sixty-fifths, three fifths.
For the expected points, notice that each pass from deuce takes exactly two points.
Both to the server, nine twenty-fifths, or both to the receiver, four twenty-fifths, ends the game; otherwise we are back at deuce, with chance twelve twenty-fifths.
So the wait T is two, plus twelve twenty-fifths of T: the restart equation of step one. T is two over thirteen twenty-fifths: fifty thirteenths, about three point eight points.
Second problem. A deck holds four red and two black cards, dealt one at a time without replacement. Is the sequence of colours a Markov chain?
Count the fifteen colour orders. Ten have a red second card, and six of those have a red third card: six tenths, three fifths.
Now require red first and red second: six orders. In three of them the third card is red: one half.
So the first card changes the chance for the third even when the second is known. The colour sequence is not a Markov chain: the next colour depends on how many reds and blacks are left.
Put that into the state: reds left and blacks left. From r reds and b blacks, the next card is red with chance r over r plus b, whatever came before. That pair is a Markov chain.
The fix is always the same: put into the state what the future needs.

## 5. Back to the question

Back to the ant, said as in an interview. Only the distance from the target matters, so three states: three, two and one edges away.
From three I must move to two. From two, two of three edges go closer, one goes back. From one, one of three finishes, and two go back.
So E one is one plus two thirds E two. E two is one plus two thirds E one plus a third E three. And E three is one plus E two.
Put the first and third into the second: E two is nine, so E three is ten. The ant needs ten steps on average, and the simulation on all eight corners agreed.

## 6. Recap

Name states that hold just enough memory, say why they are enough, and write one equation for each. If the sequence is not Markov, put into the state what the future needs.
Symmetry lumps many states into few: the distance to the target gave the cube three states, and the ant needs ten steps on average.
Expected hitting times solve the identity minus Q, times h, equals ones, where Q holds the moves among the unfinished states. Another right-hand side gives absorption chances.
After n steps, the chance of going from i to j is entry i, j of P to the n, a sum over the middle states.
Win by two from deuce, with the server taking each point with chance three fifths: nine thirteenths to win, and fifty thirteenths further points. The page has worked variants and interview problems, and the chapter drill has exercises.
Next, step thirty-nine: where a chain spends its time in the long run.
