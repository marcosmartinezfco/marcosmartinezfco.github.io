# Design

The look of the site, agreed on the prototype in PR #9. Tokens live in the `@theme` block of
`site/src/styles/global.css`; this file explains them. Change both in the same pull request.

## World

A build-instruction booklet in a trading terminal. Lessons are steps: each shows its step number,
the pieces you already have and the one new piece it adds, then the video, the explanation, things
to play with and a notebook to practise in.

## Colour

Colours are roles, not decoration. Each role has one token.

| Token | Value | Role |
|---|---|---|
| `ground` | `#1B1A1A` | Page background (Low Carbon Trade near-black), with a faint tangerine stud grid |
| `page` | `#242121` | Panels: lesson body, cards, boxes |
| `ink` / `ink-soft` / `ghost` | `#F3EEE8` / `#CFC4BB` / `#A39790` | Text: main, secondary, muted |
| `plate` / `line` | `#3D3734` / `#5D524C` | Quiet borders and keylines |
| `accent` | `#FF9F5C` | Tangerine: what is new in a step, main actions, focus ring |
| `on-accent` | `#1B1A1A` | Text on tangerine |
| `have` | `#5CCC7D` | Emerald: pieces you already have, done lessons |
| `link` | `#FFB27F` | Links inside lesson text |
| `highlight` / `mark-text` | `#FF9F5C` / `#1B1A1A` | Marked key numbers and text selection |
| `screen` / `screen-text` | `#000000` / `#ECE9E2` | Video frame, matching the black Manim videos |
| `right` / `wrong` | `#2F7A3E` / `#B4373B` | Only for meaning: correct/incorrect, gain/loss |

Extra accents, if ever needed, come from the Low Carbon Trade palette only: pink `#FF878C`,
purple `#E472C2`.

## Type

- Headings and interface: **Archivo** (variable), heavy weights (800–900), tight tracking.
- Long text: **Source Serif 4** (variable), `text-lg`, relaxed leading, at most 65 characters a line.
- Maths: KaTeX, rendered at build time.
- Step numbers use the `text-step` size (9rem, line height 0.8).

## Space and layout

- One stud (`spacing-stud`, 1.5rem) is the unit; gaps and padding are multiples of it.
- Content width at most `max-w-6xl`. Lesson text sits in a 65ch column with notes (`<aside>`) in
  the right margin on wide screens; demos and plots (`data-wide`) span the full width.
- Boxes have square corners and a 3px `line` border. No shadows, no rounded cards, no gradients.

## Signature element

The step header: a giant step number, the title, and a "Pieces for this step" box listing known
pieces in muted emerald and the new piece in tangerine.

## Demos and plots

Demos are small Astro components in `site/src/demos/`, framed in a bordered panel, controlled with
native inputs (keyboard ready), with a text description and a sensible state before their script
runs. Plots are drawn at build time as SVG where possible, so they cost no JavaScript.

## Motion

Almost none: hover underlines and colour changes only. Respect `prefers-reduced-motion`; demos never
animate on their own.
