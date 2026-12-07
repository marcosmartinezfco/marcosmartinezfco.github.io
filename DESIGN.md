# Design

The look of the site. Tokens live in the `@theme` block of `site/src/styles/global.css`; this file
explains them. Change both in the same pull request.

## World

A figure plate from a maths notebook, lit on a trading terminal. Pages are near-black under a faint
peach dot grid; every figure, demo and video sits in a frame with a bracketed label like
`[ FIG. 1 ]`. Lessons are numbered steps that show what you already have and the one new idea.

## Colour

Colours are roles, not decoration. Peach is the only accent.

| Token | Value | Role |
|---|---|---|
| `ground` | `#1B1A1A` | Page background, under a 1px peach dot grid (14%, every 1.5rem) |
| `page` | `#242121` | Raised surfaces: notes, panels |
| `ink` / `ink-soft` / `ghost` | `#F3EEE8` / `#CFC4BB` / `#A39790` | Text: main, secondary, muted |
| `plate` / `line` | `#3D3734` / `#5D524C` | Quiet hairlines and keylines |
| `peach` | `#FFB98A` | The accent: headings, what is new, main actions, focus, marked numbers, selection |
| `mint` | `#8FD9BE` | What you already have, done steps, counts |
| `pink` / `lavender` | `#FFB3B6` / `#E9A8DA` | Kind colours (below) and the drift figure |
| `screen` | `#000000` | Video frame, matching the black Manim videos |
| `correct` / `incorrect` | `#2F7A3E` / `#B4373B` | Reserved for meaning only: right/wrong, gain/loss |

Text on peach uses `ground`.

Kind colours, one mapping (`lib/kind-colour.ts`) used on the home index, `/all/` and the course step
list: writing is lavender, course is mint, lesson is peach, project is pink.

## Type

- Headings: **Geist** at heavy weight for the lead words, **Geist Pixel** for the last word. Big,
  tight, left-aligned; the pixel word wraps to its own line.
  A headline shrinks until its longest word fits the row; a word never breaks.
- Labels, captions, numbers, navigation: **JetBrains Mono**, small, uppercase, wide tracking.
  The breadcrumb is the exception: mono, small, normal case, so it reads as a path, not a label.
- Long text: **Source Serif 4**, relaxed leading, at most 65 characters a line.
- Maths: KaTeX, rendered at build time; display equations scroll inside their own box.

## Layout

- Content width at most `max-w-6xl`, generous vertical space between sections.
- Sections open with a mono label above a short hairline (`Margin`); on wide screens the label sits
  in a left column and the content to its right.
- Lesson text (`Prose`): label column, 65ch reading column, notes (`<aside>`) in the right margin;
  demos and plots (`data-wide`) span both text columns. On phones everything stacks.
- Touch targets: on phones (below 40rem) every small link answers taps in a box at least 44px tall
  without growing visually; mark the link `data-tap` (the rule lives in `global.css`).
- Square corners, 1px keylines. No shadows, rounded cards or gradients.
- Above a page title: a breadcrumb (`Courses / Quant interviews / Step 02 of 28`) on course and
  lesson pages; a plain mono section label on the index pages (All, Courses, Writing, 404); nothing
  on the home page.

## Pages

- Header: `MMF` home link, then `[C] COURSES` and `[W] WRITING` (the letters are keyboard shortcuts).
- Footer: one line, `© MMF` and `LinkedIn ↗ GitHub ↗`.
- Home: the full name (Marcos in Geist, Martínez Francisco in Pixel) over a rippling dot field and
  stacked bars (home only), the intro with three quiet buttons (`LinkedIn ↗` solid, `GitHub ↗` and `Courses →` outlined; the internal link has no ↗), the drift band figure (at least 9rem tall on phones), and the index of the latest six items
  with `All →` to `/all/`.
- Course: pixel-word title, synopsis and progress, `[ FIG. 1 ]` dice bell curve in the header, the
  routine above the steps (task, then minutes, how often and start week in mono), the
  steps grouped under peach mono part labels (`CH. 1 · PROBABILITY AND COUNTING`), with the weeks in
  ghost mono after the label and the part's reading list under it, and step numbers running across
  parts; each row shows the kind and notebook count on one line (`LESSON · 1 NOTEBOOK`) and a
  mint `✓ done` marker once the step is marked done (no marker without JavaScript), then `[ FIG. 2 ]` rolling dice.
- Lesson: breadcrumb ending in `Step NN of NN`, title, summary, a "Before this" list (mint have, peach new), the video (when there is none, a one-line strip under the `[ VIDEO ]` bar reading `▶ video coming
  soon`; the full 16:9 box only for a real video), the text with demos, the `Summary` section set off by a
  plate hairline and extra space, Try it (Colab, download, GitHub), then previous, mark as done, next.

## Signature element

The bracket-labelled figure frame, paired with the Geist + Geist Pixel heading.

## Demos and plots

Demos are small Astro components in `site/src/demos/`. Every one sits in `PlotFrame` (the only frame):
a `[ DEMO ]` caption bar when the reader can change something, `[ PLOT ]` when not, a body and a text
caption. Plots are drawn as SVG and scale to their box.

Body conventions, styled once in `PlotFrame` and marked with data attributes:

- `data-lede`: the serif intro line, above the controls.
- `data-control` on a `<label>`: the label text, then a slider (or select) and its readout, stacked and
  at most 28rem wide; `data-control-group` lays several side by side. Controls carry `hidden` and the
  frame's script shows them, so nothing that does nothing without JavaScript shows before it runs.
- `data-readout`: the live line below the plot, mono and uppercase, values in a peach `<mark>`. Live
  regions (`aria-live`) belong on readouts only, and a slider that fires on every step announces on
  `change`, through a visually hidden `data-announce` line, not on `input`.
- `data-actions` with `data-button` (and `data-button="primary"` for the one main action): button rows.
- `data-key`: legends and side notes in `ink-soft`. Swatches use the colour roles above; red and green
  only mean wrong/right or loss/gain.
- Every demo works at 375px without sideways scrolling: when one drawing cannot fit a phone, draw a
  second layout for small screens (Walk draws a row and a column) instead of letting it scroll.
- A demo that quotes a number from its lesson (the luck ceiling 1.49) uses the same run as the lesson,
  and its test pins that number.

## Audit

`impeccable detect site/dist` runs clean once these deliberate ignores are set in the local
`.impeccable/config.json` (not committed): Geist (paired with Geist
Pixel), the section labels on index pages, KaTeX's single-line formula leading, and the open keyline
rows that the detector reads as cramped padding.

## Motion

- First load: heading letters slide up from a clip line, pixel words settle from scrambled glyphs,
  and blocks below fade up in a short stagger.
- Scroll: sections reveal once as they enter. Without JavaScript nothing is hidden.
- Hover: colour changes only. `prefers-reduced-motion` turns all of it off; demos never animate on
  their own.
