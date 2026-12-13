# Markdown Accessibility — Detailed Standard

Reference for the `/Acessibilidade` skill. Scope: README files, Markdown docs, repo metadata, images, diagrams, multimedia on GitHub.

## Headings

- One `#` for the document title; `##` sections; `###` subsections.
- Never skip levels without structural reason.
- Never simulate headings with bold text or enlarged characters.
- Headings must describe the section content.

## Paragraphs and language

- Concise paragraphs, direct language, one idea each.
- Explain uncommon technical terms.
- Consistent terminology; don't rely on visual formatting alone for meaning.
- Content should be understandable to the target audience's reading level.

## Lists

- Native Markdown markers (`-`, `*`, `+`, `1.`) — never emoji as list markers.
- Logical ordering; avoid excessive nesting.

## Tables

- For structured data/comparisons only — never page layout.
- Meaningful column headers; prefer few columns.
- No complex/nested tables; when a table gets hard, use headings + lists.

## Links

- Descriptive text that makes sense **out of context**.
- Never `click here`, `here`, `this`, `read more`.
- No multiple identical labels → different destinations.
- Explain the destination when not obvious; never use a raw URL as the only description of an important resource.

```markdown
<!-- Bad -->
[Click here](docs/installation.md)

<!-- Good -->
[Installation guide](docs/installation.md)
```

## Images and alt text

- Meaningful alt for informative images: describe **purpose and relevant information**, not decorative detail.
- Never use filenames or generic labels (`image`, `screenshot`) as alt.
- Screenshots: identify the interface/state shown.
- Diagrams/charts: communicate the important relationship or result.
- Complex visuals: add a longer textual explanation near the image — alt alone may not suffice.
- Decorative images: empty `alt=""` so assistive tech skips them.
- **Never invent descriptions.** If the visual can't be inspected, flag the alt for human review.

```markdown
<!-- Bad -->
![image](assets/dashboard.png)

<!-- Good -->
![Dashboard showing monthly repository traffic and unique visitors](assets/dashboard.png)
```

## Color, badges, visual indicators

- Essential info never by color alone — pair with text, symbols, labels.
- WCAG 2.2 AA contrast (rendered content): normal text ≥4.5:1, large text ≥3:1.
- Avoid low-contrast badge text; status indicators understandable without color perception.

## Emoji and symbols

- Sparing use; never the sole carrier of meaning.
- No long emoji sequences; no emoji as list markers.
- Removing emoji must not make instructions ambiguous.

## GIFs, video, audio

- Captions for videos with speech/meaningful audio; transcripts for audio when appropriate.
- Textual explanation of key multimedia content.
- Never rely on animation alone for a process; no flashing/rapid changes.
- Essential instructions never available *only* through video/audio.

## Code and technical examples

- Fenced blocks with language identifier.
- Explain non-obvious examples; don't communicate key differences via highlighting alone.
- Examples must be copyable; describe relevant output when a screenshot replaces text.

## Repository accessibility page — `ACCESSIBILITY.md`

GitHub natively recognizes `ACCESSIBILITY.md` in the repo root, `.github/` or `docs/` — it creates an **Accessibility tab** and an About-section link. For projects where accessibility is relevant, maintain one with:

- Accessibility commitment and priorities
- Supported environments/assistive technologies — **only when verified**
- Known barriers and limitations
- Testing approach
- How to report an accessibility problem
- Contribution expectations
- Maintenance contact

> Never claim support for a technology or feature that hasn't been tested.

## Review checklist

See `checklists/accessibility-gate.md`.
