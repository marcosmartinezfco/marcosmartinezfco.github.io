# Price a dice game

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

## 1. Goal

An interviewer offers a game. Roll one die, and get paid the number shown, in pounds.
You may roll once more if you dislike the first number, but then you keep the second.
What would you pay to play?
The goal is a fair price you can defend, and a feel for how much one game swings.

## 2. Method

Work backwards from the last roll. If you reroll, you expect three point five.
So keep the first roll only when it beats three point five.
Reroll a one, two or three. Keep a four, five or six.
Half the time you keep a four, five or six, which averages five. Half the time you reroll, which averages three point five.
The price is five plus three point five, over two: four pounds twenty-five.
Then check it by simulation, and try every other rule: reroll at most k, for every k.
For the swing, find the variance. The expected square is two hundred forty-five over twelve.
Subtract four point two five squared, and the variance is about two point three five.

## 3. Result

With one reroll, reroll a one, two or three and keep the rest. The fair price is four pounds twenty-five.
Here are five thousand simulated games. The running average settles on four point two five.
Of all the rules, reroll at most three is the best.
The variance is about two point three five, a standard deviation of about one pound fifty-three.
That is less than a plain die's two point nine two, because the rule never keeps a one, two or three.
With two rerolls, the price rises to fourteen thirds, about four pounds sixty-seven.

## 4. What it means

State the price and the swing together: four pounds twenty-five, with a standard deviation of about one pound fifty-three.
Say the method out loud: work backwards, compare with the average of the next roll, then check by simulation.
The price is an average. One game can still pay anywhere from one to six pounds.
Pay less than four pounds twenty-five, and you are ahead on average.
