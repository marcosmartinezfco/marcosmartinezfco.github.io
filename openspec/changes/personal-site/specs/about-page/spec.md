## ADDED Requirements

### Requirement: Home page with real content
The home page SHALL say in a few lines who I am and what the site is, and show real content: the
latest published lessons and posts. It SHALL NOT use generic filler (stock slogans, placeholder
feature cards, decorative gradients).

#### Scenario: First visit
- **WHEN** a visitor opens `/`
- **THEN** they see a short introduction and links to recent lessons and posts, each opening real
  content

### Requirement: About and CV page
`/about/` SHALL hold a short bio, experience and skills, and links to GitHub and LinkedIn. The CV
content SHALL live in one data file in `site/` so it is edited in one place. The page SHALL print
cleanly to A4 as a CV.

#### Scenario: Print as CV
- **WHEN** a visitor prints `/about/`
- **THEN** navigation and decoration are hidden and the CV fits A4 pages cleanly

### Requirement: No personal contact data exposed to scrapers
The site SHALL NOT publish a phone number or a plain-text email address.

#### Scenario: Page source
- **WHEN** the built HTML is searched for an email address or phone number
- **THEN** none is found

### Requirement: Shared navigation
Every page SHALL share one header with the site name linking Home, then About, Courses and Writing
in that order, and one footer with the LinkedIn and GitHub links.

#### Scenario: Any page
- **WHEN** a visitor is on any page
- **THEN** they can reach About, Courses and Writing in one click
