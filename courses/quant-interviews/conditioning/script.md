# Conditioning on evidence, and the "at least one" trap

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- answer "three coins, at least one is heads, what is the chance all three are?" by throwing outcomes away and counting what is left: one seventh;
- say why "at least one" and "this one in particular" give different answers, by writing the evidence as a list of outcomes before dividing;
- use the chain rule as a speed tool: multiply along the evidence, as in three hearts in a row from a deck.

**Concepts used.**
- Probability as favourable over total, for equally likely outcomes: TAUGHT IN STEP 5 (probability).
- Chain of shrinking fractions when sampling without replacement: TAUGHT IN STEP 5 (probability); the chain rule here is the same chain, with a name.
- The rules for adding and subtracting probabilities: TAUGHT IN STEPS 5 and 6 (probability, inclusion-exclusion).
- Conditioning as shrinking the sample space, "A given B", the definition as A and B over B: TAUGHT HERE (sections 2 and 3).
- Evidence sets the denominator, and "at least one" against "this one in particular": TAUGHT HERE (section 4).
- The chain rule for three events: TAUGHT HERE (section 4).
- Fractions, multiplying fractions: ASSUMED (school maths).
- Bayes' rule, independence and the Monty Hall problem: DEFERRED to the next lessons; not used.

**Thread.**
1. The question: three coins, at least one is heads, what is the chance all three are? The tool is favourable over total, so the work is deciding which outcomes are still in play.
2. Intuition: write the eight outcomes, throw away the one the evidence rules out, and count the seven that stay equally likely: one seventh.
3. Derivation: the same thing in symbols, so the shrinking becomes a definition: A given B is A and B over B.
4. Demonstration: keep the event and change only the evidence, to see the denominator move; then, because listing is slow for a deck, the chain rule multiplies along the evidence.
5. Back to the question: the answer said aloud with its reason, and the same trap on two dice.
6. Recap: the page's summary.

## 1. The question

You flip three fair coins. I tell you at least one is heads. What is the chance all three are heads?
Two answers tempt: one quarter, because one coin is already heads and the other two must follow, or one eighth, because all three must land heads. Both are wrong.
The tool is favourable over total, for equally likely outcomes, from step five. The new part is deciding which outcomes are still in play.
That is conditioning: use what you are told to throw outcomes away, then count what is left.

## 2. Intuition

Here are the eight outcomes of three flips. Each is equally likely: one in eight.
The evidence, at least one heads, fails for exactly one outcome. Only tails, tails, tails has no heads at all, so it is out of play.
Seven outcomes remain. They were equally likely before, and removing one does not change how they compare with each other.
So they stay equally likely: each now carries one seventh. One of them is all heads, so the answer is one seventh.

## 3. Derivation

Now the same thing in symbols. Call the event, all heads, A, and the evidence, at least one heads, B.
B holds in seven of the eight outcomes, so its chance is seven eighths.
A and B both hold only for all heads, since A lies inside B. That chance is one eighth.
What is kept has weight seven eighths. Divide by it to make the total one again: one eighth over seven eighths is one seventh.
That is the definition: the chance of A given B is the chance of A and B, divided by the chance of B.
And a conditional probability is still a probability, so every rule from steps five and six holds inside the shrunken space.

## 4. Demonstration

Now keep the event and change only the evidence. Told the first flip is heads, four outcomes remain, and one of them is all heads: one quarter.
"At least one" keeps seven outcomes, "this one in particular" keeps four. More survivors means a smaller chance: one seventh against one quarter.
Told at least two are heads, four outcomes remain again, and one quarter again. That is a coincidence of the numbers, nothing more: the survivors are different.
The event never changed, only the evidence. So before you divide, write the evidence as a list of outcomes and count it.
Listing works for eight outcomes. A deck needs a faster route. Three hearts in a row: call "the first card is a heart" A one. Its chance is thirteen fifty-seconds.
Given A one, twelve hearts are left in fifty-one cards, so A two has chance twelve fifty-firsts. Then A three: eleven fiftieths.
Multiply along the evidence: thirteen fifty-seconds times twelve fifty-firsts times eleven fiftieths is eleven over eight hundred fifty, about one point three percent.
That is the chain rule: A one, times A two given A one, times A three given both. It is the definition rearranged, and step five's chain of shrinking fractions.

## 5. Back to the question

So say it aloud: eight outcomes, tails, tails, tails is gone, seven left, and one of them is all heads. One seventh.
Not one quarter: that is the answer when the first flip is heads, and "at least one" is not "the first one".
The same trap on two dice: twenty-five of thirty-six outcomes have no six, so eleven have one, and double six is one of them. One eleventh, not one sixth.

## 6. Recap

Conditioning keeps the outcomes that fit the evidence and counts inside them: A given B is A and B over B.
The evidence sets the denominator: at least one heads gives one seventh, the first flip gives one quarter.
The chain rule multiplies along the evidence: three hearts in a row is eleven over eight hundred fifty.
"At least one" keeps more outcomes than "this one in particular", so check which one you were told.
The page has two variants, the Tuesday boy and two aces, and the two children problem; the chapter drill has the exercises and a timed set.
