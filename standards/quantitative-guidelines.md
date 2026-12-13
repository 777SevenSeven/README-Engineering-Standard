# Quantitative Guidelines — Editorial Defaults

**Layer 2 of the standard — adjustable recommendations, NOT verified rules.**

> **Critical distinction (added in v2.0 after research):** no official source establishes universal numeric limits for README length, section count, image count, link count or badge count. The numbers below are **heuristics for moderation**, useful as starting points. Agents must not reject an excellent README for exceeding them.

## Defaults table

| Element | Min | Starting point | Soft ceiling |
|---|---|---|---|
| Main sections (H2) | 4 | 6–9 | ~12 |
| Subsections | 0 | 3–8 | ~15 |
| GitHub Topics | 3 | 5–10 | 20 (GitHub hard max) |
| External links | 2 | 5–12 | ~20 |
| Static images | 0 | 1–2 | ~4 |
| GIFs | 0 | 1 | ~2 |
| Video thumbnails | 0 | 1 | ~2 |
| Charts | 0 | 1–2 | ~2 |
| Header badges | 0 | 3–5 | ~7 |
| Tables | 0 | 1–3 | ~5 |
| Heading levels used | 2 | 2–3 | as needed |

## How to interpret

- **Min 0** = the element should exist only when it adds value. Never add content just to reach a minimum.
- **Starting point** = a reasonable default for a conventional README.
- **Soft ceiling** = a signal to *review*, not a rejection threshold.

## Layer 3 — Contextual overrides

An agent may exceed any default when **all** of these hold:

1. The content genuinely requires it.
2. Navigation remains clear (consider TOC/index).
3. Accessibility is preserved.
4. The decision can be justified in one sentence.

A catalog README with 50 links is fine. A research README with 14 sections is fine. An image-heavy tutorial may need 6 visuals. The question is never "is the number too high?" but "does each element earn its place?" (see `core-principles.md` VIS-002/003).

## Verified platform limits (the only hard numbers)

These come from official documentation, not editorial preference:

| Constraint | Value | Source |
|---|---|---|
| GitHub Topics per repo | max 20, ≤50 chars each, lowercase + hyphens | GitHub Docs |
| README rendering truncation | content above ~500 KiB is truncated | GitHub Docs |
| GitHub auto-generates an Outline (TOC) from headings | always on | GitHub Docs |

## GitHub Topics vs internal tags

- **GitHub Topics**: discovery metadata, separate from README content. 5–10 specific terms is a good default; hard max is 20.
- **Internal tags**: classifications inside the README (`Python`, `Web Security`). 3–8 per cataloged item is a reasonable default.
