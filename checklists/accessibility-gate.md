# /Acessibilidade Quality Gate

## Fix priorities

| Priority | Problem |
|---|---|
| **P0** | Essential info available only via image, color or media |
| **P0** | Informative images without alternative text |
| **P1** | Confusing heading hierarchy |
| **P1** | Links without context or description |
| **P1** | Hard-to-interpret tables |
| **P2** | Excessively complex language |
| **P2** | Overuse of emoji/decorative elements |
| **P2** | Organization and readability improvements |

## Checklist — verify before publishing

- [ ] 1. Headings have a logical hierarchy (no skips, no fake headings)
- [ ] 2. Paragraphs are readable; language appropriate to audience
- [ ] 3. Lists use native Markdown syntax
- [ ] 4. Tables have meaningful headers and hold real data
- [ ] 5. Links have descriptive labels meaningful out of context
- [ ] 6. Informative images have meaningful alt text
- [ ] 7. Complex diagrams/charts have textual explanations nearby
- [ ] 8. Color is never the only information channel
- [ ] 9. Badges/indicators understandable without color perception; contrast adequate
- [ ] 10. Emoji used sparingly, never sole meaning carriers
- [ ] 11. Multimedia has captions/transcripts/text alternatives
- [ ] 12. Code examples understandable without syntax highlighting
- [ ] 13. Accessibility claims are evidence-backed (no untested assertions)

Score: __ / 13

## Output format for reviews

For each issue found, report:

1. **Location** (file + section)
2. **Barrier** — who is affected and how
3. **Priority** (P0/P1/P2)
4. **Fix** — concrete suggestion
5. **Validation needed?** — flag items requiring human confirmation (e.g. unverifiable alt text)
