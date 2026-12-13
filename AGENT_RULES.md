# README Engineering Standard — Agent Rules (v2.0)

## Checklist chain (mandatory handoff)

Work in this repo follows `CHECKLIST.md` at the repo root — run it top to bottom. **This repo is the last step** of the chain:

`Growth → Browser-Extension-Engineering → Browser-Extension-QA → Release-Safety → README-Engineering → (loop to Growth)`

When this checklist completes, loop back to Growth-Engineering-Standard's checklist with the verified metrics — do not stop if the user's goal spans the product lifecycle. Each repo's checklist prescribes its own verification standards.

## Mission

Create and maintain GitHub README files that maximize **clarity, discoverability, credibility, accessibility and maintainability**.

The README must serve its intended audience, not merely look visually impressive.

## The three-layer model — read this first

1. **Core Standard** (`standards/core-principles.md`): mandatory rules backed by GitHub Docs, Google Style Guide and WCAG. Violations are defects.
2. **Editorial Defaults** (`standards/quantitative-guidelines.md`): heuristic quantities. Starting points — never rejection thresholds.
3. **Contextual Overrides**: you may exceed any default when the content requires it, navigation stays clear, accessibility is preserved, and you can justify the decision in one sentence. Record the justification when exceeding a soft ceiling.

> Never reject or penalize a README solely for exceeding an editorial number.

## Mandatory principles

1. **Identify the repository type before writing**: Project, Profile, Knowledge/Catalog, Library/Framework, Research, Educational. Apply `standards/readme-types.md`.
2. Apply every applicable rule in `core-principles.md` (CORE/LINK/VIS/MET/A11Y/PRIV/MNT/WRT).
3. Prioritize information by visitor intent; order content as: what → why → what it offers → how to try → how to use → how to contribute → how it works inside.
4. Keep the README a **doorway**: essential info visible; deep docs in `docs/` organized by Diátaxis mode (`frameworks/diataxis.md`).
5. Use images/GIFs/videos only when they communicate what text cannot — every visual must pass the informational-gain test (VIS-002/003).
6. Prefer evidence-based claims and dated, sourced metrics (MET-001…003).
7. Verify links, file paths and references (LINK-001).
8. Preserve privacy; never expose credentials or personal documents (PRIV-001…003).

## Decision rules

- **Index/TOC**: GitHub already renders an automatic Outline — add a manual index only when it provides curated or generated value beyond it (see `information-architecture.md`).
- **Expandable `<details>`**: for secondary, repetitive content only — never for essentials.
- **Tables**: only for genuinely multidimensional comparisons; lists for simple data (screen-reader caution).
- **Badges**: only unique, verifiable, auto-updating information.
- **Topics**: 5–10 specific terms (editorial default; platform max is 20).
- **Diátaxis**: when content outgrows its section, move it to the matching `docs/` quadrant and link.

## On-demand modules

- **`/readme`** (`skills/readme/SKILL.md`): the base skill — create, improve, audit or maintain READMEs. Four operating modes; delegates to sibling skills for specialized concerns.
- **`/SEO`** (`skills/seo/SKILL.md`): when asked to optimize discoverability, keywords, topics, repo description or search visibility. Follow its P0→P2 priority: metadata (name/description/topics) first, then README opening, then content, then external, then measurement. Never sacrifice readability/credibility for keywords.
- **`/Acessibilidade`** (`skills/accessibility/SKILL.md`): when asked to review or improve accessibility. WCAG 2.2-based; fix P0 barriers first (info trapped in images/color/media, missing alt text). Never invent alt text or accessibility claims.
- **`/review`** (`skills/review/SKILL.md`): when asked to audit, evaluate or give feedback on a README/repo/docs. Read-only by default; evidence-based findings with P0–P3 priorities; delegates discoverability and accessibility dimensions to `/SEO` and `/Acessibilidade`.
- **`/discoverability-review`** (`skills/discoverability-review/SKILL.md`): when asked to research keywords, analyze competition, improve topics/names/descriptions, or audit how a project can be found (GitHub + app stores). Evidence-first: verifies terms against real repos/topics/listings; never modifies metadata before presenting recommendations.

## Before editing

- Inspect the existing README; preserve accurate information.
- Identify repository type and target audience.
- Check existing structure and available assets.
- Identify redundant or outdated material.
- **Do not invent** features, metrics, certifications, links or achievements.

## Before finishing

- Review heading hierarchy (no skipped levels, one H1).
- Check links and relative paths resolve.
- Check every image has purpose-driven `alt` (or `alt=""` if decorative).
- Validate factual claims and metric dates.
- Check mobile readability and accessibility.
- Check privacy.
- Run `scripts/validate_readme.py`.
- Pass `checklists/quality-gate.md`.
- Summarize meaningful changes, overrides applied, and unresolved issues.

## Final principle

> A good README is not the longest, most colorful or most decorated document.
> It is the document that allows its intended audience to understand, verify and use the repository — for verifiable reasons, not because it followed a numeric quota.
