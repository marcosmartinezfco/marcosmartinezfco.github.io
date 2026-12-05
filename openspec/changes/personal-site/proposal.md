## Why

The current site is a 2022 resume template that is no longer maintained. It should become a personal
learning space: courses I make for myself with short voiced videos, starting with preparation for
quant interviews, plus a blog called Writing. The site comes first, because the lesson
pipeline and the voice step (separate changes) need somewhere to publish to.

## What Changes

- **BREAKING:** remove the old resume template (HTML, CSS, JS, fonts, images). It stays in git history.
- New static site built with Astro, served at `marcosmartinezfco.github.io` (a custom domain can come
  later) and deployed to GitHub Pages by GitHub Actions on every push to `main`. Everything is in English.
- Home page that introduces me, links LinkedIn and GitHub, and indexes the latest posts, courses and lessons (all of them at `/all/`).
- Course pages: a course lists its lessons in study order. A lesson page embeds its YouTube video
  and goes further than the video: why the idea works, explained with easy examples, maths, and
  interactive demonstrations the reader can play with.
- A clear public repo layout, one job per top-level folder: content in `courses/` and `writing/`, the
  Astro website in `site/` (it only reads the content), video production in `voice/` and `tools/`,
  project rules in `AGENTS.md`, `DESIGN.md`, `openspec/` and `.claude/`.
- A lesson folder format, `courses/<course>/<lesson>/`, that the site reads, so a lesson is written
  once and the site builds its page from it. The lesson pipeline change produces folders in this format.
- Hands-on first: lessons come with Jupyter notebooks to try things, and courses include projects
  (bigger notebooks that put several lessons together). Every notebook opens in one click (Google
  Colab), can be downloaded or run locally, and is run end to end in CI so it never breaks.
- Writing: blog posts in Markdown.
- A dark, quiet visual identity (heavy Geist with Geist Pixel headings, serif reading text, one
  peach accent on a near-black dot grid, bracket-labelled figure frames) with lesson videos shown in
  a black frame so the Manim style looks intentional. Prototyped and approved before it is locked in `DESIGN.md` and design tokens (the
  fixed list of colours, sizes and spacing agents may use), built with Tailwind CSS.
- Repo setup for agents: `AGENTS.md`/`CLAUDE.md` telling every agent to use the design skills
  (Anthropic's `frontend-design`, Playwright screenshots, Impeccable's checker after a trial on one
  page), pre-commit, and CI checks that block a PR whose site fails to build or breaks the design rules.

## Capabilities

### New Capabilities

- `repo-layout`: the top-level folders, what each one holds, and what must never go in them.
- `site-platform`: Astro project, build, CI checks and deploy to GitHub Pages; replacing the old site.
- `visual-identity`: the design rules every page follows (type, colour, spacing, components) and
  how agents check their work against them.
- `lesson-format`: what a lesson or project folder contains, including its notebooks, and which fields the site needs (title, course,
  order, prerequisites, YouTube id, text). Courses group lessons
  (`courses/<course>/course.yaml`); whether courses are later grouped into paths is still open.
- `course-pages`: course, lesson and project pages, video embed, explanations, maths, interactive
  demos, notebooks to open or download, navigation between lessons.
- `writing`: the blog section.
- `about-page`: home, the full index and shared navigation.

### Modified Capabilities

None (no specs exist yet).

## Impact

- Replaces everything in the repo root; the live site changes when this merges to `main`.
- GitHub Pages source switches from "deploy from branch" to "GitHub Actions".
- New tooling: Node (to build the site only), Astro; Python with uv stays for the lesson pipeline.
- Later changes: `lesson-pipeline` (script, Manim, tests) and `lesson-voice` (local voice + YouTube
  upload) build on `lesson-format`.
