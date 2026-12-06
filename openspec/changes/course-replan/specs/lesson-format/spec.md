## ADDED Requirements

### Requirement: Timed problem set
Every published lesson and project SHALL end its notebook with a timed problem set: five to ten interview-style problems on the lesson's ideas, each with a target time, at least one of them a follow-up that changes a rule of an earlier problem, and each answer folded under a "Show the answer" box like the exercise solutions, holding the answer and the one-line way to say it aloud. The set SHALL name, by chapter or page, an outside source with more problems of the same kind.

#### Scenario: Learner drills a lesson
- **WHEN** a learner finishes a lesson's notebook
- **THEN** they find five to ten timed problems with target times, folded answers, a rule-change follow-up and a pointer to more problems

#### Scenario: Wrong answer in a set
- **WHEN** a folded answer's code raises an error or disagrees with the stated answer
- **THEN** `tools/run_notebooks.py` fails and names the notebook and the cell

### Requirement: Interview level
In a course that prepares for interviews, every lesson SHALL open on a real interview question at the level firms ask, teach the one tool that answers it, work two or three variants of it (a changed rule, the interviewer's follow-up), and end with the answer as it would be said aloud. Ideas the learner met at university SHALL take a sentence, not a section. The page, the notebook and the video SHALL follow the same question.

#### Scenario: Lesson opens
- **WHEN** a learner starts a lesson of an interview course
- **THEN** the first thing they meet is an interview question, not a definition

#### Scenario: Basics
- **WHEN** a lesson needs a basic rule, such as adding the chances of outcomes that cannot happen together
- **THEN** it states the rule in a sentence and moves on to the interview question
