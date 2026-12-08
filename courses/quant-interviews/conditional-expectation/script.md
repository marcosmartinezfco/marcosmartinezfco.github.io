# Condition on what you've seen: E[X | Y] and Adam's law

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- re-price a sum after one piece of it is revealed ("four cards face down, the first shows a twelve: where do you quote?") by averaging over what is still unknown;
- say the difference between the conditional expectation given a value (a number) and given a random variable (your next quote), and use Adam's law: the average of your next fair values is today's fair value;
- pick the thing to condition on that makes the rest easy (a die that decides the number of coins, the first roll of a wait) and use symmetry when the pieces are interchangeable.

**Concepts used.**
- A restarting game gives an equation: TAUGHT IN STEP 1 (interview-method); first-step analysis is named here as the same idea.
- Conditional probability, "given", counting only inside the cases where the evidence holds: TAUGHT IN STEP 7 (conditioning).
- Expected value as an average, linearity (the average of a sum is the sum of the averages): TAUGHT IN STEP 13 (expected-value).
- The wait for a first success of chance p lasts one over p; the harmonic sum: TAUGHT IN STEP 15 (waiting-times).
- Every arrangement equally likely, so interchangeable pieces share an average: TAUGHT IN STEP 17 (iid-symmetry, for draws with no ties); applied here to cards without replacement and to dice with a fixed sum, in plain words.
- The conditional expectation given a value, given a random variable, taking out what is known, Adam's law, first-step analysis as Adam's law: TAUGHT HERE.
- Echoed in one line, not taught: the mean rho x of one normal stock given the other (STEP 26) and the two thirds of Laplace's coin (STEP 29).
- Fractions, simplifying, sums of ranks: ASSUMED (school maths).

**Thread.** The opening question is "four cards face down, the first is a twelve: where do you quote?".
1. The question: the sum of four face-down cards, a quote after the first flip; the plan is a tool to price a sum once part of it is known.
2. Intuition: before the flip each card averages seven, so twenty-eight; after a twelve the other three come from the twelve cards left, which gives one hundred twenty-seven over four.
3. Derivation: the same steps for any first card x give three x plus ninety-one over four; that is a number given x and a random variable before the flip; averaging it over x gives back twenty-eight, which is Adam's law.
4. Demonstration: a count of all the deals confirms it; then the recipe prices three other problems: dice then coins, three dice with a fixed sum, and a first-step wait.
5. Back to the question: the spoken answer, and two earlier results that were this law.
6. Recap, and the next step.

## 1. The question

Four cards from one to thirteen are dealt face down, one of each rank. You are paid their sum, which we call S. What is a fair price for S?
Now the first card is flipped, and it is a twelve. Where do you quote?
This is the kind of question reported at DRW on prep sites: make a market on the sum of four face-down cards as they flip. The report gives no rules, so these are ours.
To answer it we need a way to price a sum once part of it is known. That tool is the conditional expectation, and we build it on these cards.

## 2. Intuition

First, before any flip. The thirteen ranks add up to ninety-one, so one card averages ninety-one over thirteen, which is seven.
The average of a sum is the sum of the averages, from step thirteen: four times seven, twenty-eight. That is the fair price before the flip.
Now the first card shows twelve. It is no longer random: it stays twelve. The other three cards come from the twelve cards left, ranks one to eleven and thirteen.
Those twelve cards add up to ninety-one minus twelve, seventy-nine. As in step seventeen, every arrangement is equally likely, so each position averages seventy-nine over twelve.
Add them up: twelve plus three times seventy-nine over twelve is one hundred twenty-seven over four, thirty-one point seven five. A high card pushes the quote up from twenty-eight.

## 3. Derivation

