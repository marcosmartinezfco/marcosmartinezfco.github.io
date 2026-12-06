# Variance

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- say what variance is, the average squared distance from the expected value, and compute it for a die and a coin;
- use the shortcut, the average of the squares minus the square of the average, and turn it into a standard deviation;
- add variances of independent games, scale them by the square, and size the total of a hundred dice.

**Concepts used.**
- Expected value, balance point: TAUGHT IN STEP 5.
- Independent rolls: TAUGHT IN STEP 1 (probability).
- Distance, squares, areas: ASSUMED (school maths).
- Variance, standard deviation: TAUGHT HERE.
- Variance of a sum, of a scaled game: TAUGHT HERE.
- The hump the totals pile into: only shown, its name and why TAUGHT IN STEPS 8 and 18.

**Thread.** The opening question is "same average, so which game is riskier, and how wide is the total of a hundred dice?".
1. The question: two games, one average; riskier is the first question, the hundred dice the second.
2. Intuition: same balance point, different spread; we need a number for the spread.
3. Derivation: distances, squared so they cannot cancel, averaged: that number is the variance, with a shortcut and its square root.
4. Demonstration: a hundred dice are a hundred games added, so first see how variance behaves when games are added or scaled, then simulate the hundred.
5. Back to the question: variance ranks the coin above the die; the rules size the hundred dice.
6. Recap, and the notebook.

## 1. The question

Two games both pay three point five on average.
Game A is a fair die. Game B is a coin that pays one pound on heads and six pounds on tails.
Same average, so are they equally risky? That is the first question.
The second: add up a hundred dice. How widely does the total swing?

## 2. Intuition

Here are both games as bars, each balanced at three point five.
The die spreads its weight evenly from one to six.
The coin puts everything on two bars, far apart: one and six.
Same balance point, very different spread. Variance puts a number on that spread.

## 3. Derivation

Measure how far each outcome sits from the average. The coin is two point five away, either side.
Distances above and below would cancel out, so we square each one. Each outcome gets a square.
The coin's two squares both have area six point two five.
The die's squares run from six point two five down to point two five. Their average area is thirty-five over twelve, about two point nine two.
Variance is this average squared distance. A shortcut gives the same number with less work: the average of the squares, minus the square of the average.
For the die, the squares one, four, up to thirty-six average ninety-one over six. Take away three point five squared, and you get thirty-five over twelve again.
Variance is in squared pounds, so take the square root to get back to pounds: about one point seven one. That is the standard deviation.

## 4. Demonstration

A hundred dice are a hundred games added together. So first: how does variance behave when we add, or scale?
Take two independent dice. Variances add, so the total has two times thirty-five over twelve: thirty-five over six, about five point eight three.
Double one die: every distance doubles, so every square is four times bigger. Variance is four times thirty-five over twelve, about eleven point six seven.
Both average seven, but a doubled die doubles its own distance from the average, while two separate dice partly cancel each other's.
Now a hundred dice. Roll them all, add them up, and repeat. Here are fifty repeats.
After three thousand repeats, the totals pile into a hump centred at three hundred fifty.

## 5. Back to the question

Back to the games. The coin's variance is six point two five, more than twice the die's two point nine two.
Same average, but the coin is the riskier game.
Now the hundred dice. The mean is one hundred times three point five: three hundred fifty.
Independent variances add, as the two dice showed: one hundred times thirty-five over twelve, about two hundred ninety-one point seven.
The standard deviation is the square root: about seventeen point oh eight. The dashed lines mark one standard deviation either side of three hundred fifty.
The mean grows with the number of dice, but the spread only with its square root.

## 6. Recap

Variance is the average squared distance from the expected value.
For quick work, use the average of the squares minus the square of the average. The square root brings you back to payout units.
Independent variances add. Scaling by a number multiplies the variance by its square.
A hundred dice add to three hundred fifty, with a standard deviation of about seventeen point oh eight.
The page has the spread demo, and the notebook has the exercises.
