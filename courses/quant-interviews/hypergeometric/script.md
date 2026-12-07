# Drawing without replacement: hypergeometric

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "exactly two hearts in five cards, and what if each card is put back?" by counting hands, and say why the two answers differ;
- write the hypergeometric chance for any urn of white and black balls, and say why its chances add to one;
- say when a count of draws is not binomial, and use the same count for a conditioned pair of binomials, a single position in a shuffled deck, and a split of red against black.

**Concepts used.**
- n choose k, and independent choices multiply: TAUGHT IN STEP 4 (counting).
- Vandermonde, the committee story: TAUGHT IN STEP 4 (counting video, section 3).
- Without replacement as shrinking fractions: TAUGHT IN STEP 5 (probability video, section 2).
- Independent events (knowing one tells you nothing about the other): used in one line, restated where it is used; the independent binomial draws are the subject of STEP 11 (binomial).
- A count and its PMF (the chance of each value of the count): TAUGHT IN STEP 10 (random-variables).
- The binomial chance five choose two times a quarter squared times three quarters cubed: rebuilt from its pieces here (which draws are hearts, and each pattern's chance); STEP 11 (binomial) is its home.
- The hypergeometric PMF, its symmetry, not-independent draws, the link to the binomial: TAUGHT HERE.

**Thread.**
1. The question: five cards, exactly two hearts, with and without putting back; the tool is counting hands.
2. Intuition: every hand of five is equally likely, so count the hands with two hearts: choose the hearts, choose the rest, multiply.
3. Derivation: the same count for any urn gives the hypergeometric; why it adds to one, the swap of roles, and why the draws are not independent, so it is not binomial.
4. Demonstration: both answers side by side, then the same count on a conditioned pair of binomials, on the tenth card, on red against black and on a bridge hand.
5. Back to the question: the two answers, said aloud.
6. Recap: the PMF, its checks, the catch, and where the practice is.

## 1. The question

You are dealt five cards from a well-shuffled deck. What is the chance of exactly two hearts?
And how does that change if each card is put back, and the deck reshuffled, before the next one?
We answer both by counting hands. Without putting back, the count is the one step eleven left open: the hypergeometric.

## 2. Intuition

Every set of five cards is as likely as any other. So the chance is a count of hands over all hands.
By step four, choosing five cards from fifty-two gives two million, five hundred ninety-eight thousand, nine hundred sixty hands.
Now count the hands with exactly two hearts. The deck has thirteen hearts and thirty-nine cards that are not hearts.
First choose which two hearts: thirteen choose two, seventy-eight ways.
Then choose the other three cards from the thirty-nine non-hearts: thirty-nine choose three, nine thousand one hundred thirty-nine ways.
Each choice of hearts goes with each choice of the others, so multiply: seventy-eight times nine thousand one hundred thirty-nine gives seven hundred twelve thousand, eight hundred forty-two hands.
Divide by all the hands, and cancel seventy-eight: nine thousand one hundred thirty-nine over thirty-three thousand three hundred twenty.
That is about zero point two seven four three: roughly twenty-seven percent.

## 3. Derivation

Nothing here needs cards. An urn holds w white and b black balls, N in all, and we draw n without putting back.
Call the number of white balls drawn k. The hearts were the white balls: w is thirteen, b is thirty-nine, n is five.
Count the draws with k white: they take k of the w white and n minus k of the b black, out of all the draws.
So the chance that the count of white balls equals k is w choose k times b choose n minus k, over N choose n.
That is the hypergeometric distribution: its PMF, step ten's list of the chance of each count.
Do these chances add to one? Sort every draw by its number of white balls, and the counts add up to all the draws.
That is Vandermonde, from step four's committee story: the counts over all k add up to w plus b choose n.
For the hand, the counts for zero to five hearts add to two million, five hundred ninety-eight thousand, nine hundred sixty again.
The roles can swap. Instead of choosing the drawn balls, choose the white ones among all N.
Then k of the white must fall among the n drawn, and w minus k among the rest, over N choose w.
That is the same distribution written the other way round, and sometimes it is easier to count.
Now the catch. The second card has the same distribution as the first: each card is equally likely to be any card.
Here is what changes without putting back: the draws are not independent. Knowing one card tells you something about the next.
If the first card is an ace, three aces are left among fifty-one cards: three fifty-firsts, not four fifty-seconds.
So the number of hearts is hypergeometric and not binomial: the chance of a heart, given the cards already dealt, moves as cards leave the deck.

## 4. Demonstration

Now put each card back: that is step eleven's binomial, every draw a heart with chance one quarter, independent of the others.
Choose which two of the five draws are hearts: five choose two. Each pattern has chance a quarter squared times three quarters cubed.
That is one hundred thirty-five over five hundred twelve, about zero point two six three seven. Close, but not equal.
Variant one: two desks, ten independent trades each, each hitting with chance one half. Given eight hits in all, what is the chance desk A had exactly five?
Call the hit chance p. Each particular set of eight hits and twelve misses has chance p to the eighth times one minus p to the twelfth: the same for every set, whatever p is.
So the hits are a draw of eight from twenty. Desk A's ten trades are the white balls, desk B's ten are the black.
Ten choose five times ten choose three over twenty choose eight: one thousand eight over four thousand one hundred ninety-nine, about zero point two four zero one.
So p cancels: the answer is the same for any hit chance, not only one half.
That is the link to the binomial, as the desks just showed: two independent binomials with the same p, given their sum, make a hypergeometric.
And the other direction: in a very large urn, taking out a few balls barely changes the rest, so the hypergeometric approaches a binomial with chance w over N per draw.
Variant two: is the tenth card of a shuffled deck an ace? You might think you must follow the first nine.
But shuffle first, then look at a position: each position is equally likely to hold any card. So four in fifty-two, one thirteenth.
The tenth card is as likely to be an ace as the top card. Order is a distraction for any single position.
Variant three: twenty-six red and twenty-six black cards, ten drawn. What is the chance of exactly five red?
Choose five of the twenty-six red and five of the twenty-six black, over ten of fifty-two: sixty-five thousand seven hundred eighty over two hundred forty thousand, four hundred ninety-nine.
That is about zero point two seven three five. With putting back it is ten choose five over two to the ten: sixty-three over two hundred fifty-six, about zero point two four six one.
Without putting back it is higher: after a red, a black is more likely, which pulls the count towards the middle.
One more, from bridge: a thirteen-card hand with no ace. Take all thirteen from the forty-eight non-aces.
Forty-eight choose thirteen over fifty-two choose thirteen: six thousand three hundred twenty-seven over twenty thousand eight hundred twenty-five, about thirty percent.

## 5. Back to the question

Back to the five cards. Choose two of the thirteen hearts and three of the thirty-nine others, over choose five of fifty-two: about twenty-seven percent.
Put the cards back and it is binomial: five choose two times a quarter squared times three quarters cubed, about twenty-six percent.
The gap is the not-independent draws: each card out of the deck changes what the next draw sees.

## 6. Recap

Drawing n of N without putting back, the white count has chance w choose k times b choose n minus k, over N choose n.
It adds to one by Vandermonde, and drawn and white can swap roles.
Each draw looks like the first, but draws are not independent, so the count is not binomial.
Two independent binomials with the same p, given their sum, are hypergeometric; a very large urn looks binomial.
For a single position in a shuffled deck, ignore the order: the tenth card is an ace with chance one thirteenth.
The page has these variants and the interview problems, and the chapter drill checks them in code, including bigger and bigger decks against the binomial.
