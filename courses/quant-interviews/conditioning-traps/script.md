# Monty Hall, hidden rules and independence

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer Monty Hall in two spoken sentences, and prove it by conditioning on what the host did;
- say how the answer changes when the host's rule changes, and read a conditional probability as a statement about how the evidence was generated;
- spot Simpson's paradox in a backtest, and say why pairwise independent is not mutually independent.

**Concepts used.**
- Conditional probability, "given", keeping only the cases where the evidence holds and dividing: TAUGHT IN STEP 7 (conditioning) and STEP 8 (bayes); used in section 3.
- Probabilities of cases that add up, and a chance multiplied by a chance: TAUGHT IN STEP 5 (probability).
- Independent events, chance of both equals the product: TAUGHT IN STEP 4 (counting) and STEP 5; restated in one line in section 4.
- The host's rule as part of the evidence: TAUGHT HERE (sections 3 and 4).
- Simpson's paradox, regimes, pooling: TAUGHT HERE (section 4). "Regime" is said in plain words (a calm or a volatile market).
- Pairwise versus mutual independence: TAUGHT HERE (section 4).
- Fractions, percent: ASSUMED (school maths).

**Thread.**
1. The question: three doors, a knowing host opens door three, should you switch? The tempting answer is fifty-fifty; we hold it and condition on what the host did.
2. Intuition: a hundred doors, then three: your pick stays at its first chance, so the other door gets the rest.
3. Derivation: the three cases for the car, how likely the host is to open door three in each, and the division that gives two thirds. Then the same table under a different host rule, which changes the answer.
4. Demonstration: a host who does not know (Monty Fall) gives one half, so the rule is the information. Two more places where a hidden structure changes a conclusion: Simpson's paradox on a backtest, and independence.
5. Back to the question: switch, two thirds, said in two sentences, and with its caveat.
6. Recap: the page's summary, and where the drill picks up.

## 1. The question

Three doors: a car behind one, goats behind the others. You pick door one.
The host, who knows where the car is, opens door three: a goat.
His rule: he opens an unpicked door that hides a goat, at random if he has two, and always offers the switch.
Should you switch? Two doors are left, so the tempting answer is fifty-fifty. It is wrong, and a guess is not a proof.
To answer, we condition on what the host did, not only on a goat being behind door three. His rule is part of the evidence.

## 2. Intuition

First, a picture. Take a hundred doors. You pick one, and it is right with chance one in a hundred.
The host, who knows, opens ninety-eight goat doors and leaves one other door closed. Your pick is still right one time in a hundred.
So the last closed door wins with chance ninety-nine in a hundred. The host never shows the car, so his choice carries the information.
Three doors work the same way: your pick keeps its one third, so the other door has two thirds.
But that leans on the host's rule, so now we prove it by conditioning.

## 3. Derivation

Let the car be behind door one, two or three, each with chance one third. You hold door one, and we watch for the host opening door three.
Car behind door one: the host may open door two or door three, half each.
So the chance is one third times one half, one sixth.
Car behind door two: he must open door three, the only goat door left for him. That is one third times one, one third.
Car behind door three: he cannot open door three, so that case has chance zero.
So door three opens with chance one sixth plus one third, which is one half.
Now condition, as in steps seven and eight: keep only the cases where he opens door three, and divide by their total.
Car behind door one is one sixth over one half, one third.
Car behind door two is one third over one half, two thirds. Switching wins two thirds, and staying wins one third.
Now change the rule. Suppose the host always opens door three whenever he can.
Then car behind one, or car behind two, each make him open it with chance one.
Door three then opens with chance two thirds, and car behind door one is one third over two thirds: one half.
Same sight, different rule, different answer: the rule is the information.

## 4. Demonstration

Another rule: Monty Fall. The host does not know where the car is. He opens a random other door, and it happens to show a goat.
If you hold the car, he shows a goat for sure: one third times one.
If you do not, he shows a goat half the time: two thirds times one half.
Both are one third, so they tie, and switching wins one half.
Same reveal, different process: read a conditional probability as a statement about how the evidence was generated.
The same trap hides in a backtest. Two strategies, A and B, scored in two market regimes.
In the calm regime, A wins nine of ten trades and B wins eighty of one hundred.
In the volatile regime, A wins thirty of one hundred and B wins two of ten.
So A beats B in each regime: ninety against eighty percent, and thirty against twenty.
Now pool all the trades. A wins thirty-nine of one hundred ten, about thirty-five and a half percent.
B wins eighty-two of one hundred ten, about seventy-four and a half percent.
A is better in each regime and worse overall, because A traded mostly in the bad regime.
That is Simpson's paradox: the mix of regimes is the hidden rule.
For a backtest, compare within a regime, or know why the mixes differ.
One last place a hidden structure bites: independence. Two events are independent when the chance of both is the product of their chances.
Flip two fair coins. A is: the first is heads. B is: the second is heads. C is: both show the same side.
Each has chance one half; C is heads-heads or tails-tails. Every pair has chance one quarter, one half times one half, so each pair is independent.
Mutual independence also needs all three together to be the product, one eighth. But all three together is heads, heads, a single outcome: one quarter.
So pairwise independent is not mutually independent, and checking pairs is not enough.

## 5. Back to the question

So with three doors and the host opening door three: switch. Switching wins two thirds, and staying wins one third.
Say it in two sentences: your first pick is right a third of the time, and the reveal does not change that.
So the other door has two thirds. The host knew, so he never shows the car.
And name the caveat: a host who opens at random, or who opens door three whenever he can, gives one half.

## 6. Recap

The host's rule is part of the evidence. A knowing host who must show a goat gives switching two thirds.
A host who opens at random gives one half. A hundred doors makes it obvious: ninety-nine in a hundred.
Read every conditional probability as a statement about how the evidence arose.
Simpson's paradox: a strategy can win in every regime and lose overall. And pairwise independent is not mutually independent.
The page also has the four-door rule change and the random child.
The drill at the end of this chapter runs Monty Hall by enumeration and by simulation, and has exercises.
