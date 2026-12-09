## Context

The 28 steps of "Quant interviews" (`courses/quant-interviews/course.yaml`) each have a page, demos and a notebook. The lesson format already reserves `youtube` and `duration` in `lesson.yaml` and pipeline files in the lesson folder, and course pages show a light YouTube embed or a "video coming soon" strip. Derivada makes voiced Manim videos the same way this change needs: script, Manim scene with subtitles, silent review, a cloned voice placed on the subtitles, upload with captions. Its tools (`voice.py`, `youtube.py`) and voice clip may be copied here (permission confirmed 2026-12-05). The YouTube project and the Desktop OAuth client exist (terraform `google` workspace, project `marcosmartinezfco-youtube`); the client id and secret are in the Mac's login Keychain.

## Goals

- A learner who watches a step's video understands the idea well enough to work the page's examples: every formula is derived or demonstrated, never just stated.
- Learn fast: one idea per video, as long as it needs and no longer, no filler, no intros or outros.
- The video, page and notebook agree on every number.
- Made by hand on the Mac, one lesson at a time, with only the tooling Derivada already proved.

Non-goals: CI rendering or voicing, other languages, Shorts, a thumbnail designer, monetisation.

## Decisions

### The video teaches, the page practises
The video is the first contact with an idea: it builds the intuition, derives the result and shows it working. The page then repeats it in writing with the maths in full, the demos let the learner play, and the notebook makes them do it. So a video does not need every case the page covers; it needs the core argument, made visible.

### Teach, don't state
Each video must make the learner see *why*. Concretely: a formula appears only after the steps that produce it, or after a simulation or picture that shows it holding; every number said aloud is computed in `scene.py` from the same inputs as the page and checked by `test_scene.py`; and every video has at least one demonstration (an animated simulation, a geometric picture, a step-by-step count). Length is set by the argument, not a target.

### Two video shapes
Lessons, in this order (a section may be one line when the idea is small):
1. **The question**: an interview-style question the idea answers, on screen.
2. **Intuition**: a picture or small case that makes the answer feel right.
3. **Derivation**: the result built step by step, every step on screen with its reason.
4. **Demonstration**: a simulation or animation showing the result holds, with the page's numbers.
5. **Back to the question**: the opening question answered with the method, the way to say it in an interview.
6. **Recap**: the general rule and where it applies, in a few words, then at most one line pointing to the page (its demos, notebook and drill).

Projects: **goal** (the question and why it matters), **method** (the lessons it uses, the steps), **result** (the numbers with their uncertainty, shown as the notebook's chart), **what it means** (the verdict, its limits, how to pitch it).

### Script and subtitles are one file
As in Derivada: `script.md` has one `##` heading per section and every line under a heading is one subtitle and one voice clip. `scene.py` reads the lines from the file, so the narration has one source. Each line gets `len(words) / WORDS_PER_SECOND + PAUSE` seconds (2.5 words per second and 0.3 s, Derivada's values; a scene may hold a line longer for an animation). Numbers are spelled the way they should be read ("four pounds twenty-five").

### Look: the site's palette on Manim's black
DESIGN.md already sets the video frame to `screen` black to match Manim. The scenes use the site's colours so the page's accents echo the video: `ink` `#F3EEE8` for text, `ghost` `#A39790` for secondary text, `peach` `#FFB98A` for what is new and the marked result, `mint` `#8FD9BE` for what the learner already has, `lavender` and `pink` for a second and third series, `correct`/`incorrect` only for right/wrong. Fonts: Manim's defaults, the system sans-serif for text, Menlo for code and LaTeX for maths; the site's Geist is not needed in the video. These live in `tools/video_style.py` so all scenes look alike. 16:9, rendered at 4K 60 fps (`manim -qk`). Subtitles are not burned in: the `.srt` is uploaded as English captions.

### Voice: Marcos's Derivada voice
Marcos designed `s2-precise` with Qwen3-TTS VoiceDesign for Derivada and chose to use it here too (2026-12-06). `reference.wav`, `reference.txt` and `settings.yaml` are copied into `voice/`, and every line is cloned from that clip with the Base model, seed plus line number, on the Mac (MLX). The clip defines the voice; replacing it means re-voicing every uploaded video, and only Marcos decides it. Each clip is placed at its subtitle's start; a clip longer than its slot fails the step and names the line (fix: shorten the line or hold it longer), nothing is sped up or cut.

### Upload: unlisted first, one playlist
`tools/youtube.py`, ported from Derivada's `lessons/youtube.py`: OAuth client id and secret from the Keychain, the refresh token stored back in the Keychain after one browser login (the app is published, so it does not expire after 7 days). Each video goes up **unlisted** (Marcos, 2026-12-06: a private video does not play when embedded, and the page should show it at once), category Education, `containsSyntheticMedia: true`, title `Quant interviews NN · <title>`, a description with the summary, the page URL and a line saying the narration is AI-generated. English captions from the `.srt`. One playlist, "Quant interviews", in study order. A record file `courses/quant-interviews/videos.yaml` holds each step's video id, playlist and captions state, so a rerun after the daily quota only does what is left. Once a video is fully up, its id and duration go into `lesson.yaml` and its local media are deleted. Marcos switches videos to public in YouTube Studio when he is happy with them.

Quota (Derivada's reading, 2026-11-26): `videos.insert` has its own bucket of 100 a day; captions cost 400 units and playlist items 50 of 10,000 a day, so about 24 videos a day. Uploads from an unaudited project were not forced private in Derivada's test (they went up unlisted); if they are, the YouTube API audit is requested (task 3.4).

### Order of work
Videos are made in course order, chapter by chapter (the chapters of `course-replan`), one pull request per video, stacked with `gh stack`, one stack per chapter, merged bottom-up. For each video: plan, script and scene by a builder agent; review rounds by Opus reviewers (story, maths, sync) until clean, the last round also checking consistency with the chapter's earlier videos; a 1080p voiced draft that Marcos watches and approves; then the 4K voiced take and the upload. Backward induction (ch. 0) was the pilot that set the standard, recorded in the `lesson-video` skill.

Why one pull request per video (2026-12-09): a part's worth of videos in one pull request could not be approved one by one, and the first rebuilt videos showed each needs Marcos's own viewing before upload.

Why reviewers and a design (2026-12-06): Part 1 first went up after only the builders' own checks and a glance at contact sheets, and step 1 opened on the birthday question then turned to dice without saying why. Derivada had learned the same lesson: gaps are caught when the script is designed, by reviewers reading as the learner, not after the video is made. Frames taken every few seconds hid empty screens and lost labels; the review sheet takes one frame per line, with the line, so the picture can be checked against the words.

## Video plan

What each video covers is set by its chapter's design brief in `course-replan` (one video per lesson, 2–4 lessons per chapter, plus the ch. 12 project).

## Risks

- **Voice clips overflow their slots** on dense lines (numbers, formulas). Mitigation: the step fails and names the line; shorten it or hold it longer. Derivada's numbers: about 2.5 words per second.
- **4K renders are slow** (about 9 minutes a lesson in Derivada), the bottleneck. Mitigation: render silent at low quality while iterating (`-ql`), 4K only for the final take; renders of different lessons run in parallel.
- **The same voice on two channels** (Derivada and personal). Accepted by Marcos, who designed it.
- **A number drifts** between video and page. Mitigation: `test_scene.py` computes every spoken number from the page's inputs, and a page change that moves a number fails its scene test.
- **Quota or forced-private uploads.** Mitigation: the record file resumes; request the audit if uploads come back private-only.
