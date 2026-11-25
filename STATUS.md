# STATUS

GitHub Basics for Authors — Asdale Dynamics, LLC
Status: complete (committed locally, not pushed)

## What was built

A beginner manual and static HTML site for authors publishing books on GitHub.

**Repository layout**
- `README.md` — project intro; credits Dylan Asdale and Asdale Dynamics, LLC
- `LICENSE` — MIT License, copyright line exactly
  `Copyright (c) 2026 Asdale Dynamics, LLC`
- `docs/` — beginner manual in plain English:
  - `index.md` — overview and what you will learn
  - `01-create-a-repo.md` — creating a GitHub repository step by step
  - `02-upload-a-book.md` — uploading a manuscript from the browser
  - `03-versions.md` — commits, tags, and releases
  - `04-publish-a-free-site.md` — publishing a free site with GitHub Pages
  - `checklist.md` — printable step-by-step checklist
- `site/` — static HTML site (no build step, no frameworks):
  - `index.html` — home page with guide overview
  - `create-repo.html`, `upload-book.html`, `versions.html`,
    `publish-site.html` — the four guide steps
  - `checklist.html` — printable checklist with `@media print` styles
    (nav/buttons hidden, checkboxes shown)
  - `style.css` — shared styles
- `tools/verify_site.py` — HTML validity and internal-link checker

**No** `.github/workflows` files were added. No secrets, API keys, or
personal data in any file. Nothing was pushed; no remote repo was created.

## How to run it

The site is static HTML. Open any `site/*.html` file directly in a browser,
or serve the folder locally:

```bash
python3 -m http.server 8000 --directory site
# then visit http://localhost:8000
```

Print the checklist from `site/checklist.html` (Ctrl/Cmd + P) — headers,
buttons, and navigation are hidden for printing.

Markdown sources live under `docs/` and can be read in any text editor or
rendered on GitHub.

## Verification results

- `markdownlint-cli` on `README.md` and all `docs/**/*.md`: **pass**
  (exit 0, no rules triggered)
- `tools/verify_site.py` (HTML structure + internal links): **pass**
  — all 6 HTML files parse cleanly; every internal link resolves
- Local static open: pages render with navigation and print styles intact

No test framework is used; the site is plain HTML/CSS/JS with no build step.

## Known gaps

- No automated spellcheck or prose linting in this repo.
- Guide steps describe GitHub's web UI as of late 2026; if GitHub changes its
  UI, button names or menu paths may drift.
- Releases/tags are demonstrated through GitHub's web interface; no command-line
  git workflow is included (intentionally beginner-friendly).
- The example `href="releases"` link in `site/publish-site.html` is code meant
  to be copied into the author's own repo, not a link within this site.
