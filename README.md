# h-asadkhanipour.github.io

Source of my personal site: https://h-asadkhanipour.github.io

Plain HTML, CSS and a little JavaScript. No build step. Edit `index.html` and push to `main`.

## Repo list

`repos.json` holds my public, non-fork repos (excluding this site), most recently pushed first. It is generated locally with the GitHub CLI and committed. To refresh it, run `./scripts/update-repos.sh`, then commit `repos.json`. `repos.js` renders it on the page.

## Tasks

- [x] `scripts/update-repos.sh` generates `repos.json` with `gh`
- [x] `repos.js` renders the repo list (name, description, language, last updated), English and Persian
- [x] Run `./scripts/update-repos.sh` (repos.json generated)
- [x] Add the repo section (`<section id="github">`, container `#repos`) and `repos.js` to `index.html`
- [x] Create `fa/index.html` (RTL, `lang="fa"`), same content in Persian, with the repo section
- [x] Add a language link on `index.html` (to `/fa/`) and on `fa/index.html` (to `/`)
- [x] Add `hreflang` alternate links in both pages
- [x] Commit and push `index.html`, `fa/index.html`, `repos.js`, `repos.json`, `scripts/update-repos.sh` (commit 92b3379); both pages are live, with the language links and the `#github` section present
- [ ] In a browser, check that the repo list renders on https://h-asadkhanipour.github.io and https://h-asadkhanipour.github.io/fa/ (the list is filled in by JavaScript, so a plain page fetch only shows the fallback link "See my repositories on GitHub")
- [ ] Note: `fa/index.html` has its own copy of the CSS; keep it in sync with `index.html` when styles change
- [ ] Add the X account (https://x.com/HAsadkhanipour) next to the Instagram links in `index.html` and `fa/index.html`, then commit, push and check both pages live

## Decisions

- Persian version: separate page `fa/index.html`, with a language link on each page
- Repo updates: `repos.json` generated with `gh` CLI, no browser API calls
- Repo section: list of public repos (name, description, language, last updated), most recently pushed first, forks excluded
- X account: handle @HAsadkhanipour, link placed wherever the Instagram link appears (hero links and footer), on both pages
