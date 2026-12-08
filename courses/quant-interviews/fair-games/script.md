# A fair game stays fair

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- say why no stopping rule beats a half on the red and black deck: the share of red cards left is a fair game, and stopping keeps the mean;
- name the fine print of that rule and show where it breaks: a game that runs until you are ahead, and doubling with no limit on the bet;
- say that a market maker's quote is a fair game, and why that does not mean half the moves are up;
- tell a fair game from one where stopping pays, and use backward induction on the second kind.

**Concepts used.**
- Fractions, and the average of two numbers weighted by their chances: ASSUMED (school maths).
- A fair game (the next value averages to the current one), the share of red cards left as one, and "stopping cannot change the mean": TAUGHT HERE.
- Conditional mean given the past, Adam's law, and taking out what is known: TAUGHT IN STEP 31 (conditional-expectation).
- Stopping time and the indicator proof of Wald's identity: TAUGHT IN STEP 32 (random-sums); the proof is rebuilt here for a fair game.
- An indicator, one if an event happens and zero if not: TAUGHT IN STEP 14 (indicators).
- The wait for a first success of chance p averages one over p: TAUGHT IN STEP 15 (waiting-times).
- Backward induction and the value of a game from its smaller games: TAUGHT IN STEP 2 (backward-induction).
- The four face-down cards, the quote after the first card, and its link to the average of the next quote: TAUGHT IN STEP 31 (conditional-expectation); the second quote is derived here in a line.
- Where the walk reaches plus one with probability one, and the martingale name: DEFERRED to chapter eleven, said as such.

**Thread.**
1. The question: can any stopping rule beat a half on the red and black deck? The answer is a fair game.
2. Intuition: the share of red cards left stays where it is on average, and it is your winning chance when you stop.
3. Derivation: check the share is a fair game, then show with indicators that stopping keeps its mean, a half.
4. Demonstration: a small deck, then the fine print where it breaks (wait to be ahead, doubling), the market maker's quote as a fair game, and the deck where stopping does pay.
5. Back to the question: the answer in the order you say it aloud.
6. Recap: the page's summary, and where the rest is.

## 1. The question

A deck has twenty-six red cards and twenty-six black. You turn them over one at a time, and at any moment you may say stop.
You win if the next card is red. If you never say stop, you bet on the last card. Can you do better than a half?
Bets on a known deck, of this kind, are reported on prep sites for IMC. The rules here are the course's own.
The answer is a fair game. We will see what that is, why stopping cannot beat it, and where that argument breaks.

## 2. Intuition

Look at the share of red cards still in the deck. Before the first card it is twenty-six out of fifty-two: one half.
Turn a card. If it is red, the share falls to twenty-five out of fifty-one. If it is black, the share rises to twenty-six out of fifty-one.
Red and black are each a half likely, and the average of those two shares is one half again.
So on average the share stays where it was. A game whose next value averages to its current value is called a fair game.
Why does the share matter? The chance that the next card is red is the share of reds left. Say stop now, and that share is your chance to win.
So your winning chance is the share at the moment you stop, and the share is a fair game. Can choosing the moment push the average above a half?

## 3. Derivation

In general, say r of the N cards left are red. Call the share after n cards are turned M n. A red card comes off with chance r over N.
Then r minus one red cards are left among N minus one, a share of r minus one over N minus one.
A black card comes off with chance N minus r over N, and leaves r red cards among N minus one, a share of r over N minus one.
Weight each share by its chance. The top is r times r minus one, plus N minus r times r, which is r times N minus one. It cancels the N minus one below, leaving r over N.
So given the past, the average next share is the share now. Adam's law, from step thirty-one, then gives the same mean at every card: a half.
But you do not stop at a fixed card. You choose when, from what you have seen. Call the card where you stop T. Your winning chance is M T.
A rule that decides from the cards turned so far is called a stopping time. Step thirty-two used that idea for Wald's identity.
The share at the stop is the starting share plus every change up to card T. An indicator, from step fourteen, switches a change on only if you have not stopped before it.
Whether T is at least k is known before card k is turned, so by taking out what is known, it comes outside the average.
What is left is the average change, which is zero for a fair game. Every term has mean zero, so the mean of M T is M zero: one half.

## 4. Demonstration

