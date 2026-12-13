# Framework: Documentation Accessibility

> For the full agent module see `skills/accessibility/SKILL.md` (`/Acessibilidade`) and `standards/markdown-accessibility.md`.

Sources: WCAG 2.2 (w3.org/TR/wcag), Google Developer Documentation Style Guide — Accessibility.

## Why it is Layer 1

Accessibility is not a polish step. WCAG criteria are testable requirements; a README that fails them has a defect, not a style difference.

## Criteria most relevant to READMEs

| Criterion | Level | What it means for a README |
|---|---|---|
| 1.1.1 Non-text Content | A | Every informative image needs purpose-driven alt; decorative → `alt=""` |
| 1.2.x Time-based Media | A/AA | Videos need captions/transcripts or text alternatives |
| 1.3.1 Info and Relationships | A | Heading hierarchy must reflect structure (don't skip levels) |
| 1.4.1 Use of Color | A | Never convey meaning by color alone (badges, charts, highlights) |
| 1.4.5 Images of Text | AA | Don't put essential text inside images |
| 1.4.10 Reflow | AA | Content usable at 320px width — avoid wide tables/images without fallback |
| 2.3.1 Three Flashes | A | No flashing content (GIFs especially) |
| 2.4.4 Link Purpose | A | Link text understandable out of context |
| 3.1.1 Language of Page | A | Declare language (`<html lang>` is GitHub's job; just write clearly) |

## Practical checklist for agents

- [ ] Heading levels never skip
- [ ] Every informative image has purpose-driven alt; decorative has `alt=""`
- [ ] No essential info exists only inside an image
- [ ] Tables kept simple; lists preferred for simple data
- [ ] GIFs have textual context and no seizure-risk flashes
- [ ] Videos have captions/transcript/summary or link to accessible host
- [ ] Link names are descriptive standalone
- [ ] No color-only signals (e.g. red/green badges without labels)

## Beyond compliance

Accessibility also improves SEO, mobile reading, copy-paste, and screen-reader navigation — it is a quality signal, not charity.
