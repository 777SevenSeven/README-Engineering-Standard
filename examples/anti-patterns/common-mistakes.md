# Common Anti-Patterns

Recurring README mistakes and how to fix them.

## 1. The Wall of Text

**Symptom:** one giant section, no hierarchy, everything at the same level.
**Fix:** split into H2 sections following the visitor journey; add a TOC if 7+ sections.

## 2. Decoration Gallery

**Symptom:** 6+ images/GIFs, most decorative or duplicating each other.
**Fix:** keep 1 banner + 1 screenshot + at most 1–2 functional visuals. Every visual must justify its space.

## 3. Metric Bragging

**Symptom:** big numbers with no date, source or context ("10,000+ solutions!").
**Fix:** table with value + unit + date + source. Prefer evidence of applied knowledge over raw counts.

## 4. Link Farm

**Symptom:** 30+ links, many duplicated or broken, "click here" anchors.
**Fix:** classify links by priority, deduplicate, use descriptive anchor text, group references.

## 5. Badge Spam

**Symptom:** 10+ badges including follower counts, random shields, outdated versions.
**Fix:** 3–5 verifiable badges max; prefer auto-updating CI/package badges.

## 6. Hidden Essentials

**Symptom:** installation steps or critical info inside `<details>` or external docs.
**Fix:** essentials stay visible; `<details>` only for secondary, repetitive content.

## 7. The Résumé Profile

**Symptom:** profile README listing every job and skill with no evidence.
**Fix:** featured projects + dated metrics + links to verifiable work.

## 8. Personal Data Leak

**Symptom:** real emails, certificate PDFs, internal URLs, tokens in screenshots.
**Fix:** metadata + public links instead of personal documents; review all screenshots; rotate any exposed secret.

## 9. Dead Indices

**Symptom:** manually maintained TOC/catalog index out of sync with content.
**Fix:** generate the index from structured data; validate in CI.

## 10. Invented Credibility

**Symptom:** features, metrics or certifications that don't exist or can't be verified.
**Fix:** only document what exists; qualify estimates; link sources.
