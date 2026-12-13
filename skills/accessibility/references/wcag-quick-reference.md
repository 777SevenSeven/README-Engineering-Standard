# WCAG 2.2 Quick Reference — README/Markdown Context

Load when auditing or when a finding needs a criterion citation. Full spec: https://www.w3.org/TR/wcag/

## Four principles

- **Perceivable** — info presentable in ways users can perceive
- **Operable** — functionality usable through available inputs
- **Understandable** — info and operation are clear
- **Robust** — works across browsers and assistive technologies

## Success criteria most relevant to Markdown docs

| Criterion | Level | README/Markdown application |
|---|---|---|
| 1.1.1 Non-text Content | A | Informative images need purpose-driven alt; decorative → `alt=""` |
| 1.2.2 Captions (prerecorded) | A | Videos with speech need captions |
| 1.2.3 Audio Description / 1.2.5 Audio Desc (AA) | A/AA | Complex visuals may need text explanation nearby |
| 1.3.1 Info and Relationships | A | Heading/list/table structure must reflect real relationships |
| 1.3.2 Meaningful Sequence | A | Reading order must make sense (DOM order = visual order on GitHub) |
| 1.4.1 Use of Color | A | No color-only meaning (badges, highlights, charts) |
| 1.4.3 Contrast (Minimum) | AA | Text ≥4.5:1, large ≥3:1 — verify rendered colors |
| 1.4.5 Images of Text | AA | Don't put essential text inside images |
| 1.4.10 Reflow | AA | Usable at 320px — avoid wide tables/large images without fallback |
| 1.4.11 Non-text Contrast | AA | UI components/graphics ≥3:1 where needed |
| 2.1.1 Keyboard | A | GitHub renders links/headings natively — mostly satisfied; avoid custom interactive hacks |
| 2.3.1 Three Flashes | A | No flashing GIFs/content |
| 2.4.4 Link Purpose | A | Link text understandable out of context |
| 2.5.3 Label in Name | A | Accessible name contains visible label (mainly app UI) |
| 3.1.1 Language of Page | A | GitHub sets `lang`; write clearly regardless |
| 3.2.4 Consistent Identification | AA | Same features named consistently across docs |

## Levels

- **A** — minimum baseline
- **AA** — standard legal/industry target (what "accessible" usually means)
- **AAA** — enhanced; not required, apply selectively

## Honest limits

WCAG evaluates rendered web content. A Markdown source review can identify *risks and likely barriers* but cannot confirm conformance — rendered output, third-party badges, themes and GitHub's own chrome all affect the final result. Report findings as issues/recommendations needing verification, never as conformance claims.
