## ADDED Requirements

### Requirement: Script as subtitles
Each lesson's narration SHALL live in `script.md` in its lesson folder: a title, then one `##` heading per section of the video, and under each heading one line per subtitle. Every line SHALL be one subtitle and one voice clip, in English, with numbers written the way they are read. `scene.py` SHALL read the lines from `script.md`, so the narration has a single source.

#### Scenario: Line becomes a subtitle
- **WHEN** a lesson is rendered
- **THEN** its `.srt` has one entry per line of `script.md`, in order, with the line's exact text

#### Scenario: Narration edited
- **WHEN** a line of `script.md` changes and the scene is rendered again
- **THEN** the video's subtitle and later its voice clip change with it, with no edit to `scene.py`

### Requirement: Line timing
Each line's slot SHALL be its voice clip's length plus `PAUSE` (0.3 s), rounded up to a whole frame, once `voice.py` has cached the clip; before that, a line SHALL be on screen for at least its word count divided by `WORDS_PER_SECOND` (2.5) plus `PAUSE`. A voiced video is therefore rendered twice: once to make the clips, once timed to them, so no line waits on silence.

#### Scenario: Short slot
- **WHEN** a scene gives an unvoiced line less time than its word count needs
- **THEN** the scene's test fails and names the line

#### Scenario: Slot follows the clip
- **WHEN** a line's clip is cached and the scene is rendered again
- **THEN** the line's slot is the clip's length plus `PAUSE`, whatever hold the scene asked for

### Requirement: Teach, don't state
Every formula a video uses SHALL appear only after the steps that derive it on screen, or after a simulation or picture that shows it holding. Every video SHALL contain at least one demonstration: an animated simulation, a geometric picture or a step-by-step count. A video's length SHALL be set by its argument, not by a target.

#### Scenario: Formula without a derivation
- **WHEN** a script states a formula that no earlier line or animation derives or demonstrates
- **THEN** the video is not ready for review

#### Scenario: No demonstration
- **WHEN** a video has no simulation, picture or step-by-step count
- **THEN** the video is not ready for review

### Requirement: Every number computed on screen
Every number a video says SHALL be computed on screen before it is said: each operation shown row by row, each term carried into its sum, and each reduction of an equation shown as its own step, one step per narrated line. A number that stands in for a random outcome SHALL first be shown as the average of the outcomes it replaces. Definitions SHALL be exact: an expected value is the probability-weighted average, and the long-run average of trials only approaches it.

#### Scenario: Number by assertion
- **WHEN** a line says a number that no earlier animation computes
- **THEN** the video is not ready for review

#### Scenario: Two steps in one line
- **WHEN** one line's animation changes an equation by more than one step
- **THEN** the video is not ready for review

### Requirement: Screen and voice complement each other
The voice SHALL explain and the screen SHALL show: objects, numbers, equations, their changes, and short tags pointing at things. The screen SHALL NOT show a sentence that repeats the narration. Every video SHALL open, after its question, with an index of its chapters and keep a small tag naming the current chapter in a corner.

#### Scenario: Narration on screen
- **WHEN** a frame shows a sentence that the line under it says
- **THEN** the video is not ready for review

#### Scenario: Chapter index
- **WHEN** a lesson video starts
- **THEN** its question is followed by the list of its chapters, and every later frame names the current chapter in a corner

### Requirement: Video shapes
A lesson video SHALL follow, in order: the question (an interview-style question the idea answers), intuition, derivation, demonstration, back to the question (answered with the method), and a recap that names the general rule and where it applies, without re-teaching a step, and ends with at most one line pointing to the page (its demos, notebook and drill live there). A project video SHALL follow: goal, method, result (with its uncertainty), and what it means. Each video SHALL cover what its chapter's design brief lists for its lesson. Only lessons and projects have videos; drills and guides do not.

#### Scenario: Lesson video
- **WHEN** a lesson's script is reviewed
- **THEN** its `##` sections are the six lesson sections, in order

#### Scenario: Project video
- **WHEN** a project's script is reviewed
- **THEN** its `##` sections are goal, method, result and what it means

