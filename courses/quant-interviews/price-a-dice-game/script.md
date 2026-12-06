# Price a dice game

**Design**

**Learning targets.** After this video you can:
- price a game with one optional reroll: keep a first roll above 3.5, reroll otherwise, for a fair price of 4.25 pounds;
- measure how much one game swings, with the variance (about 2.35) and the standard deviation (about 1.53 pounds);
- extend the answer to two rerolls by working backwards once more, 14 over 3, and state price and swing together.

**Concepts used.**
- Expected value of a die, 3.5, and a fair price as an average payout: TAUGHT IN STEP 5 (expected-value).
- Variance as average square minus square of the average, and standard deviation: TAUGHT IN STEP 6 (variance).
- Restate, work backwards, check by simulation: TAUGHT IN STEP 2 (interview-method).
- The expected value of a case split, half the time one thing and half the other: TAUGHT IN STEP 5.
- Fractions and squares: ASSUMED (school maths).

**Thread.** The goal question is: what would you pay to play, and how much does one game swing?
1. Goal: the game and the two things we want, a price and a swing.
2. Method: work backwards from the last roll to get the rule and the price; then, because a price is half the answer, build the swing from the average square.
3. Result: the price confirmed by simulation, the best rule, the swing against a plain die, and the answer with two rerolls.
4. What it means: say the price and the swing together, and the method out loud.

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. Goal

An interviewer offers a game. Roll one die, and get paid the number shown, in pounds.
You may roll once more if you dislike the first number, but then you keep the second.
What would you pay to play?
The goal is a fair price you can defend, and a feel for how much one game swings.

## 2. Method

Work backwards from the last roll. If you reroll, you get a fresh die, worth three point five on average.
So keep the first roll only when it beats three point five.
Reroll a one, two or three. Keep a four, five or six.
Half the time you keep a four, five or six, which averages five. Half the time you reroll, which averages three point five.
The price is five plus three point five, over two: four pounds twenty-five.
We will check that by simulation, and against every other rule: reroll at most k, for every k.
A price is half the answer. The other half is the swing, which the variance measures.
Square each payout. Keeping a four, five or six gives sixteen, twenty-five or thirty-six, each with chance one sixth.
Half the time you reroll, and a fresh die has an average square of ninety-one over six.
Together, the expected square is two hundred forty-five over twelve.
Subtract four point two five squared, and the variance is about two point three five.

## 3. Result

With one reroll, reroll a one, two or three and keep the rest. The fair price is four pounds twenty-five.
Here are five thousand simulated games. The running average settles on four point two five.
Of all the rules, reroll at most three is the best.
The variance is about two point three five, a standard deviation of about one pound fifty-three.
That is less than a plain die's two point nine two, because the rule never keeps a one, two or three.
With two rerolls, work backwards again: a reroll is now worth four point two five, so keep only a five or six.
The price is five plus six over six, plus four sixths of four point two five: fourteen thirds, about four pounds sixty-seven.

## 4. What it means

State the price and the swing together: four pounds twenty-five, with a standard deviation of about one pound fifty-three.
Say the method out loud: work backwards, compare with the average of the next roll, then check by simulation.
The price is an average. One game can still pay anywhere from one to six pounds.
Pay less than four pounds twenty-five, and you are ahead on average.
