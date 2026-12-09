---
name: lesson-video
description: Plan, script, animate and check a course lesson video (script.md, scene.py, test_scene.py) so it teaches like a 3Blue1Brown video. Use before designing, building, fixing or reviewing any lesson video, and when Marcos gives feedback on one; add each lesson he teaches us to the craft rules here.
---

# Lesson videos

The `lesson-video` spec (under `openspec/changes/*/specs/` or `openspec/specs/`) says what a video
must be. This skill says how to make one well. When Marcos gives feedback on a video, fix the video
and add the general lesson here, in the section it belongs to, in the same pull request.

## 1. Plan before any scene code

Write the design at the top of `script.md`, before the first `##` heading:

- **Learning targets**: 2–4 lines, "After this video you can …".
- **Concepts used**: each one marked TAUGHT HERE, TAUGHT IN STEP N or ASSUMED (school maths only).
- **Thread**: one line per section. The opening question drives every section; a detour says so out
  loud ("To answer that, we first need …"). The video answers the question, then shows the rule transferring.
- **Chapters**: 3–5 short names. They become the index at the start and the corner tag.
- **The general rule**: the one line the learner should carry to other problems (for backward
  induction: value = max(stop now, carry on), filled in from the end), and 2–3 kinds of problem
  where it applies. Plan this before the example, because the example exists to reach it.

The whole video's arc is **concrete example → pattern → general rule → where else it applies**.
Build the example fully, then name what it was an instance of, then show it working beyond the
example. Inside each section: **goal → definition → formula → worked example → check → takeaway**.
For every number the video will say, plan where it is computed on screen.

## 2. Craft rules

**One idea per video.** A video teaches one method on one example and answers its opening
question. Its length follows the argument, but past about 60 narrated lines, look for a second idea.
Allow one extension that shows the rule transferring (a third roll), placed in "back to the
question", after the answer and before the recap. Every other variant, trap or follow-up problem
goes on the page or the drill. If the plan still holds two ideas, cut the second to the page; if it
cannot be cut, flag it to Marcos as a possible new lesson.

**Explain the why, simplest split first.** Lead with the idea and the reason, in the plainest split
of the problem, before any formula. A learner who hears only the narration can say at every line
why it is being said.

**Exact definitions.** State a definition the way a textbook would, never a loose paraphrase. An
expected value is the probability-weighted average, a theoretical number. The average of many
trials comes close to it, by the law of large numbers. Never define one as the other.

**Explain once, then trust the learner.** Explain each idea once, well. Within the same video (a
few minutes), assume it is remembered: later lines use it plainly ("average the worth column"), and
the second application of a method is shorter than the first ("squeeze the rows again"). Do not
re-explain a definition, the reason for a rule, or the step just said. Edit check: read the script top to bottom and
cut every clause that says something the learner heard less than about two minutes earlier.

**Generalise what the example taught.** A worked example is never the point. After it, name the
pattern ("notice the order: each value needed the one after it"), say why the method works (start
at the end, because the last step is the only one known for sure), put the general rule on screen
in one line, grown out of the example's own formula, and name the kinds of problem where it
applies.

**Extend a method by saying where the new step goes.** When the example grows (a third roll, one
more period), say where the new step sits ("put the new roll in front") and refer to the old steps
by their new places. The second pass is shorter than the first: no re-derivation, no restated
probabilities, no recomputing in words what the screen already computed.

**Show notation in time order before using it.** Before a formula indexes steps (rolls left, periods
to expiry), lay the process out on a timeline in the order it is played, label each step with its
index, and say which way the index runs ("one roll later means one fewer roll left, so V k minus
one"). Say why the starting value is known outright (the last roll is a fresh die whatever came
before). A recursion the learner cannot place on the timeline will look backwards to them.

**Every number computed on screen.** No number appears by assertion. Show the operation row by row
(`2 × 1/6 = 2/6`, never something that reads like `1/6 × 1/6`). Each term flies from its row into
the sum. Then reduce the sum.

**One equation step per narrated line.** Each line says one operation; its animation is one
`TransformMatchingShapes` from the previous form to the next. Never chain several morphs in one
`Succession`: Manim adds every step's mobjects at the start, so they pile up on top of each other.
Colour the final form.

