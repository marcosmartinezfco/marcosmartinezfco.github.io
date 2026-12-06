## 1. Foundation (one agent, first)

- [x] 1.1 Remove the old resume template; keep `.gitignore` updated for Node, Python and media
- [x] 1.2 Create the top-level layout (`courses/`, `writing/`, `site/`, `voice/`, `tools/`) with `README.md` explaining it
- [x] 1.3 Write `AGENTS.md` (layout, OpenSpec flow, design workflow, checks before a PR) and a `CLAUDE.md` that imports it
- [x] 1.4 Scaffold Astro in `site/` with pnpm, pinned Node, static output, the site URL and Tailwind CSS v4
- [x] 1.5 Content collections for courses, lessons and writing reading `../courses` and `../writing`, with schemas from `lesson-format` and `writing`, plus build-time checks (lesson list, prerequisites, drafts)
- [x] 1.6 Fixture course with two lessons (one without video, one draft) and a project with a notebook, to exercise every rule
- [x] 1.7 `tools/check_layout.py` with tests, and pre-commit (layout check, banned files, formatting)
- [x] 1.8 CI workflow on pull requests: build, `astro check`, link check, layout check
- [x] 1.9 Notebook checks: `nbstripout` in pre-commit; CI runs changed notebooks with `nbclient` on pull requests and all notebooks weekly
- [x] 1.10 Deploy workflow to GitHub Pages on push to `main`

## 2. Design (after 1.4; owner approval needed)

- [x] 2.1 Copy `frontend-design` into `.claude/skills/`; configure Playwright MCP in `.mcp.json`
- [x] 2.2 Design plan following the skill: dark terminal palette from Low Carbon Trade (near-black, tangerine new, emerald have), instruction-booklet step header, black video frame, type pairing, scale, layout, signature element; checked against AI-default looks
- [x] 2.3 One-page prototype (a lesson page with video placeholder, maths and one demo) with screenshots at 375, 768 and 1440 px
- [x] 2.4 Owner review; iterate until approved
- [x] 2.5 Write `DESIGN.md` and the `@theme` tokens in `site/src/styles/global.css` with Tailwind's default palette switched off; class lint forbidding unknown classes, arbitrary values and literal colours
- [x] 2.6 Trial Impeccable `detect` on the prototype; record the decision in `design.md` and add it to CI if accepted
- [x] 2.7 Accessibility and screenshot job in CI (`@axe-core/playwright` on the sample pages)

## 3. Shared parts (after 2.5)

- [x] 3.1 Base layout, header, footer and 404 page
- [x] 3.2 Build-time maths (`remark-math` + `rehype-katex`); code-block styling waits until a page shows code
- [x] 3.3 Light YouTube embed component and "video coming soon" placeholder

## 4. Pages (after 3; these groups run in parallel)

- [x] 4.1 Course list and course table-of-contents pages
- [x] 4.2 Lesson page: order of sections, previous/next, "Before this" prerequisites
- [x] 4.3 Progress button and done state stored in the browser
- [x] 4.4 Demo library in `site/src/demos/` with the first demo (probability slider redrawing a chart), keyboard and reduced-motion support
- [x] 4.5 Writing list and post pages
- [x] 4.6 Home page with recent lessons and posts
- [x] 4.7 Home intro with LinkedIn and GitHub links, latest-six index and `/all/`; check no email or phone in the build
- [x] 4.8 "Try it" notebook section (Open in Colab, download, view on GitHub) and project page layout

## 5. Launch

- [x] 5.1 Every page screenshotted and reviewed by a separate review agent against `DESIGN.md` and the quality floor
- [x] 5.2 Switch the Pages source to "GitHub Actions", merge, and check the live site
- [ ] 5.3 Archive this change with specs merged into `openspec/specs/`
