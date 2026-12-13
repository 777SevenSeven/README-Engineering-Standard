# Rejected / Corrected Recommendations

Items from earlier drafts that research showed to be wrong or harmful as stated.

| Rejected claim | Why it was wrong | Correction |
|---|---|---|
| "Every README needs a manual index/TOC" | GitHub already renders an automatic Outline from headings; a duplicate manual TOC wastes space | Manual index only when curated/generated value exceeds the auto Outline |
| "Maximum 3 heading levels" | Arbitrary; technical docs legitimately use H4+ | No level cap; only the no-skipped-levels rule remains |
| "Numeric limits are rules" | No source establishes them; agents would reject good READMEs for exceeding them | Two-layer model: Core (verified) vs Editorial Defaults (adjustable) |
| "More badges = more credibility" | Badge spam is noise; unverifiable badges harm trust | Badges judged by unique, verifiable, auto-updating info |
| "Images always improve a README" | Images of text, decorative banners and duplicates degrade docs | Informational-gain test per visual (VIS-002/003/004) |
| "Alt text = any description" | WCAG requires alt to convey the image's *purpose*; decorative images need empty alt | Purpose-driven alt; `alt=""` for decoration |
| "Short README at any cost" | Catalogs, research and profiles legitimately need more content | Optimize info-per-navigation-effort, not line count |
| "Tables for most structured content" | Tables are hard for screen readers; lists often better | Tables only for 3+ dimensional comparisons |