**Make substitutions concrete.** When a number stands in for something random (a re-roll is "worth
3.5"), first show what it averages over (the grid of every outcome), then squeeze it into the
number. Never ask the learner to accept a replacement they did not see.

**Numbers a voice can say.** Say short numbers ("four and a quarter", "fourteen thirds"). A long
number or a long fraction is shown exactly on screen and said rounded ("about two point six
million", "about seventy percent"). Never read algebra symbol by symbol: show the formula and say
what it means. Never read a list of four or more numbers aloud; show them. A rounded spoken figure
rounds the exact value already on screen, and `test_scene.py` checks the exact value.

**Speak to a first-time viewer.** No course bookkeeping in the narration: no step numbers ("as step
thirteen showed"), promises ("we'll prove this later"), sources or pointers to the drill. The recap
may end with one line pointing to the page, where the demos, notebook and drill live. A tool from an earlier video is used by name, in a clause at most.

**The recap names the rule.** The last lines say the general rule and where it applies, in a few
words each: the method, not the example. They never recompute the answer or re-teach a step.
They may end with one line pointing to the page.

**Voice and screen complement each other.** The voice explains; the screen shows objects, numbers,
equations, how they change, and one-word tags pointing at things ("keep", "re-roll", "worth").
Never put a sentence on screen that repeats the narration. Text is a judgement call, not a ban:
keep a word or a list when it helps the viewer follow what is happening.

**Chapter index, then a corner tag.** After the opening question, show the chapter list, then keep
a small `n · Chapter` tag in the top-left corner that changes at each chapter.

**3Blue1Brown visuals.** Build one persistent picture (a table, bars, a mean line) and evolve it:
bars grow, terms fly, lines move, gains light up. Every animation explains something; cut
decoration.

**No silence between lines.** Slots follow the real voice clip (see §3), so never pad with holds.

## 3. Build and check

Render, voice, render again: the second render times each line to its clip, so nothing waits on
silence.

Each clip is checked by a speech recogniser (wrong number, garbled or mumbled word → up to three
takes, best kept). A line still reported unclear has a `<clip>.heard` file in the clips folder and is
not retried: listen to it, then `touch <clip>.ok` to accept it, or delete the `.heard` file (or
reword the line) to try again. Do the timed render only once every clip is settled, so no slot
follows a clip that is then replaced.

```bash
L=courses/<course>/<lesson>
uv run pytest $L && uv run ruff check $L && uv run ruff format $L
grep -vcE '^\s*(#|$)' $L/scene.py            # code lines, 300 at most
uv run python tools/render.py $L && uv run python tools/review_sheet.py $L   # read every sheet
```

- On each sheet tile: does the picture show what its line says? Nothing overlapping, nothing off the
  frame, nothing stale left from an earlier line.
- Look between the tiles too: pull frames from the middle of each equation morph and fly
  (`ffmpeg -ss <line start> -t 1.6 -i <video> -vf "fps=5,tile=4x2" …`) and check that no step
  collapses on top of another.
- Manim traps: an `Indicate` that runs with a `FadeIn` of the same object freezes it invisible; an
  object shown again after it was faded out comes back (fade the group, not its parts); arrows and
  labels must sit in the panel group that gets faded.
- Tests never build TeX (CI has no LaTeX): stub `mx`/`tx` with `monkeypatch`.

**Draft for Marcos.** Before any upload, render a voiced 1080p draft, open it for him, and wait for
his approval:

```bash
voice() { PYTHONPATH=tools uv run python -c "import voice; voice.FINAL_HEIGHT=1080
from pathlib import Path; raise SystemExit(voice.voice(Path('$L')))"; }
render() { PYTHONPATH=tools uv run python -m manim -qh --media_dir /tmp/<course>/<lesson> $L/scene.py --write_all; }
render; voice; render; voice; open /tmp/<course>/<lesson>/voiced.mp4
```

## 4. Review

Before Marcos sees a draft, a reviewer reads it as a first-time learner: a STEM graduate who has
forgotten most of their probability, has seen only the earlier steps, and hears the video once.
For each line: what do I see, what do I hear, and could I follow without pausing?
