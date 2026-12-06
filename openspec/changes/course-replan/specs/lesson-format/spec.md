## ADDED Requirements

### Requirement: Timed problem set
Every published lesson and project SHALL end its notebook with a timed problem set: five to ten interview-style problems on the lesson's ideas, each with a target time, at least one of them a follow-up that changes a rule of an earlier problem, and each answer folded under a "Show the answer" box like the exercise solutions, holding the answer and the one-line way to say it aloud. The set SHALL name, by chapter or page, an outside source with more problems of the same kind.

#### Scenario: Learner drills a lesson
- **WHEN** a learner finishes a lesson's notebook
- **THEN** they find five to ten timed problems with target times, folded answers, a rule-change follow-up and a pointer to more problems

#### Scenario: Wrong answer in a set
- **WHEN** a folded answer's code raises an error or disagrees with the stated answer
- **THEN** `tools/run_notebooks.py` fails and names the notebook and the cell