Try it on a deck with two red cards and two black. The six orders are equally likely. One rule: stop after the first card if it is black.
If the first card is black, you bet on the second, and win in two of the three orders. If it is red, you bet on the last, and win in one of three.
That is three wins in six orders: one half. A rule that reacts to the cards did no better than chance, and the drill tries every rule on this deck.
The argument has fine print. Flip a fair coin, plus one dollar for heads and minus one for tails, and stop the first time you are ahead by one.
You are ahead eventually with probability one, a fact chapter eleven proves. So you win one dollar for sure, though the game starts at zero and every flip is fair.
The steps are bounded. If the expected time were finite, the stopped game would average zero, but it always ends at plus one. So the expected time is infinite.
The proof added up the zero averages of the changes. A deck has at most fifty-two of them; with no last card, that step needs a finite expected duration, which we state here and do not prove.
Cut the game at ten flips and it holds: you finish at plus one with chance one hundred ninety-three over two hundred fifty-six.
Two hundred fifty-two of the one thousand twenty-four paths never get ahead, a chance of sixty-three over two hundred fifty-six.
They finish at an average of minus one hundred ninety-three over sixty-three.
Weigh them: one hundred ninety-three over two hundred fifty-six, minus sixty-three over two hundred fifty-six times one hundred ninety-three over sixty-three, is zero.
The rare deep losses pay for the many small wins.
Doubling breaks it in a second way. Bet one dollar on a fair coin, double the bet after each loss, and stop at your first win. Each win nets one dollar.
With one thousand twenty-three dollars you can place at most ten bets. You are wiped out with chance one in one thousand twenty-four, and lose one thousand twenty-three.
Otherwise you win one dollar: one thousand twenty-three over one thousand twenty-four, minus one over one thousand twenty-four times one thousand twenty-three, is zero.
A fair bet stays fair however you size it.
With unlimited money you win one dollar for sure, after two bets on average, from step fifteen.
What fails is the bet size, which has no bound. Each extra bet doubles the loss and halves its chance, so every level adds close to another half dollar to the average loss you must carry, forever: infinite mean.
The same law runs a market maker's quote. In step thirty-one, the first of four cards showed a twelve, and the quote became one hundred twenty-seven over four.
Flip a second card. Eleven cards are left, adding to ninety-one minus the sum, so each of the two unknown cards averages ninety-one minus the sum over eleven.
The quote is the sum plus two of them: eleven s plus two times ninety-one minus s, over eleven, which is nine s plus one hundred eighty-two, over eleven.
Average the new quote over the twelve possible second cards and you get one hundred twenty-seven over four again. You cannot predict which way your own next quote moves.
Asked where you will quote after the next card, say: the same place, on average.
Take the first two cards as four and nine, so the quote is two hundred ninety-nine over eleven. The next quote averages two hundred ninety-nine over eleven too.
But five of the eleven cards raise it, by nine hundred eighteen over two hundred seventy-five on average.
Six lower it, by one hundred fifty-three over fifty-five. A flat average does not mean half the moves are up.
Now the contrast. Turn cards from r red and b black. Red pays plus one, black pays minus one, and you may stop whenever you like.
The next card pays r minus b over r plus b on average: positive when red leads, negative when black leads. That is not zero, so the running total drifts with the deck.
It is not a fair game, so stopping pays, and step two's backward induction finds how much.
V of r and b is the larger of zero and K, where K is the value of turning one more card.
With no red cards left, V is zero; with no black left, V is r, since every red card pays one.
K is r over r plus b times one plus V of r minus one and b, plus b over r plus b times minus one plus V of r and b minus one.
One red and one black is worth one half, two and two is two thirds, and the full deck of twenty-six and twenty-six is worth about two point six two four five. Here the right rule pays.

## 5. Back to the question

So can you beat a half? No. The share of red cards left is a fair game, because on average removing a card leaves the share where it was.
Your winning chance when you stop is that share, so by the fair-game rule it averages the starting one half, whatever rule you use.
Say it in that order: a fair game, stopping keeps the mean, one half. And name the fine print: a rule that uses only the past, a finite expected duration, and bounded steps.

## 6. Recap

A fair game has the same mean at every time. The red share of a deck is such a game, so no stopping rule beats a half.
A stopping rule that uses only the past, with finite expected duration and bounded steps, keeps the mean.
It fails when the game can run forever on average, or when the stakes have no bound: the rare deep loss pays for the many small wins.
A market maker's quote is a fair game. When each step is not fair, as in the plus-or-minus-one deck, stopping pays, by backward induction.
The page adds the stopped coin and the edge game, and the drill computes every number here.
