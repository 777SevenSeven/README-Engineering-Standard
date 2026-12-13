# Core Principles

**Layer 1 of the standard — rules backed by official sources and technical requirements.**

These are not preferences. An agent may not waive them; if a README cannot satisfy one, the README has a defect, not an exception.

Each rule has an ID for traceability. Format: `DOM-NNN` where DOM is the domain.

## Semantic structure

| ID | Rule | Basis |
|---|---|---|
| CORE-001 | Exactly one H1 per README — the project/repo name. | Google Style Guide: Headings |
| CORE-002 | Use heading levels semantically (H1 → H2 → H3). Never skip levels. | Google Style Guide: Headings |
| CORE-003 | Headings must be descriptive, not decorative or size-driven. | Google Style Guide: Headings |
| CORE-004 | Organize content by visitor intent and order of use: what it is → why → what it offers → how to try → how to use → how to contribute → how it works. | GitHub Docs: About READMEs |
| CORE-005 | Essential information stays visible. Secondary/verbose content goes to `docs/`, wikis, or expandable sections. | GitHub Docs: About READMEs; Diátaxis |

## Links and references

| ID | Rule | Basis |
|---|---|---|
| LINK-001 | Every link must work (no broken links, including relative paths). | Universal quality requirement |
| LINK-002 | Link text must describe the destination — never "click here". | Google Style Guide: Cross-references |
| LINK-003 | Avoid duplicate destinations across sections. | Google Style Guide: Cross-references |
| LINK-004 | Do not hide essential information behind external links. | Google Style Guide: Cross-references |
| LINK-005 | Each link is a decision for the reader and an exit opportunity — include only relevant links. | Google Style Guide: Cross-references |

## Visual content

| ID | Rule | Basis |
|---|---|---|
| VIS-001 | Every image must have appropriate alternative text conveying its purpose. Purely decorative images use empty `alt=""`. | WCAG 1.1.1 |
| VIS-002 | Never put information that exists *only* inside an image — it must also exist as text. | Google Style Guide; WCAG 1.1.1 |
| VIS-003 | Do not repeat the same image to fill space. | Google Style Guide |
| VIS-004 | Prefer Markdown/text over images of text (screenshots of paragraphs, tables as images). | WCAG 1.4.5; Google Style Guide |
| VIS-005 | Videos need captions/transcripts or text summaries when applicable; prefer clickable thumbnails linking externally over embedded players in READMEs. | WCAG 1.2; Google Style Guide |
| VIS-006 | Avoid GIFs with flashes or intense visual changes; never rely on a GIF alone to explain a feature — provide textual context. | WCAG 2.3.1 (seizure safety); Google Style Guide |

## Evidence and credibility

| ID | Rule | Basis |
|---|---|---|
| MET-001 | Every important metric must have: name, value, unit, reference date, source. | Evidence-based documentation |
| MET-002 | Never present estimates as official numbers or old metrics as current. | Evidence-based documentation |
| MET-003 | Distinguish activity metrics from impact metrics; separate individual from collective results. | Evidence-based documentation |

## Accessibility

| ID | Rule | Basis |
|---|---|---|
| A11Y-001 | Do not rely on color alone to convey information. | WCAG 1.4.1 |
| A11Y-002 | Content must remain understandable when resized/reflowed (simple tables, no fixed-width tricks). | WCAG 1.4.10 |
| A11Y-003 | Link names must be comprehensible out of context. | WCAG 2.4.4 |
| A11Y-004 | Avoid all-caps paragraphs and walls of text; write for scanning. | Google Style Guide |

## Privacy and security

| ID | Rule | Basis |
|---|---|---|
| PRIV-001 | Never publish credentials, tokens, keys or confidential data. | Security baseline |
| PRIV-002 | Do not publish personal documents/data without authorization; prefer public metadata + authorized links. | Privacy by design |
| PRIV-003 | Review screenshots before publishing — they may expose personal or internal data. | Privacy by design |

## Maintenance

| ID | Rule | Basis |
|---|---|---|
| MNT-001 | Dated metrics must be refreshed or clearly marked with their reference date. | Maintenance |
| MNT-002 | Generated indexes must be regenerated when source data changes — never maintain two manual indexes. | Consistency |
| MNT-003 | Remove or archive obsolete content rather than leaving it stale. | Maintenance |

## Writing quality

| ID | Rule | Basis |
|---|---|---|
| WRT-001 | Short paragraphs, one idea each, direct language, consistent vocabulary. | Google Style Guide; GitHub Docs |
| WRT-002 | Important information first (inverted pyramid within each section). | GitHub Docs: About READMEs |
| WRT-003 | Prefer sentence case for headings as an editorial default (respect existing consistent conventions). | Google Style Guide: Headings |
