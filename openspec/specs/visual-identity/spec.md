# visual-identity Specification

## Purpose
The look of the site: colour roles, type, layout, figures, motion and the design checks.
## Requirements
### Requirement: Dark terminal look built like a figure plate
The site SHALL have a dark, quiet look: near-black pages (#1B1A1A) under a faint peach dot grid,
warm light text, hairline keylines and square corners. Headings SHALL pair heavy Geist with Geist
Pixel for the last word; labels, captions and numbers SHALL use JetBrains Mono in small caps-like
uppercase; long text SHALL use Source Serif 4. Peach (#FFB98A) SHALL be the one accent: what is new,
main actions, focus and marked numbers; mint (#8FD9BE) marks what the reader already has or has
done; pink and lavender from the owner's Low Carbon Trade palette are the only extra accents.
Figures, demos and videos SHALL sit in bracket-labelled frames (`[ FIG. 1 ]`, `[ DEMO ]`,
`[ VIDEO ]`). Lesson videos sit in a black frame that blends with the page.

#### Scenario: Video on a lesson page
- **WHEN** a lesson video plays inside its page
- **THEN** its black frame sits on the near-black page and the page's accents echo the video's
  colours, so the video looks part of the page rather than pasted in

#### Scenario: Step header
- **WHEN** a visitor opens a lesson
- **THEN** the header shows the step number out of the course total, the course, and each piece the
  step uses, with the new piece in peach and known pieces in mint

#### Scenario: First load
- **WHEN** a visitor opens a page with motion allowed
- **THEN** the heading letters slide up into place, pixel words settle from scrambled glyphs, and
  sections below reveal once as they scroll in; with reduced motion or no JavaScript everything is
  shown at once

#### Scenario: Known AI-default look
- **WHEN** a design change matches a look listed as an AI default in the `frontend-design` skill
  (for example cream background with a terracotta accent)
- **THEN** it is revised before it is built

### Requirement: Approved prototype before pages are built
Before any page other than the prototype is built, a one-page prototype SHALL be made following the
`frontend-design` skill (a design plan checked against known AI-default looks), screenshotted at
phone, tablet and desktop widths, and approved by the owner. The approved choices SHALL be written
to `DESIGN.md`.

#### Scenario: Prototype approved
- **WHEN** the owner approves the prototype
- **THEN** `DESIGN.md` records the palette, type pairing, type scale, spacing, layout rules,
  motion rules and the site's one memorable signature element

#### Scenario: Page work before approval
- **WHEN** a task builds a page before the prototype is approved
- **THEN** it is out of order and waits

### Requirement: Design tokens are the only source of values
Styling SHALL use Tailwind CSS v4. Colours, font families, font sizes, spacing, radii, shadows and
motion timings SHALL be defined once as design tokens in the `@theme` block of
`site/src/styles/global.css`, matching `DESIGN.md`. Tailwind's built-in colour palette SHALL be
switched off, so only our tokens produce classes. Components and pages SHALL use only token-based
classes: no arbitrary values (such as `text-[#3b82f6]` or `p-[13px]`) and no literal colours.

#### Scenario: Built-in colour class
- **WHEN** a component uses a Tailwind default colour such as `bg-blue-500`
- **THEN** no style is generated for it and the class lint check fails, naming the file and class

#### Scenario: Arbitrary value
- **WHEN** a component uses an arbitrary value or a literal colour outside the `@theme` block
- **THEN** the lint check fails and names the file and line

#### Scenario: New value needed
- **WHEN** a page needs a value that no token provides
- **THEN** the token is added to the `@theme` block and `DESIGN.md` in the same pull request

### Requirement: Quality floor on every page
Every page SHALL work from 375 px to 1440 px wide without horizontal scrolling, meet WCAG 2.2 AA
contrast, show a visible keyboard focus, respect `prefers-reduced-motion`, keep text lines under
about 80 characters, and keep long equations from breaking the layout.

#### Scenario: Phone width
- **WHEN** any page is rendered at 375 px wide
- **THEN** nothing scrolls sideways except an equation or code block inside its own scroll box

#### Scenario: Reduced motion
- **WHEN** the visitor's system asks for reduced motion
- **THEN** decorative animation is off and demos start paused

### Requirement: Agents check their own UI work
An agent changing anything visible SHALL screenshot the affected pages with Playwright at 375, 768
and 1440 px, review them against `DESIGN.md` and the quality floor, run the design checker, and
attach the screenshots to the pull request. The `frontend-design` and `impeccable` skills SHALL
live in `.claude/skills/`; screenshots are taken with Playwright scripts.

#### Scenario: UI pull request without screenshots
- **WHEN** a pull request changes files under `site/src/` and has no screenshots
- **THEN** the reviewer sends it back

### Requirement: Automated design checker
Before a pull request that changes anything visible, the agent SHALL run Impeccable's `detect`
checker on the built site (`.claude/skills/impeccable/scripts/impeccable detect site/dist`). Each
finding SHALL be fixed, or recorded as a deliberate exception with its reason under "Audit" in
`DESIGN.md`. The checker SHALL NOT gate CI, because many of its findings on this site are false
alarms; the screenshot review stays the gate.

#### Scenario: New finding
- **WHEN** `detect` reports a finding that is not one of the exceptions listed in `DESIGN.md`
- **THEN** the pull request fixes it or adds it to the list with a reason

#### Scenario: Known exception
- **WHEN** `detect` reports only findings listed as exceptions in `DESIGN.md`
- **THEN** nothing needs to change
