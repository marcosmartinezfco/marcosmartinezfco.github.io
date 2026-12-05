## ADDED Requirements

### Requirement: Look that matches the lesson videos
The site SHALL share the visual language of the Manim lesson videos: a dark background, white and
grey text, yellow as the signature accent, and green and red only for meaning (right/wrong,
gain/loss). Long-form text (notes, About) SHALL stay calm and readable within that palette.

#### Scenario: Video on a lesson page
- **WHEN** a lesson video plays inside its page
- **THEN** the page around it uses the same background family and accent colours, so the video
  does not look pasted in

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
Colours, font families, font sizes, spacing, radii, shadows and motion timings SHALL be defined once
as design tokens (CSS custom properties) in `site/src/styles/tokens.css`, matching `DESIGN.md`.
Components and pages SHALL use only tokens.

#### Scenario: Raw colour in a component
- **WHEN** a style outside `tokens.css` uses a literal colour (hex, rgb, hsl or named)
- **THEN** the style lint check fails and names the file and line

#### Scenario: New value needed
- **WHEN** a page needs a value that no token provides
- **THEN** the token is added to `tokens.css` and `DESIGN.md` in the same pull request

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
