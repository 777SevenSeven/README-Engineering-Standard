# Accessibility

Accessibility is a **core requirement** (Layer 1), grounded in WCAG 2.2 — not an optional finishing touch.

## Rules mapped to WCAG

| Rule | WCAG criterion |
|---|---|
| Images need alternative text conveying their purpose; decorative images use `alt=""` | 1.1.1 Non-text Content |
| No information conveyed by color alone | 1.4.1 Use of Color |
| Content reflows on small screens; simple tables | 1.4.10 Reflow |
| Video/audio needs captions, transcripts or text alternatives | 1.2.x Time-based Media |
| No flashes or intense visual changes (esp. GIFs) | 2.3.1 Three Flashes |
| Comprehensible link names out of context | 2.4.4 Link Purpose |
| Avoid images of text for important content | 1.4.5 Images of Text |

## Writing for scanning

- Hierarchical headings, never skipped levels
- Short paragraphs, one idea each
- Descriptive headings (not "Overview" when "Architecture" is meant)
- Sentence case preferred; avoid all-caps paragraphs
- Tables only when they genuinely help — they can be hard for screen readers; prefer lists for simple data (see `content-formatting.md`)

## Alt text guidance

```markdown
<!-- Bad: filename as alt, or empty on informative image -->
![image](dashboard.png)

<!-- Good: describes purpose in context -->
![Project dashboard showing monthly active users](docs/assets/dashboard.png)

<!-- Good: decorative image, intentionally empty -->
![](docs/assets/divider.png)
```

## Media

- GIFs: provide textual context; avoid seizure-risk flashes
- Videos: prefer external link with descriptive thumbnail; provide captions/transcript or summary when the content matters
- Diagrams: prefer Mermaid (renders as accessible SVG) over raster images when feasible