Now do it for any first card. Call the first card X one, and say it shows x. Write S as X one plus R, where R is the other three cards.
Once X one is seen it is not random, so it comes out of the average as it is. This is taking out what is known. The quote is x plus the average of R.
R is three cards from the twelve left, which add up to ninety-one minus x. Every arrangement is equally likely, so R averages three times ninety-one minus x over twelve.
Three twelfths is one quarter, so the quote is x plus ninety-one minus x over four, which is three x plus ninety-one over four.
For x equal to twelve, that is thirty-six plus ninety-one, one hundred twenty-seven over four, the same quote as before.
This number has a name: the conditional expectation of S given X one equals x. It is the average of S taken only over the deals where the first card is x.
Before the flip, x is unknown, so your next quote is itself random. That random variable is the conditional expectation of S given X one: three X one plus ninety-one, over four.
Now average that next quote over the thirteen equally likely first cards. By linearity we can average inside: the average first card is seven, so we get three times seven plus ninety-one, over four: twenty-eight.
Twenty-eight is exactly the price before the flip. The average of your next fair values is today's fair value. That is Adam's law.
In symbols: the expected value of the conditional expectation of S given X one is the expected value of S. Your quote does not drift on average.

## 4. Demonstration

Check it by brute force. There are seventeen thousand one hundred sixty ordered deals of four cards. Group them by the first card: thirteen hundred twenty deals each.
For each first card, average the sum over its deals. The averages fall on a straight line, rising three quarters per step: exactly three x plus ninety-one over four.
And the average of these thirteen averages is twenty-eight, the price before the flip. The full count agrees with Adam's law.
Now the recipe. Pick the thing to condition on, call it Y, that makes the rest easy. Find the average given each value of Y. Then average over those values.
First variant. A die decides how many fair coins you flip. What is the expected number of heads?
Given the die shows n, there are n fair coins, so n over two heads on average. Here the die is Y.
Average that over the six faces: the average face is three and a half, so half of it is seven over four. Adding the six cases one by one gives the same.
Second variant. Three fair dice add up to fourteen. What is the expected value of the first die?
Swapping two dice keeps the sum, so given the sum every die has the same average. Those three averages add up to the sum, fourteen.
So each is fourteen over three, with no list of outcomes. Symmetry did the conditioning work.
Third variant. Roll a die once, then keep rolling until a roll is at least as big as the first. How many further rolls on average?
Condition on the first roll, k. Each later roll succeeds with chance seven minus k over six, so by step fifteen the wait is six over seven minus k.
The six first rolls are equally likely, so average the six waits: one, six fifths, three halves, two, three and six. They add up to fourteen point seven, and a sixth of that is two point four five.
Each wait is six over seven minus k, and the sixth cancels the six, so the average is the sum of one over seven minus k: one plus a half up to one over six.
That is the harmonic sum of step fifteen, forty-nine over twenty, the same two point four five. Ties count as a success here.
This is first-step analysis: condition on the first step, then add each case's average times its chance.
Step one's dice duel did exactly this. Alice's chance, a, is one if she wins now, with chance one sixth; zero if Bob wins now, five thirty-sixths; and a again after a restart, twenty-five thirty-sixths.

## 5. Back to the question

Back to the cards. Each card averages seven, so the sum is worth twenty-eight before any flip.
After the twelve, the other three come from twelve cards averaging seventy-nine over twelve. So the quote is twelve plus three times that: one hundred twenty-seven over four.
And the average of your next quotes, over every possible first card, is twenty-eight again. Requote after each flip, and say so out loud.
Two earlier results were conditional expectations. Step twenty-six's mean, rho x, of one normal stock given the other. And step twenty-nine's two thirds for the next flip of Laplace's coin: the average of p given the data.
The conditional expectation is also the best guess of S from the first card, in the sense of the smallest average squared error. We state that here and do not prove it.

## 6. Recap

The conditional expectation of X given Y equals y is a number: the fair value once you know y. Given Y itself, it is a random variable: your next quote.
Adam's law: the average of your next fair values is today's fair value.
To use it, pick the Y that makes the rest easy, find the average given each y with linearity and symmetry, then average over y.
First-step analysis is the same law with Y the first step. The page has the worked variants and the interview problems, and the chapter drill has the exercises.
Next, step thirty-two: a random number of terms, and the variance of the die and coins game from this video.