### Requirement: Numbers checked against the page
Every number a video states or shows SHALL be computed in `scene.py` from the same inputs the page and notebook use, and `test_scene.py` in the lesson folder SHALL check each against the value on the page.

#### Scenario: Number drifts
- **WHEN** a page's number changes and the scene still says the old one
- **THEN** `test_scene.py` fails and names the number

#### Scenario: Tests run in CI
- **WHEN** a pull request touches a lesson's `script.md`, `scene.py` or `test_scene.py`
- **THEN** CI runs its `test_scene.py` without rendering

### Requirement: Course look
Scenes SHALL use the shared style in `tools/video_style.py`: Manim's black background, the site's colours (`ink` text, `ghost` secondary text, `peach` for what is new and the marked result, `mint` for what the learner already has, `lavender` and `pink` for further series, `correct` and `incorrect` only for right and wrong), the system sans-serif for text, a monospace font for code and LaTeX for maths. Videos SHALL be 16:9 at 3840×2160 and 60 fps, with on-screen text in English and no burned-in subtitles.

#### Scenario: Off-palette colour
- **WHEN** a scene sets a colour that is not in `tools/video_style.py`
- **THEN** the scene's test fails and names the colour

### Requirement: Design before the scene
Before any scene code, a lesson's `script.md` SHALL open, above its first `##` heading, with a design: the learning targets ("After this video you can …"), every concept the narration uses marked taught here, taught in step N (earlier in the course order) or assumed (school maths), and the thread: one line per section saying what it does and how it leads to the next. The opening question SHALL be the thread: each section works toward answering it or says aloud why it is a detour, and the video ends by answering it.

#### Scenario: Unbridged jump
- **WHEN** a section starts on a topic the previous line did not lead to
- **THEN** a reviewer reports it, and the line that bridges it is added before voicing

#### Scenario: Concept from a later step
- **WHEN** the narration uses a concept the design marks as taught in a later step, or does not list
- **THEN** a reviewer reports it

### Requirement: Reviewed before voice
A lesson's video SHALL be rendered silent, with subtitles, at low quality, and SHALL be voiced only after review: builder agents (`.claude/agents/video-builder.md`) write the design, script and scene; reviewer agents on Opus (`.claude/agents/video-reviewer.md`) read the design, script, scene, page and review sheets (`tools/review_sheet.py`: one frame at the end of each subtitle, with the line under it) through three lenses (story, maths, picture-narration sync) and report without editing; a builder applies the reports; a fresh reviewer reviews again until a round reports nothing, at most four rounds, after which what is left goes to Marcos. When a chapter's videos are done, one Opus gate reviewer checks them together for consistency (notation, colours, references between lessons), and the builder fixes what it finds. The voiced take SHALL be the 4K render. Marcos MAY ask for changes after upload; a changed video goes through the same review, and its new upload replaces the old one, which is deleted.

#### Scenario: Voice before a clean review
- **WHEN** a lesson's latest review round reported problems
- **THEN** no voice is generated for it

#### Scenario: Picture out of step
- **WHEN** a review-sheet tile shows a picture that does not match its line, or an empty screen under it
- **THEN** the sync reviewer reports the line and what the picture should show

### Requirement: Draft approved before upload
Before a video is uploaded, Marcos SHALL watch a voiced 1080p draft and approve it. The craft rules learned from his feedback SHALL be kept in the `lesson-video` skill (`.claude/skills/lesson-video/SKILL.md`), updated in the pull request that applies the feedback.

#### Scenario: Upload without approval
- **WHEN** a video has not been approved as a voiced draft
- **THEN** it is not uploaded

### Requirement: Media outside the repo
Renders, voice clips and voiced videos SHALL be written under `/tmp/quant-interviews/<lesson-id>/`, never inside the repository, and SHALL be deleted once the lesson's video is uploaded with its captions.

#### Scenario: After upload
- **WHEN** a lesson's video and captions are uploaded
- **THEN** its folder under `/tmp/quant-interviews/` no longer exists
