# h-asadkhanipour.github.io

Source of my personal site: https://h-asadkhanipour.github.io

Plain HTML, CSS and a little JavaScript. No build step. Edit `index.html` and push to `main`.

## Repo list

`repos.json` holds my public, non-fork repos (excluding this site), most recently pushed first. It is generated locally with the GitHub CLI and committed. To refresh it, run `./scripts/update-repos.sh`, then commit `repos.json`. `repos.js` renders it on the page.

## Articles

Article text lives in `articles/<slug>/en.md` and `articles/<slug>/fa.md`. `python3 scripts/build-articles.py` generates the HTML pages (`articles/<slug>/index.html` and `fa/articles/<slug>/index.html`) from them, using `article.css`. Edit the md files, run the script, then commit the md files and the generated HTML. To preview locally, run `python3 -m http.server 8765` by hand in a separate terminal, in the repo root (it keeps running, so it is not part of any command list), and open `http://localhost:8765/articles/ai-era-software/` and `http://localhost:8765/fa/articles/ai-era-software/`. The pages use root-relative paths like `/article.css`, so they must be served from the root, not opened as files. If the port is busy (port 8000 was), use another number.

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

### Article: AI-era software ("wihl")

The article text lives only in this repo, in English and Persian. The dev-path repo reuses it for Instagram snippets, so the text is edited here and nowhere else. The `wihl` project itself is unchanged.

- [x] First drafts written: `articles/ai-era-software/en.md` and `articles/ai-era-software/fa.md` (7 sections, same structure in both languages)
- [ ] Work on branch `wihl-article`. GitHub Pages serves every committed file, so the drafts must not reach `main` before review
- [ ] Review and edit both drafts by hand: keep only what comes from my own experience (voice rule in `personal-branding-plan.md`), my own words, natural Persian wording
- [x] Fact-check, round 1 (2026-12-15), sources found:
  - C++ began as "C with Classes" (work began 1979, renamed C++ in 1983): Stroustrup, A History of C++ 1979-1991, https://chenweixiang.github.io/docs/A_History_of_C++_1979-1991.pdf and the C++ History Collection, https://softwarepreservation.computerhistory.org/c_plus_plus
  - Applets: browsers removed plugin support from 2015, the applet API was deprecated and later marked for removal, and the Java browser plugin was a long-time source of security flaws: https://www.infoq.com/news/2021/03/end-of-applets/ and https://bugs.openjdk.org/browse/JDK-8345525
  - Rust enforces memory safety without a garbage collector (ownership and borrow checker): https://www.wikipedia.org/wiki/Rust_language and https://www.cs.cornell.edu/courses/cs3410/2026sp/notes/rust.html
  - Skills load in three stages (name and description at startup, full SKILL.md when the task matches, extra files and scripts as needed): https://agentskills.io/
  - Personas in system prompts: Zheng et al., EMNLP Findings 2024, https://aclanthology.org/2024.findings-emnlp.888/ (no improvement on factual questions, effect largely random)
- [x] Fixed the drafts after the fact-check (both languages, 2026-12-15), then ran `python3 scripts/build-articles.py`:
  - Applets: change "mainly because of security problems" to "because of security problems and because browsers removed plugin support" (the sources give both reasons)
  - "Act as a senior developer": the study tested factual questions, not code; say "on factual questions" or drop the claim
  - "Java made garbage collection mainstream and was not faster than C++": no source found yet; soften to "its selling points were safety and portability" or find a benchmark source
  - "AI works better with languages that have a lot of public code": no source found yet; keep it as my own observation ("in my experience") or find a source
  - Keep "I think" on the Rust and AI point, because it is an opinion
  - Done: the Java sentence now says its selling points were safety and portability; the applet sentence gives both reasons; the persona sentence cites the 2024 study and says "factual questions"; the public-code sentence says "in my experience"
- [x] Added a Sources section at the end of both articles; `scripts/build-articles.py` now turns `[text](url)` into links
- [ ] In the browser, also open each link in the Sources section of both article pages
- [ ] Keep the AI-assisted footer line in both drafts (`personal-branding-plan.md`, section 8: label AI-assisted work)
- [x] Article pages: `scripts/build-articles.py` (Python standard library only) generates `articles/ai-era-software/index.html` and `fa/articles/ai-era-software/index.html` from the md files, styled by `article.css`
- [x] Added an Articles section and a nav link to `index.html` and `fa/index.html`; the article pages carry `hreflang` alternates and a language link between them
- [ ] Run `python3 scripts/build-articles.py` after every edit of the md files and commit the generated HTML
- [ ] In a browser, check both article pages (layout, RTL, table scrolling on a phone, theme toggle, language link, Persian list numbers) and the Articles section on both index pages
- [ ] Note: `article.css` copies the colour tokens of `index.html`; keep them in sync when the site colours change
- [ ] Note: the article title and teaser text in the Articles section of both index pages are written by hand; update them when the article title changes
- [ ] After review: merge `wihl-article` into `main`, push, and check both article pages live in a browser
- [ ] Dev-path repo: read `social-media/README.md` and `social-media/instagram/posting-guide.md` before writing the snippet files (they are not in this site repo; the file request in the last round found nothing, so paste them in a session that runs in the dev-path repo)
- [ ] Dev-path repo: define the wihl theme (palette, Persian and Latin font) and add `social-media/posts/wihl/` with the Instagram snippets, taken from the article section by section, Persian first, then English
- [ ] Dev-path repo: terminal image generation for the snippets with tools that need no sudo. The earlier try on 2026-12-06 failed (`rsvg-convert` missing, sudo password, headless Firefox hung). Fallback: open the SVG in a browser and take a screenshot
- [ ] Dev-path repo: add a one-line pointer to this article in `personal-branding-plan.md`

## Decisions

- Persian version: separate page `fa/index.html`, with a language link on each page
- Repo updates: `repos.json` generated with `gh` CLI, no browser API calls
- Repo section: list of public repos (name, description, language, last updated), most recently pushed first, forks excluded
- X account: handle @HAsadkhanipour, link placed wherever the Instagram link appears (hero links and footer), on both pages
- Article home (2026-12-14): this site repo is the source of the article text; the dev-path repo reuses it for Instagram snippets; the `wihl` project stays as it is
- Article language (2026-12-14): English and Persian, two files with the same structure
- Article drafts stay on branch `wihl-article` until reviewed, because GitHub Pages serves every committed file (default chosen in this round)
- Terminal image generation (default chosen in this round): try again without sudo, keep the browser screenshot method as the fallback
- Article pages are generated from the md files by `scripts/build-articles.py` and the generated HTML is committed, so the article text exists only in the md files (default chosen in this round)
