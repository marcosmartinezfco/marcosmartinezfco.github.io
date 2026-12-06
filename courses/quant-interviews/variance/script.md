# Variance

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. The question

Two games both pay three point five on average.
Game A is a fair die. Game B is a coin that pays one pound on heads and six pounds on tails.
Same average, so are they equally risky? And what happens when you add up a hundred dice?

## 2. Intuition

Here are both games as bars, each balanced at three point five.
The die spreads its weight evenly from one to six.
The coin puts everything on two bars, far apart: one and six.
Same balance point, very different spread. Variance puts a number on that spread.

## 3. Derivation

Measure how far each outcome sits from the average. The coin is two point five away, either side.
Distance can be above or below, so we square it. Each outcome gets a square.
The coin's two squares both have area six point two five.
The die's squares run from six point two five down to point two five. Their average area is thirty-five over twelve, about two point nine two.
Variance is this average squared distance. A shortcut: the average of the squares, minus the square of the average.
For the die, ninety-one over six minus three point five squared. The square root, about one point seven one, is the standard deviation.

## 4. Demonstration

Now add things up. Two separate dice give a total with variance thirty-five over six, about five point eight three.
One die doubled has variance four times thirty-five over twelve, about eleven point six seven.
Both average seven, but a doubled die copies its own error, while two dice partly cancel.
Now a hundred dice. Roll them all, add them up, and repeat. Here are fifty repeats.
After three thousand repeats, the totals pile into a bell centred at three hundred fifty.

## 5. Back to the question

Back to the games. The coin's variance is six point two five, more than twice the die's two point nine two.
Same average, but the coin is the riskier game.
Now the hundred dice. The mean is one hundred times three point five: three hundred fifty.
Independent variances add: one hundred times thirty-five over twelve, about two hundred ninety-one point seven.
The standard deviation is the square root: about seventeen point oh eight. That is the width of the bell.
The mean grows with the number of dice, but the spread only with its square root.

## 6. Recap

Variance is the average squared distance from the expected value.
For quick work, use the average of the squares minus the square of the average. The square root brings you back to payout units.
Independent variances add. Scaling by a number multiplies the variance by its square.
A hundred dice add to three hundred fifty, with a standard deviation of about seventeen point oh eight.
The page has the spread demo, and the notebook has the exercises.
