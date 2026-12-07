# Mental maths and how to drill

Every line under a `##` heading is one subtitle and one voice clip, in order; `scene.py` reads them from this file.

**Learning targets.** After this video you can:
- do seventeen times nineteen in your head in six seconds, and say why the trick works;
- use four more tricks: round and adjust, powers of two, shift the decimal, and one over thirteen;
- say how sure you must be before guessing when a wrong answer costs marks;
- run the drill: cold attempts, re-solving misses, and the two logs.

**Concepts used.**
- Squares of numbers and the area of a rectangle: ASSUMED (school maths).
- Middle squared minus gap squared for any gap: ASSUMED (school maths, difference of squares); the gap-one case is shown HERE from a square of cells.
- The four other tricks: TAUGHT HERE, each with its one-line reason (section 4).
- A chance p of being right, a number between zero and one: ASSUMED (school maths); the idea of an average score over many guesses: TAUGHT HERE in plain words, no expected-value machinery.
- The break-even line k over k plus one: TAUGHT HERE (section 4), from a score that is positive or negative.
- Solving a one-line inequality in p: ASSUMED (school maths).
- The speed gates, the drill method and the two logs: TAUGHT HERE, as reported by the sources on the page.

**Thread.**
1. The question: eighty questions in eight minutes is six seconds each, so what is seventeen times nineteen, and how is anyone fast enough? The tricks and the guessing rule are the answer.
2. Intuition: the gate is speed, grinding digit by digit is too slow, so use an easy number nearby: eighteen, the middle of seventeen and nineteen.
3. Derivation: a square of eighteen by eighteen cells, one row off and one column on, shows the answer is eighteen squared minus one.
4. Demonstration: the other four tricks, each with its reason; then the scoring rule, shown on a graph, which tells you when a fast guess is worth it.
5. Back to the question: seventeen times nineteen in six seconds; the drill and the two logs that make that speed; the guessing question answered.
6. Recap: the gate, the five tricks, the break-even line, the drill.

## 1. The question

Eighty questions, eight minutes: six seconds each. What is seventeen times nineteen?
That is the shape of Optiver's eighty-in-eight test, and Flow Traders sets mental maths like it. Both are reported on Glassdoor.
Reports say candidates fail these tests on speed, not on knowledge, so speed is what we train.
To answer in six seconds, we need a trick for this one, four more like it, and, since wrong answers can cost marks, a rule for when to guess.

## 2. Intuition

Optiver's reported pass mark is about fifty-four of eighty. Flow Traders scores plus one right and minus three wrong.
Worked digit by digit, seventeen times nineteen takes far longer than six seconds. So we look for an easy number nearby.
Seventeen is one below eighteen, and nineteen is one above it. Eighteen is the easy middle.
So the answer should sit near eighteen squared, which is three hundred twenty-four. By how much does it fall short?

## 3. Derivation

Draw eighteen by eighteen as a square of cells. Its area is eighteen squared: three hundred twenty-four.
Now build seventeen by nineteen from it. Take one row off the top, and we lose eighteen cells.
Add one column on the right. It is only seventeen tall now, so we gain seventeen cells.
We lost eighteen and gained seventeen, so the rectangle is exactly one cell short of the square.
So seventeen times nineteen is eighteen squared minus one: three hundred twenty-three.
For any pair around a middle it is the school identity: middle squared minus gap squared.

## 4. Demonstration

Four more tricks, each with a one-line reason. Second, round and adjust: forty-seven times eight.
Round forty-seven up to fifty. Fifty times eight is four hundred. Take off three times eight, twenty-four: three hundred seventy-six.
Third, powers of two. Two fifty-six is two to the eight, so its square is two to the sixteen: sixty-five thousand, five hundred thirty-six.
Fourth, shift the decimal: three sixty-five times three point six five. That is thirty-six and a half times ten, times thirty-six and a half over ten.
The tens cancel. And thirty-six and a half squared is thirty-six times thirty-seven, plus a quarter: one thousand, three hundred thirty-two point two five.
Fifth, one over thirteen. Thirteen times eight is a hundred and four, just over a hundred.
So one thirteenth is about four percent under point zero eight, near point zero seven seven: point zero eight to two places.
Now the guessing rule. A guess scores plus one if right and minus k if wrong; a skip scores zero.
If your chance of being right is p, a guess earns, on average, p minus k times one minus p.
Guess when that beats a skip's zero: p times one plus k above k, so p above k over k plus one.
At plus one and minus three, a guess breaks even at three quarters. Below that, skip.
No penalty: it breaks even at zero, so always guess. Minus one: one half. Bigger penalties push it towards one.

## 5. Back to the question

So, seventeen times nineteen: eighteen squared minus one, three hundred twenty-three, well inside six seconds.
That speed comes from drilling. One prep site's Zetamac plan: thirty, fifty, sixty-five, then seventy-five per two minutes.
A rusty candidate needs eight to ten weeks of daily practice, by that plan. About twenty-five minutes a day is this course's own routine.
For puzzles: fifteen to thirty minutes cold, re-derive it the next day, re-solve misses, and never re-read the answer.
Keep two logs. The mental-maths log has the date, the test, the score, the number wrong, your target and a note.
The misses log has the date, the problem, its source, what went wrong, the re-solve date, and whether you solved it cold.
What went wrong is one of four: tool, arithmetic, misread, or no idea. Add a row every session.
And the guessing question: at plus one and minus three, how sure must you be? More than three quarters.

## 6. Recap

Speed gates come first: eighty in eight at Optiver, plus one and minus three at Flow Traders. So speed is what to train.
Five tricks: around a middle square, round and adjust, powers of two, shift the decimal and square, and one over thirteen.
With plus one and minus k, guess only when you are more than k over k plus one sure.
Drill cold, re-solve your misses, and keep both logs. The page has them to copy, and the drill notebook has them as code cells.
