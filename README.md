# Nobel Economics — Static Research Library

A complete, GitHub Pages–ready website built from the cleaned Nobel Economics Markdown library. The site contains **35 Nobel year chapters**, **309 concept articles**, **nine topic directories**, and **601 bibliography records**. Content stays in `content/`; the builder produces ordinary static pages in `dist/`.

## Quick start

1. Install **Python 3.10+**.
2. In this folder, install dependencies: `python -m pip install -r requirements.txt`.
3. Run `python scripts/build.py`.
4. Preview the site with `python -m http.server 8000 --directory dist` and open <http://localhost:8000/>.
5. Validate with `python scripts/check_site.py`.

> Don't open `dist/index.html` directly using the `file://` protocol: browsers block search-index fetching from local files. Use the local HTTP server above or GitHub Pages.

## Deploy to GitHub Pages

1. Create a new GitHub repository, such as `nobel-economics` (project site), or `yourusername.github.io` (account site).
2. Upload or commit **all project source files** from this ZIP, including `.github/workflows/deploy.yml`, `scripts/`, `templates/`, `assets/`, `content/`, and `requirements.txt`. You can include `dist/`, but the workflow rebuilds it automatically.
3. In the repository, go to **Settings → Pages → Build and deployment → Source: GitHub Actions**.
4. Ensure the default branch is called `main` and push the project. The included workflow builds, checks, and publishes the static site.
5. Visit the GitHub Pages URL shown under the workflow deployment or Pages settings.

The workflow automatically calculates whether the repository is a project site (`/repo-name/`) or account site (`/`). All generated internal links and search index URLs use the correct base path.

For a manual project-site build, run:

```bash
python scripts/build.py --base /nobel-economics/
python scripts/check_site.py
```

If your repository has a different name, substitute that name in `--base`.

## Navigation and features

- Homepage with search, discovery paths, featured Nobel chapters, and topic directory
- Chronological Nobel year browser, with 35 detailed year pages
- A–Z concept directory, local keyword and topic filters, and 309 concept pages
- Nine topic routes spanning concepts and related prize chapters
- Full-text search of articles and titles, including 601 bibliography entries; search with `/` or `Cmd/Ctrl+K`
- Long-form reader layout, desktop table of contents, mobile reading outline, reading progress, and copy-link action
- Responsive layout and accessible keyboard navigation
- MathJax SVG math typesetting bundled in `assets/vendor/mathjax/` (no network required); original TeX remains in Markdown
- No database, analytics, visitor tracking, user accounts, or application backend

## Project structure

```text
content/              Canonical Markdown chapters/concepts and year/source catalogs
assets/               CSS, tiny JavaScript UI, favicon
scripts/build.py      Markdown → HTML and searchable catalog
scripts/check_site.py Link, anchor, and inventory checks
templates/            Editable page designs (Jinja2)
dist/                 Prebuilt static site (also regenerated for GitHub Pages)
.github/workflows/    Automated GitHub Pages deployment
```

## Content updates

Edit a Markdown file in `content/concepts/` or `content/chapters/`, or edit the year catalog/bibliography CSV under `content/catalog/`. Rebuild, rerun `scripts/check_site.py`, then commit changes. The website uses normal clean URLs, e.g., `/concepts/adverse-selection/` and `/years/2024/`.

The site outputs HTML; it does not rewrite the original Markdown files. Topics are pragmatic navigational classifications, not scholarly assessments.

## Editorial note

These are educational manuscripts, not independently peer-reviewed scholarship. Some numerical examples are instructional constructions rather than original empirical estimates. Users should consult primary research sources when making academic claims.

## Technical note

The first implementation uses a small Python-based **static-site builder**, not Astro. For a fixed, Markdown-first GitHub Pages site, this reduces build dependencies while keeping all pages fully static. Templates, CSS, URL routing, search, and Markdown content are separated so an Astro migration would remain possible without rewriting the research content.

## Equation rendering (fixed in v1.1)

Article mathematics in `\(...\)`, `\[...\]`, `$...$`, and `$$...$$` is rendered using a **locally bundled MathJax SVG engine**. No CDN connection is needed for equations. The original version checked for KaTeX before its deferred scripts loaded; that prevented math from rendering. This version removes that race.

To see the fix, replace your old project files with the new archive and **rebuild `dist/`**. A hard refresh may be needed to clear cached JavaScript.

After building, preview via `python -m http.server 8000 --directory dist` and open `/years/2026/` to check display math such as `\boxed{E_t(c_{t+1})=c_t}` and inline algebra.
