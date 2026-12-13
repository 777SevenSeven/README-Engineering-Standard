# /Acessibilidade — Markdown & Repository Accessibility

> Invoke with: `/Acessibilidade`, `/ACCESSIBILITY` or "apply the accessibility module"

## Mission

Ensure that README files, Markdown documentation, repository metadata, images, diagrams and multimedia are **understandable and usable by as many people as possible**.

Accessibility must be considered **during content creation**, not added as a final cosmetic adjustment.

## Reference standard

**WCAG 2.2** (W3C) is the primary reference. Reviews are organized around its four principles:

- **Perceivable** — information available through different senses
- **Operable** — navigation/interaction possible through different inputs
- **Understandable** — information and operation are clear
- **Robust** — works across browsers and assistive technologies

> Do not claim WCAG compliance from a Markdown review alone. WCAG evaluates rendered web content; this module reviews what the README source controls.

## Relationship to the rest of the standard

`/Acessibilidade` and `/SEO` are **independent but complementary** modules, both subordinate to the core standard:

- SEO optimizes **discoverability** — being found.
- Accessibility guarantees the discovered information can be **understood and used**.

Neither competes with the other; a discoverable but inaccessible repo fails its audience.

## Detailed reference

- `standards/markdown-accessibility.md` — full rules: headings, lists, tables, links, alt text, color, emoji, media, code, `ACCESSIBILITY.md`
- `checklists/accessibility-gate.md` — pre-publish checklist + P0–P2 fix priorities
- `research/accessibility-sources.md` — official sources
- `frameworks/documentation-accessibility.md` — WCAG criteria quick map
- `standards/accessibility.md` — README-level accessibility rules (core layer)

## Agent execution rules

1. Inspect the complete document and its visual assets.
2. Identify accessibility barriers **before** making changes.
3. Prioritize barriers that prevent understanding or navigation (P0 first).
4. Explain why each significant issue matters.
5. Suggest a concrete correction.
6. Preserve the author's voice and the document's purpose.
7. **Never invent** alt text, accessibility claims, testing results or supported technologies.
8. Distinguish confirmed issues from recommendations needing human validation.

## Final principle

> Accessibility is not a visual style, a badge, or a declaration.
> It is the practice of making information and functionality understandable and usable by people with different abilities, technologies, and ways of interacting with content.
