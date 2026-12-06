# site-platform Specification

## Purpose
How the static site is built, checked and deployed to GitHub Pages.
## Requirements
### Requirement: Static site built with Astro
The website SHALL be an Astro project in `site/` with static output only: every page is a file
built ahead of time, and no server runs at request time. Node and the package manager versions
SHALL be pinned in the repository.

#### Scenario: Local build
- **WHEN** a contributor runs the documented build command
- **THEN** a complete static site is written to `site/dist/`

#### Scenario: No server code
- **WHEN** the site is built
- **THEN** the output contains only static files (HTML, CSS, JS, images, fonts)

### Requirement: Deploy to GitHub Pages
A GitHub Actions workflow SHALL build the site and deploy it to GitHub Pages on every push to
`main`, served at the custom domain `https://marcosmartinezfco.xyz` with HTTPS enforced;
`https://marcosmartinezfco.github.io` redirects there. The Pages source SHALL be "GitHub Actions";
the old "deploy from branch" source and the old resume template are removed.

#### Scenario: Merge to main
- **WHEN** a pull request is merged to `main` and the build passes
- **THEN** the new site is live at `https://marcosmartinezfco.xyz` within the workflow run

#### Scenario: Build fails on main
- **WHEN** the build fails on `main`
- **THEN** nothing is deployed and the previous site stays live

### Requirement: Pull request checks
Every pull request SHALL run these checks in CI, and a failing check SHALL block the merge:
the site builds; `astro check` (types and content schemas) passes; no internal link is broken;
the layout check passes; every changed notebook runs end to end; automated accessibility checks pass on a sample of pages (home, a course,
a lesson, a post, the full index, 404); the design checks of `visual-identity` pass.

#### Scenario: Broken internal link
- **WHEN** a page links to a path that does not exist in the build
- **THEN** the link check fails and names the page and the link

#### Scenario: All checks green
- **WHEN** every check passes
- **THEN** the pull request can be merged

### Requirement: Not-found page
The site SHALL serve a styled 404 page that links back to the home page and the course list.

#### Scenario: Unknown address
- **WHEN** a visitor opens a path that does not exist
- **THEN** they see the 404 page with links home and to the courses
