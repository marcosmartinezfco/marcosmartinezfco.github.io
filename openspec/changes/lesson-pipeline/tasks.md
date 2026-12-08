## 1. Tools and voice

- [x] 1.1 Copy `reference.wav`, `reference.txt` and `settings.yaml` from Derivada's `lessons/voice/` into `voice/` (paths in `settings.yaml` updated; `.gitignore` allows `voice/*.wav`). Check: the three files are committed and the clip plays.
- [x] 1.2 `manim` and `pyyaml` in `dev`, `mlx-audio` in a `voice` group limited to Apple Silicon Macs, cairo and pango in the CI setup. Check: CI installs Manim and not `mlx-audio`; on the Mac `uv run manim --version` works.
- [x] 1.3 Port `tools/voice.py` from Derivada (clone per line, place on the `.srt`, fail on overflow, join with PyAV) with tests for the pure logic first. Check: `uv run pytest tools` passes in CI.
- [x] 1.4 `tools/video_style.py`: palette, fonts, line timing (`WORDS_PER_SECOND`, `PAUSE`), `script_lines()` reading `script.md`, the `.srt` writer, and test helpers for timing and colours. Check: its tests pass.
- [x] 1.5 CI runs every `courses/**/test_scene.py` on pull requests that touch a lesson's video files. Check: a deliberately wrong number fails CI.

## 2. First video and the look

- [x] 2.1 Step 1 (Probability): `script.md`, `scene.py`, `test_scene.py` per the plan in design.md. Check: tests pass.
- [ ] 2.2 Silent low-quality render with subtitles; Marcos reviews the look and the teaching; iterate. Check: Marcos approves in the PR.
- [ ] 2.3 Record in DESIGN.md (Videos section) anything the first video settled about the look. Check: DESIGN.md updated.

## 3. Upload

- [x] 3.1 Port `tools/youtube.py` (Keychain credentials and refresh token, upload settings, captions, course playlist, `videos.yaml` record, quota stop, `lesson.yaml` update, media cleanup) with tests for the pure logic. Check: tests pass.
- [x] 3.2 `login` once on the Mac. Check: the refresh token is in the Keychain and no token file exists.
- [x] 3.3 Voice step 1 at 4K, upload it unlisted. Check: the video, captions and playlist entry exist; `lesson.yaml` has `youtube` and `duration`; the lesson page shows the player; `/tmp/quant-interviews/probability/` is gone.
- [x] 3.4 If the upload came back private-only because the project is unaudited, request the YouTube API audit (terraform `google` workspace, project `marcosmartinezfco-youtube`). Check: the outcome is noted here. Outcome (2026-12-06): videos switched to unlisted and stayed unlisted; no audit needed.

## 4. Videos, part by part (one branch and pull request per part)

For each step: design, script, scene and test by a builder; review rounds until clean; the part's gate; then voice and upload for the whole part.

- [x] 4.0 Review process: `.claude/agents/video-builder.md`, `.claude/agents/video-reviewer.md`, `tools/review_sheet.py` (one frame per subtitle with its line). Check: the review sheet's tests pass and it runs on step 1.
- [x] 4.0a Voice-timed slots: `tools/video_style.py` times each line to its cached clip plus `PAUSE`. Check: a tool test renders no line longer than its clip plus one frame.
- [x] 4.0c Voice clips checked by a recogniser and regenerated when misheard (`tools/spoken.py`, `tools/voice.py`). Check: `tools/test_spoken.py` passes and every clip of step 2 passes the check.
- [ ] 4.0b `lesson-video` skill with the planning checklist and craft rules; video agents read it; step 2 (backward induction) rebuilt to it and approved by Marcos as a voiced draft. Check: the skill exists and the draft is approved.
- [ ] 4.1 Part 1, steps 1–10 (probability to price a dice game), designed and reviewed until clean, gate passed, then re-voiced and uploaded; the old uploads deleted. Check: ten reviewed videos uploaded, pages show them, the old ids are gone.
- [ ] 4.2 Part 2, steps 11–18 (optimisation to is the edge real). Check: eight videos uploaded, pages show them.
- [ ] 4.3 Part 3, steps 19–23 (research loop to crypto signal). Check: five videos uploaded, pages show them.
- [ ] 4.4 Part 4, steps 24–28 (factors to research presentation). Check: five videos uploaded, pages show them.

## 5. Docs

- [ ] 5.1 AGENTS.md and README: how to make a lesson's video (script, scene, test, silent render, voice, upload) and where media and credentials live. Check: both describe the steps.
- [ ] 5.2 Wiki: a page for the course video pipeline, linked from `personal-site` and `google-cloud`. Check: the page exists and is committed.
