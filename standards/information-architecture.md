# Information Architecture

## The visitor journey

Section order should follow how a visitor actually reads:

1. **What is this?** — title, one-line description
2. **Why does it exist?** — problem, audience, goal
3. **What does it offer?** — features, evidence
4. **How do I try it?** — demo, quickstart
5. **How do I use it?** — installation, usage
6. **How do I contribute?** — contributing, development
7. **How does it work inside?** — architecture, methodology (can live in `docs/`)

## Reference section structure

```
01 · Identity        — Title + value proposition (1–2 sentences)
02 · Visual identity — Badges and relevant indicators
03 · Presentation    — Hero image or screenshot (when it adds information)
04 · Context         — About / Overview
05 · Navigation      — Index / TOC (only when justified — see below)
06 · Evidence        — Features / Results / Highlights
07 · Main content    — Documentation / Catalog / Index
08 · Usage           — Installation / Usage
09 · Collaboration   — Contributing / Development
10 · Transparency    — Methodology / Privacy / Limitations
11 · Closing         — License / Acknowledgments / Contact
```

Reference structure, not an obligation. Skip what doesn't apply; reorder to match the repository type (`readme-types.md`).

## Heading rules (CORE-001…003)

- One H1. H2 for main sections. H3 for subdivisions. H4 only when complexity demands — there is **no universal 3-level cap**.
- Never skip levels (H2 → H4 is an error).
- No section containing a single line that could merge into another.
- Prefer sentence case for headings (editorial default; respect existing conventions).

## When to create a manual index — revised in v2.0

> For full navigation types, placement, hierarchy and validation rules see `navigation-and-toc.md`.

> **Important:** GitHub already auto-generates an **Outline** (table of contents) from Markdown headings on every rendered README. A manual TOC that merely repeats the headings adds little.

| Situation | Manual index |
|---|---|
| Short README, few sections | No — rely on GitHub Outline |
| README with many subsections but flat headings | Maybe — Outline may not expose depth well |
| Catalog with categories / custom navigation | Yes, if it improves discovery |
| Documentation needing editorial navigation (grouped, annotated links) | Yes |
| Frequently updated catalog | Prefer a **generated** index from structured data |

Triggers that justify a manual index:

- 10+ main sections, or long document with deep nesting
- Catalog with distinct categories needing curated paths
- More than ~15–20 items in a listing
- Repository with many pages/directories where Outline is insufficient

Never keep two manual indexes that can diverge. If content changes often, generate the index (see `maintenance.md`).

## Index types

| Type | Use case |
|---|---|
| **Quick Navigation** | Curated links to key sections — adds value beyond Outline when it groups or annotates |
| **Table of Contents** | Hierarchical; rarely needed since GitHub Outline exists — use only for custom grouping |
| **Catalog Index** | Items/categories/technologies — the main case where manual indexes earn their place |
| **Generated Index** | Auto-updated from data files — required for growing catalogs |
