---
name: accessibility
description: Audit and improve accessibility of GitHub READMEs, Markdown documentation, images, links, tables, badges and multimedia. Use when creating or reviewing Markdown content, when asked to check alt text, heading structure, color contrast, emoji usage, or when the user invokes /Acessibilidade or /ACCESSIBILITY. Based on WCAG 2.2 principles; does not replace rendered-page auditing.
---

# Accessibility

Make repository documentation and its visual content understandable and usable by people with different abilities, assistive technologies, and ways of interacting with information — without sacrificing accuracy, readability, or the author's message.

## Scope

Apply to: GitHub READMEs and profile READMEs, Markdown docs/guides, repo descriptions, images/screenshots/diagrams/charts/GIFs, tables, lists, headings, links, badges, code examples, embedded or linked multimedia, and repository accessibility statements.

Do **not** treat a Markdown review as a complete accessibility audit of the rendered site, app, or product.

## Standards and authority

Primary reference: **WCAG 2.2** (W3C). Organize findings around Perceivable, Operable, Understandable, Robust.

Classify every finding as:
- **Standard requirement** — directly supported by WCAG
- **Editorial recommendation** — improves accessibility, not a WCAG requirement
- **Context-dependent** — depends on content, platform, or rendering

Never claim WCAG conformance from a Markdown source review alone.

## Workflow

### 1. Inspect

Before editing: identify document type, audience, language, purpose. Inspect the full Markdown source and available visual assets. Note the platform's Markdown rendering limits. Preserve existing structure and project terminology.

If an image cannot be inspected, **do not invent its alt text** — flag it for human review.

### 2. Audit

Review these areas:

| Area | What to inspect |
|---|---|
| Structure | Heading hierarchy, sections, lists, organization |
| Language | Clarity, terminology, sentence complexity |
| Links | Descriptive labels, understandable destinations |
| Images | Alt text, equivalent textual information |
| Tables | Headers, complexity, reading order |
| Color | Contrast, color-only meaning |
| Badges | Meaning, alt text, redundancy |
| Emoji | Overuse, meaning carried only by symbols |
| Multimedia | Captions, transcripts, text alternatives |
| Code | Copyability, output explanations |

### 3. Prioritize

| Level | Meaning |
|---|---|
| Critical | Essential info/functionality inaccessible or has no alternative |
| High | Significant barrier to comprehension, navigation, interpretation |
| Medium | Meaningful usability/accessibility improvement needed |
| Low | Minor editorial or consistency improvement |

Do not assign WCAG conformance levels unless evidence supports them.

### 4. Improve

Apply the smallest effective correction. Priority order:

1. Make essential information available as text
2. Provide meaningful alternatives for informative visuals
3. Improve semantic organization and navigation
4. Make links and tables understandable
5. Improve readability, reduce cognitive load
6. Refine decorative elements without removing useful information

Preserve technical meaning — never remove meaningful content merely to simplify.

### 5. Validate

After editing: re-read the full document, check Markdown syntax and relative links, verify image descriptions match actual images, confirm tables/headings communicate structure, check rendered contrast when colors are verifiable, verify multimedia alternatives. Identify anything needing manual or assistive-technology testing.

**Do not report a test as passed if it was not performed.**

## Operational rules (summary)

- **Headings**: real Markdown headings, logical hierarchy, descriptive; no universal section/depth caps.
- **Language**: direct sentences, explain jargon, consistent names, no unexplained acronyms.
- **Links**: descriptive labels; avoid `click here`; destination understandable from text or context.
- **Images**: informative → purpose-driven alt (include important screenshot text); complex → alt + nearby explanation; decorative → `alt=""` or removal. Never invent descriptions.
- **Tables**: structured data only, meaningful headers, simple; replace complex tables with headings+lists when clearer.
- **Color**: never color-only meaning; WCAG AA contrast 4.5:1 normal / 3:1 large — only claim when rendered colors were inspected.
- **Badges/emoji**: useful info only, no redundancy; emoji never sole meaning carrier.
- **GIFs/video/audio**: no essential info only via animation; captions/transcripts where required; no flashing content.
- **Code**: fenced blocks with language ID, copyable, explain non-obvious output.

## Reporting format

Present findings as: **Priority · Location · Finding · Recommended correction**. Separate confirmed issues, recommendations, and items needing manual verification.

## Never

- Claim WCAG certification or full accessibility from a README-only review
- Invent screen-reader/AT testing results or image descriptions
- Present editorial conventions as mandatory WCAG requirements

## References (load on demand)

- `references/markdown-accessibility.md` — Markdown/GitHub-specific rules
- `references/wcag-quick-reference.md` — WCAG 2.2 criteria quick map
- `references/review-examples.md` — before/after finding examples
- `checklists/accessibility-gate.md` — pre-publish checklist (repo-level)
- `research/accessibility-sources.md` — official sources

## Final principle

Accessibility is not a badge or a declaration — it is the continuous practice of removing barriers to understanding, navigation, and use.
