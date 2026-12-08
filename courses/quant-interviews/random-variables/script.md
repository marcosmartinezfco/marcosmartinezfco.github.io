# Random variables: PMF and CDF

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- list the chances of the larger of two dice, one, three, five, seven, nine and eleven thirty-sixths, and say the chance it is at least five: five ninths;
- get the distribution of a maximum through the CDF: the maximum is at most k exactly when every value is, so for two dice it is k squared over thirty-six;
- find the distribution of a function of a random variable by adding the PMF over every value that gives the same result;
- show that two random variables are dependent with one cell where the product rule fails.

**Concepts used.**
- Probability as favourable over total for equally likely outcomes, and the complement ("at least" is one minus the rest): TAUGHT IN STEP 5 (probability).
- Counting the thirty-six ordered pairs: TAUGHT IN STEP 4 (counting).
- Independent events, the chance of both is the product: TAUGHT IN STEP 9 (conditioning-traps), and in step 4; used for the two dice.
- Random variable (a number for each outcome), its PMF, and the fact that the PMF adds to one: TAUGHT HERE (section 2).
- CDF, the chance of "at most k", and PMF as the step between neighbouring CDF values: TAUGHT HERE (section 3).
- The distribution of a function of a random variable, and of the smaller die: TAUGHT HERE (section 4).
- Independence of random variables, shown false by one cell: TAUGHT HERE (section 4).
- Squares, fractions, subtracting squares: ASSUMED (school maths).

**Thread.**
1. The question: the larger of two dice, the chance of each value, and the chance it is at least five. To answer we need a name for the larger, a list of its chances, and a fast way to get the list.
2. Intuition: the thirty-six pairs as a grid; the larger is a number written in each cell; counting the L-shaped layers gives the list, the PMF.
3. Derivation: counting layers is slow for bigger problems, so ask for the chance of "at most k" instead, the CDF; both dice at most k is a corner of the grid, and subtracting neighbours returns the PMF.
4. Demonstration: the same corner trick for the smaller die; a payoff that is a function of a roll; and the larger against the smaller, where one failing cell proves dependence.
5. Back to the question: the list, five ninths through the complement, and the two-sentence spoken answer.
6. Recap: the page's summary and the chapter drill.

## 1. The question

Roll two fair dice and take the larger one. How likely is each value, and how likely is it to be at least five?
Dice questions turn up in almost every reported prop-trading screen. This one asks for the whole list of chances, then one number from it.
To get there we need three things: a name for the larger, a list of its chances, and a fast way to get that list.

## 2. Intuition

Start with the sample space: thirty-six ordered pairs, first die across and second die up. All are equally likely, one in thirty-six, as in step five.
A random variable is a function that gives every outcome a number. Call the larger die X, and write its value in each cell.
The pair three, five gets the number five, and so does five, three. Each of the thirty-six cells gets exactly one number.
Now count the cells for each value. X equals one needs both dice to show one: a single cell, one thirty-sixth.
X equals two: the cell two, two, and the two cells that pair a two with a one. Three cells, three thirty-sixths.
Each higher value adds an L-shaped layer with two more cells. The layers hold one, three, five, seven, nine and eleven cells.
That list of chances is the PMF, the probability mass function. The layers use all thirty-six cells, so the chances add to one.

## 3. Derivation

Counting layers works for two dice, but it is slow for bigger problems. A faster route asks for the chance that X is at most k.
That running total is the CDF, the cumulative distribution function. Take k equal to four.
X is at most four exactly when both dice are at most four: a four by four corner of the grid.
The dice are independent, as in step nine, so the chances multiply: four over six times four over six is sixteen thirty-sixths. The sixteen cells agree.
For any k, the same argument gives k over six, squared: k squared over thirty-six.
The PMF is the step between neighbours: k squared minus k minus one squared, over thirty-six. That is two k minus one over thirty-six, the layer we counted.

## 4. Demonstration

The smaller die, Y, works the same way. It is at least k exactly when both dice are, and each die is at least k on seven minus k faces: seven minus k over six, squared. For k equal to four, that is the shaded corner, nine thirty-sixths.
Subtract neighbours: the smaller die has eleven, nine, seven, five, three, one thirty-sixths. That is the larger's list reversed, with k turned into seven minus k.
The larger was a function of the two dice, and any other function works the same way. Take a die that pays plus three if the roll is even and minus two if it is odd.
Add the PMF over every roll that gives the same payoff: three faces pay plus three, three pay minus two, so each has chance one half.
Now roll it twice and add the payoffs. The rolls are independent, so the chances multiply: plus six and minus four have one quarter each, and plus one, which comes in either order, has one half.
You finish ahead unless both rolls are odd, so three quarters.
Last, independence. Two random variables are independent when the chance of both is the product of the chances, for every pair of values. One failing cell is enough.
Take the larger X and the smaller Y. X is six and Y is one in two cells, six-one and one-six: two thirty-sixths, one eighteenth.
Separately each has chance eleven thirty-sixths, and the product, one hundred twenty-one over twelve ninety-six, is not one eighteenth.
So the larger and the smaller are dependent: knowing the larger tells you about the smaller. The two dice themselves stay independent.

## 5. Back to the question

Back to the dice. The larger is k with chance two k minus one over thirty-six: one, three, five, seven, nine, eleven thirty-sixths, adding to one.
At least five is the complement of at most four. The corner for four holds sixteen cells, so one minus sixteen thirty-sixths gives twenty thirty-sixths, five ninths.
In the interview, say: the larger is at most four exactly when both dice are, sixteen of thirty-six, so at least five is twenty of thirty-six, five ninths. In general, at most k is k squared over thirty-six.

## 6. Recap

A random variable gives each outcome a number, and its PMF lists the chances and adds to one.
For a maximum, go through the CDF: all values at most k, so k squared over thirty-six for two dice.
For a function of a random variable, add the PMF over every value that gives the same result, and one failing cell proves dependence.
The page also has the difference of two dice, and the chapter drill rebuilds all of this in code and adds a timed set.
