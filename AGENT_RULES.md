# README Engineering Standard — Agent Rules

## Mission

Create and maintain GitHub README files that maximize **clarity, discoverability, credibility, accessibility and maintainability**.

The README must serve its intended audience, not merely look visually impressive.

## Mandatory principles

1. **Identify the repository type before writing**: Project, Profile, Knowledge/Catalog, Library/Framework, Research, Educational. Apply the corresponding architecture from `standards/readme-types.md`.
2. Prioritize information according to visitor intent.
3. Use concise, descriptive headings.
4. Maintain a clear `H1 → H2 → H3` hierarchy.
5. Avoid unnecessary sections, duplicated information and decorative content.
6. Use images, GIFs and videos only when they communicate something text cannot communicate as effectively.
7. Prefer evidence-based claims and dated metrics.
8. Verify links, file paths, references and external resources.
9. Preserve privacy; never expose credentials or personal documents.

## Quantitative editorial defaults

These are **editorial defaults, not absolute technical restrictions**:

- 6–9 main sections (max 12 under normal circumstances)
- 5–10 GitHub Topics
- 3–8 internal tags per catalog item
- 5–12 useful external links
- 3–5 header badges
- 1–2 images
- 1 demonstration GIF when relevant
- Up to 2 complementary charts
- 1–2 linked video thumbnails
- 2–3 heading levels

**Never add content solely to satisfy a minimum.**

## Decision rules

- Use a table of contents when document complexity justifies it (see `standards/section-architecture.md`).
- Use generated indexes for frequently updated catalogs.
- Use expandable `<details>` sections for secondary, repetitive content.
- Use tables for structured comparisons and metadata.
- Use lists for short, sequential or non-tabular information.
- Place visual evidence next to the feature or claim it supports.
- Place installation instructions before advanced usage.
- Keep methodology and limitations visible.
- Keep detailed documentation in `docs/` rather than overloading `README.md`.

## Visual placement

- **Banner**: after title and badges.
- **Product screenshot**: near overview or features.
- **GIF**: beside the functionality being demonstrated.
- **Charts**: inside metrics/results sections.
- **Video thumbnail**: inside demo/tutorial sections (linked, not embedded).

All visual assets must have descriptive alternative text, appropriate licensing and reasonable file sizes.

## Before editing

- Inspect the existing README.
- Understand the project and its actual contents.
- Identify the target audience.
- Check existing directory structures and available assets.
- Preserve accurate existing information.
- Identify redundant or outdated material.
- **Do not invent** features, metrics, certifications, links or project achievements.

## Before finishing

- Review the document hierarchy.
- Check links and relative paths.
- Check images and visual placement.
- Validate factual claims.
- Check mobile readability.
- Check privacy.
- Run available README validation scripts (`scripts/`).
- Pass `checklists/quality-gate.md`.
- Summarize meaningful changes and unresolved issues.

## Final principle

> A good README is not the longest, most colorful or most decorated document.
> It is the document that allows its intended audience to understand, verify and use the repository with the least unnecessary effort.
