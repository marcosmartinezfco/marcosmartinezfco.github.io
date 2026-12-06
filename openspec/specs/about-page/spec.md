# about-page Specification

## Purpose
The home page, the shared navigation, and keeping personal contact data away from scrapers.
## Requirements
### Requirement: Home page with real content
The home page SHALL show my name, a short introduction (a London-based systematic trader who writes
about markets, maths and code and builds courses), links to LinkedIn and GitHub, the drift band
figure, and an index of the latest six items across posts and courses (one row per course, not per lesson), newest first, with
a link to `/all/`. `/all/` SHALL list every published item in the same index. It SHALL NOT use
generic filler (stock slogans, placeholder feature cards, decorative gradients), and there is no
separate About page.

#### Scenario: First visit
- **WHEN** a visitor opens `/`
- **THEN** they see my name, the introduction, LinkedIn and GitHub links and the six latest items,
  each opening real content

#### Scenario: More than six items
- **WHEN** more than six items are published
- **THEN** the home index shows the latest six and `/all/` shows every one

### Requirement: No personal contact data exposed to scrapers
The site SHALL NOT publish a phone number or a plain-text email address.

#### Scenario: Page source
- **WHEN** the built HTML is searched for an email address or phone number
- **THEN** none is found

### Requirement: Shared navigation
Every page SHALL share one header with the initials MMF linking Home, then Courses and Writing in
that order, each with a one-key shortcut (C and W), and one footer line with the copyright and the
LinkedIn and GitHub links.

#### Scenario: Any page
- **WHEN** a visitor is on any page
- **THEN** they can reach Home, Courses and Writing in one click or one key press
