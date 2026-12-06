## Context

The repo serves a 2022 static resume template from `main` ("deploy from branch"). It becomes a public
learning site. Lessons are produced the way the Derivada course produces them (Manim video, locked
Qwen3-TTS voice, YouTube), and we may reuse Derivada's code and voice clip. This change builds the
site and the content format; the `lesson-pipeline` and `lesson-voice` changes come after and write
into `courses/`. The repo is public, so GitHub Actions minutes are free.

## Goals / Non-Goals

**Goals:** a fast static site that looks crafted and matches the videos; a lesson format both the
site and the pipeline agree on; checks strong enough that parallel agents cannot merge broken or
off-design work; a repo a stranger can understand in a minute.

**Non-Goals:** making lessons, videos or voice (later changes); accounts, comments, search, analytics;
a custom domain; Spanish; deciding whether courses are grouped into paths.

## Decisions

### Astro in `site/`, content outside it
Astro builds plain HTML and ships JavaScript only for interactive parts ("islands"), which suits
reading pages with a few demos. Content collections with the glob loader read `../courses` and
`../writing` and validate front matter with schemas, so a bad `lesson.yaml` fails the build.
*Alternatives:* Next.js (made for apps with servers; static export loses features and ships React to
every page); Hugo (fast, awkward templates); MkDocs Material (looks like documentation). Astro at the
repo root was rejected to keep site code apart from content and Python tools.

### Tailwind CSS v4, locked to our tokens
Tailwind is fast to write, standard, and agents are fluent in it, which matters with several agents
working at once. Its risk is the default "template" look, so v4's CSS-first `@theme` block holds our
tokens and resets the built-in palette (`--color-*: initial`); a default class like `bg-blue-500`
then produces nothing. A class lint (`eslint-plugin-better-tailwindcss`, rules for unknown classes
and arbitrary values) fails on `text-[#abc]`-style escapes. *Alternative:* plain scoped CSS with
custom properties and stylelint; fully in our hands but slower to write and less familiar to agents.

### Maths at build time
`remark-math` + `rehype-katex` turn LaTeX into HTML during the build; only KaTeX's CSS and fonts are
sent. *Alternative:* MathJax in the browser; slower, shifts the layout while loading.

### Demos as islands
Demos are small components in `site/src/demos/`, loaded with `client:visible` so their script runs
only when scrolled into view. The default library is plain TypeScript with SVG or Canvas; a heavier
library needs a reason in the pull request. Each demo renders a static state at build time.

### Notebooks open in Colab
"Open in Colab" links point at the notebook on GitHub (`colab.research.google.com/github/<repo>/blob/main/<path>`),
so nothing is hosted by us and visitors get a full Python with no setup. Notebooks keep no outputs
and run in CI with `nbclient` (Derivada's practice); `nbstripout` in pre-commit strips outputs. A
first cell installs packages only when it detects Colab. *Alternatives:* JupyterLite (runs Python in
the browser on our own static site; appealing but limited packages, a big download and its own build
step, so it stays an option for later); Binder (free but slow to start and unreliable). Writing
standards for notebooks (goals, hints, solutions) belong to the `lesson-pipeline` change.

### Light YouTube embed
A small component shows the thumbnail and a play button and swaps in a `youtube-nocookie.com`
iframe on click (the `lite-youtube-embed` approach). Saves about 1 MB per page and avoids cookies
until the visitor chooses to play.

### Package manager and versions
pnpm, with Node pinned in `.nvmrc` and `packageManager` in `site/package.json`. Python stays on uv
for `tools/` and lessons.

### Checks
- `astro check` for types and content schemas.
- A link checker over `site/dist/` for internal links.
- Accessibility with `@axe-core/playwright` on the sample pages, which also takes the 375/768/1440
  screenshots uploaded as a workflow artifact.
- `tools/check_layout.py` for the allowed top-level entries and banned files (also a pre-commit hook).
- The Tailwind class lint for the token rule. Impeccable `detect` stays a local audit, not a CI gate:
  the trial found real issues (eyebrow labels, cramped tags) but most hits were false positives on
  keyline rows and KaTeX, so its ignores and their reasons live in `DESIGN.md`.

### Deploy
`actions/upload-pages-artifact` + `actions/deploy-pages` on push to `main`, Pages source set to
"GitHub Actions". The same build job runs on pull requests without deploying.

### Design workflow for agents
`frontend-design` is copied into `.claude/skills/` (pinned version). Playwright MCP is configured in
`.mcp.json` so every agent can look at its work. `AGENTS.md` makes the screenshot review part of
"done". `DESIGN.md` is written once from the approved prototype and then changes only by pull
request.

## Risks / Trade-offs

- [Agents drift from the design] → tokens-only lint, screenshots on every UI PR, a separate review
  agent, `DESIGN.md` as the single reference.
- [Impeccable is one person's project and untested here] → trial on one page before it gates CI.
- [Content outside `site/` confuses Astro's dev server watching] → glob loader with explicit `base`;
  verified in the foundation task.
- [The light editorial look drifts into the widely copied "cream and terracotta" AI default] →
  the design plan is checked against the skill's list of AI defaults; our own palette and signature
  element are chosen and approved in the prototype.
- [Dark Manim videos clash with light pages] → videos sit in a dark frame; the accents echo the
  videos' highlight colours.
- [GitHub Pages has no previews per pull request] → screenshots and the built site as a workflow
  artifact.

## Migration Plan

1. Build everything on a branch; the old site stays live.
2. Switch the Pages source to "GitHub Actions" in the repo settings just before merging.
3. Merge; the first deploy replaces the old site.
4. Rollback: revert the merge commit; the workflow redeploys the previous state (the old template
   stays in history, and the Pages source can be set back to the branch).

## Open Questions

- Grouping courses into paths: decided when the first course is planned.
- Dark theme: only if wanted later; tokens make it a separate set of values.
- JupyterLite for running notebooks inside the site: revisit once there are enough notebooks.
