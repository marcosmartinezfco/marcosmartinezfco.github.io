## ADDED Requirements

### Requirement: Dark terminal look built like an instruction booklet
The site SHALL have a dark, bold look: near-black pages (#1B1A1A) on a faint stud grid, warm light
text, square keylines, a heavy sans-serif for headings and a readable serif for long text. Colour
SHALL carry meaning: tangerine (#FF9F5C) marks what is new in a step and the main actions, emerald
marks what the reader already has, and the owner's Low Carbon Trade palette (pink, purple) is the
only source of extra accents. Lessons SHALL read like build instructions: a large step number, the
pieces the step uses (had and new), then video, explanation, demos and practice. Lesson videos sit
in a black frame that blends with the page.

#### Scenario: Video on a lesson page
- **WHEN** a lesson video plays inside its page
- **THEN** its black frame sits on the near-black page and the page's accents echo the video's
  colours, so the video looks part of the page rather than pasted in

#### Scenario: Step header
- **WHEN** a visitor opens a lesson
- **THEN** the header shows the step number, the course, and each piece the step uses, with new
  pieces in tangerine and known pieces in muted emerald

#### Scenario: Known AI-default look
- **WHEN** the design plan matches a look listed as an AI default in the `frontend-design` skill
  (for example cream background with a terracotta accent)
- **THEN** the plan is revised before the prototype is built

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
attach the screenshots to the pull request. The `frontend-design` skill SHALL live in
`.claude/skills/`, and the Playwright MCP server SHALL be configured for the project in `.mcp.json`.

#### Scenario: UI pull request without screenshots
- **WHEN** a pull request changes files under `site/src/` and has no screenshots
- **THEN** the reviewer sends it back

### Requirement: Automated design checker after a trial
Impeccable's `detect` checker SHALL be trialled on the prototype page first. If its findings are
useful, it SHALL run as a CI check on pull requests; if not, the decision and the reason SHALL be
recorded in `design.md` and the screenshot review stays the only gate.

#### Scenario: Trial accepted
- **WHEN** the trial finds real problems without many false alarms
- **THEN** `impeccable detect` runs in CI and a finding blocks the merge
