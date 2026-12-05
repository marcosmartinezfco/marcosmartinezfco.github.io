## ADDED Requirements

### Requirement: Home page with real content
The home page SHALL say in a few lines who I am and what the site is, and show real content: the
latest published lessons and posts. It SHALL NOT use generic filler (stock slogans, placeholder
feature cards, decorative gradients).

#### Scenario: First visit
- **WHEN** a visitor opens `/`
- **THEN** they see a short introduction and links to recent lessons and posts, each opening real
  content

### Requirement: Light About page
`/about/` SHALL be short: a few paragraphs on who I am, why I am building this site and what I am
learning now, with links to LinkedIn and GitHub. It SHALL NOT hold a CV, an employment history or
placeholder sections; LinkedIn is where the career details live.

#### Scenario: Visitor wants my career details
- **WHEN** a visitor on `/about/` wants my experience
- **THEN** a LinkedIn link takes them there in one click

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
