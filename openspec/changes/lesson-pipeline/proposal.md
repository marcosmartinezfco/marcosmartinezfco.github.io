## Why

All 28 steps of "Quant interviews" are written and published, but every page shows "video coming soon". The course is meant to be learned fast, and a short voiced animation that derives an idea and shows it working is the quickest way in; the page, demos and notebook then carry the detail and the practice. The YouTube project and OAuth client now exist (terraform `google` workspace), and Derivada has already proved the way to make these videos, so this change defines how each step gets its video and what every video covers.

## What Changes

- Every lesson and project gets a narrated video, made the Derivada way, on the Mac:
  1. **Script**: `script.md` in the lesson folder; every line under a `##` heading is one subtitle and one voice clip.
  2. **Scene**: `scene.py`, a Manim scene that reads the script and times each line from its word count; `test_scene.py` checks every number the video states against the page.
  3. **Silent render** with subtitles (`.srt`), at 4K. Marcos watches it; iterate until it teaches well.
  4. **Voice**: each subtitle line is voiced by cloning the locked voice clip and placed at its line's start; the animation is never re-timed.
  5. **Upload** to the personal YouTube channel, with English captions from the `.srt`, into one course playlist; the video id goes into `lesson.yaml` and the page shows the player.
- **Teach, don't state:** every formula in a video is derived on screen or demonstrated by a simulation or picture before it is used; every video shows at least one demonstration. Length is whatever the idea needs.
- **One video shape** for lessons (question, intuition, derivation, demonstration, interview question, recap) and one for projects (goal, method, result, what it means). The plan for each of the 28 videos (what it covers, what you learn, what is shown) is in `design.md`.
- **Look**: the site's own palette on Manim's black screen (peach for what is new, mint for what you already have, ink text), so the video blends with the page's black video frame.
- **Voice**: the voice Marcos designed for Derivada (`s2-precise`), copied into `voice/` with its settings.
- **Tools** in `tools/`: `voice.py` (clone, place, join) and `youtube.py` (login, upload, captions, playlist, resume), ported from Derivada; OAuth client and token read from the Mac's login Keychain.
- Rendered media live outside the repo and are deleted once a video is uploaded.

## Capabilities

### New Capabilities
- `lesson-video`: the script, scene and test files, the video shapes, the teach-don't-state rules, the look and the render steps.
- `voice-track`: the locked voice clip and how each line is voiced and placed.
- `youtube-upload`: credentials, upload settings, captions, the course playlist, the record that makes reruns resume, and cleanup.

### Modified Capabilities
- `lesson-format`: the lesson folder's pipeline files are now defined here (`script.md`, `scene.py`, `test_scene.py`), and `youtube` and `duration` are written by the upload.

## Impact

- New per lesson: `script.md`, `scene.py`, `test_scene.py` in each of the 28 lesson folders.
- New: `voice/` (clip, its text, settings), `tools/voice.py`, `tools/youtube.py`, `tools/video_style.py`, their tests; `manim` and `pyyaml` in the `dev` dependency group and a macOS-only `voice` group (`mlx-audio`) in `pyproject.toml`; CI installs cairo and pango for Manim.
- Changed: `lesson.yaml` of each lesson (`youtube`, `duration`), AGENTS.md (video steps), README.
- Outside the repo: renders in `/tmp/quant-interviews/`, deleted after upload; Keychain items `youtube-oauth-client-id`, `youtube-oauth-client-secret` and the refresh token; videos on the personal channel.
- Not in scope: rendering or voicing in CI, other languages, Shorts.
