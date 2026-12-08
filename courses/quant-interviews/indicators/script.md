# Indicators and linearity

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- split a count into yes or no pieces, called indicators, and say that an indicator's average is the chance of its event;
- add the pieces' averages to get the count's average, even when the pieces depend on each other (linearity);
- answer the cards question, with and without putting the card back, and use the same split on hats, distinct faces and birthday pairs.

**Concepts used.**
- The cards one to eighteen, seven primes, seven eighteenths, and "averages wait for chapter four": TAUGHT IN STEP 11 (binomial video); this video pays that promise.
- Choosing k from n, eighteen choose six: TAUGHT IN STEP 4 (counting). Sorting hands by type, as hearts in a five-card hand: TAUGHT IN STEP 12 (hypergeometric video), not with these cards; the count of six-card hands is derived here.
- Expected value as the long-run average, each outcome times its chance: TAUGHT IN STEP 13 (expected value).
- Independent draws, chances multiply: TAUGHT IN STEP 9 (conditioning traps); a count as a random variable: TAUGHT IN STEP 10.
- Draws without putting back are dependent, yet each card is equally likely to be any card: TAUGHT IN STEP 12 (hypergeometric video), recalled here.
- Hats, at least one match about sixty-three percent: TAUGHT IN STEP 6 (inclusion-exclusion video). Pairs, two hundred fifty-three of them, and the birthday chance zero point five zero seven three: TAUGHT IN STEP 5 (probability video).
- Linearity of expectation, derived cell by cell: TAUGHT IN STEP 13 (expected value video), recalled here in one line. An indicator, and that its average is the chance of its event: TAUGHT IN STEP 13 (one line, with a promise to build indicators properly), recalled in one line here.
- A count as a sum of indicators, why dependence does not matter (each piece's own chance only), the recipe, and n times p: TAUGHT HERE.
- That a binomial's average is n times p: TAUGHT HERE (step 11 deferred averages to this chapter).

**Thread.** The opening question is "how many primes do you expect in six draws from the cards one to eighteen, with and without putting back?".
1. The question: step eleven left this average for here; listing every hand is slow, and step thirteen promised to build indicators, so split the count into yes or no pieces.
2. Intuition (one light picked out to find its chance): one light per draw; the count is the lights on; each light is on with chance seven eighteenths, so the guess is six times that.
3. Derivation: a light is an indicator, its average is its chance, averages of pieces add even when the pieces depend on each other; without putting back, each light still has chance seven eighteenths.
4. Demonstration: because we claimed dependence does not matter, check it on all eighteen thousand five hundred sixty-four hands, and on the binomial shape: the same average.
5. Back to the question: seven thirds both times; the same move on hats, distinct faces and birthday pairs.
6. Recap, and where the exercises are.

## 1. The question

Cards numbered one to eighteen are shuffled. You draw six, putting each card back before the next. What is the expected number of primes?
Then change one rule: draw six without putting the cards back. Does the answer change?
Step eleven left this average for chapter four; here it is. Adding up every possible hand would be slow.
Step thirteen promised to build indicators properly, and this is it: split the count into yes or no pieces, one for each draw.

## 2. Intuition

Look at the cards. The primes are two, three, five, seven, eleven, thirteen and seventeen: seven of the eighteen.
Give each draw a light. It is on if that draw is a prime, and off if not.
Here is one hand. Three lights are on, for eleven, two and seven. The number of primes is the number of lights on.
Now look at one light alone. It is on when the card is prime, which has chance seven eighteenths.
So each light is on seven eighteenths of the time, and six such lights should add up to six times seven eighteenths: seven thirds.

## 3. Derivation

A light is called an indicator: it is one if its event happens, and zero if it does not.
As step thirteen showed, its expected value, written E, is one times the chance, plus zero times the rest: just the chance of the event.
The count of primes, call it X, is the sum of the six indicators: the first draw's light, plus the second's, and so on.
Linearity of expectation, from step thirteen: the average of a sum is the sum of the averages, even when the pieces depend on each other.
With the card put back, each draw is fresh, and each light is on with chance seven eighteenths. Six lights add to seven thirds.
Without putting back, the draws depend on each other: a prime taken leaves fewer primes for the next draw.
But the card at draw number j is equally likely to be any of the eighteen, so each light is still on with chance seven eighteenths.
Linearity needs only each light's own chance, never how two lights go together. So it is six times seven eighteenths again: seven thirds.
The recipe: name the count, split it into one indicator per object or per pair, write each one's chance, and add.

## 4. Demonstration

Does dependence really not matter? Test it. Without putting back, there are eighteen choose six hands, all equally likely: eighteen thousand, five hundred sixty-four.
Sort the hands by how many primes they hold, the way step twelve sorted hands by hearts. The count runs from zero to six, and most hold two or three.
Average the primes over all the hands: exactly seven thirds, about two point three three.
With putting back, the count is binomial, step eleven's shape. Its average is also seven thirds: six indicators, each with chance seven eighteenths.
That is why a binomial's average is n times p: n indicators, each with chance p, which step eleven left for here.
Two different shapes, one average. The indicators never needed to know the shape.

## 5. Back to the question

So the answer is seven thirds, both times. Say it aloud: seven primes, so each draw is prime with chance seven eighteenths, six draws.
Without putting back the draws depend on each other, but linearity does not care, and each card is still prime with chance seven eighteenths.
The same move solves other counts. A hundred guests take hats at random. Each guest's light is on with chance one in a hundred.
A hundred lights of one hundredth add to exactly one match, for any number of guests. Yet step six found at least one match only about sixty-three percent likely.
Both are true: several matches at once pull the average up, so the average is one while at least one match is rarer.
Next, roll a die six times. How many different faces do you expect? Give each face a light: on if it shows.
Each roll misses a given face with chance five sixths. The rolls are independent, so the face never shows with chance five sixths to the sixth.
Each light is on with chance one minus that, so six lights give thirty-one thousand thirty-one over seven thousand seven hundred seventy-six: about three point nine nine.
Last, twenty-three people have two hundred fifty-three pairs, as in step five. A pair's light is on if they share a birthday: one in three hundred sixty-five.
So the expected number of matching pairs is two hundred fifty-three over three hundred sixty-five: about zero point six nine three.
Step five found at least one match has chance zero point five zero seven three. Same pairs, two questions: the count is bigger, since pairs can match together.

## 6. Recap

An indicator is one or zero, and its expected value is the chance of its event.
A count is a sum of indicators, so its expected value is a sum of chances, dependent or not.
Name the count, split it into one piece per object or per pair, write each chance, and add.
Primes, hats, faces and pairs were all this one move. The page has the hats demo, and the chapter drill has the exercises.
