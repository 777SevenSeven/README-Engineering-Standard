# Framework: GitHub Markdown & README Platform Facts

Verified behaviors of github.com that affect README decisions. Source: GitHub Docs (see `research/sources.md`).

## Rendering facts

- **Automatic Outline**: GitHub renders a table of contents from Markdown headings on the right side of READMEs. A manual TOC duplicating headings adds little.
- **500 KiB truncation**: README content above ~500 KiB is truncated in the rendered view — keep the entry point lean.
- **Relative paths**: images and links support relative paths (`docs/assets/x.png`) — prefer them over absolute GitHub URLs.
- **HTML allowed**: `<details>`, `<summary>`, `<kbd>`, `<picture>` etc. work in READMEs.
- **Anchor links**: headings get auto-generated anchors (GitHub slugifies: lowercase, spaces → hyphens, punctuation removed).

## Metadata facts

- **Topics**: max 20 per repo, ≤50 chars each, lowercase + hyphens + numbers. Public even on private repos.
- **README discovery**: GitHub picks `README.md` (or localized variants) automatically; it renders on the repo home page.
- **Profile READMEs**: a special case — `username/username` repo README is the profile page. Different audience and goals (see `standards/readme-types.md`).

## Implications for the standard

1. Don't manually duplicate the auto-Outline — manual indexes must add curated/generated value.
2. Treat the README as a doorway, not the manual (500 KiB limit enforces this anyway).
3. Use relative paths for all local assets — they survive repo renames/transfers.
4. Topics are metadata, not content — configure them separately from the README.
