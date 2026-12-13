# Badges and Topics

## Badges

Badges must communicate something **unique, verifiable and current** — not repeat the same fact in different formats.

### Recommended categories

Build · Tests · Coverage · License · Version · Release · Deployment · Package · Documentation · Language/Technology

### Rules (revised in v2.0)

- Evaluate badges by **unique information**, auto-update capability and relevance — there is no verified universal count.
- 3–5 header badges is a reasonable default; ~7 is a soft ceiling that should trigger review, not rejection.
- Never duplicate the same indicator (e.g. license badge + license section badge).
- No outdated numbers, no unverifiable certifications, no popularity-as-quality signals.
- Prefer badges that update automatically (CI, package registries).
- Third-party badges must have verifiable origins.

```markdown
# Project Name

[![Build](...)](...) [![Tests](...)](...) [![License](...)](...) [![Version](...)](...)
```

## GitHub Topics

Repository topics are **discovery metadata**, separate from README content.

**Verified platform rules (GitHub Docs):**

- Maximum **20 topics** per repository
- Maximum **50 characters** each
- Lowercase letters, numbers and hyphens only
- Topic names are always public, even on private repos

**Editorial default:** 5–10 specific, relevant terms. Avoid synonyms stuffing and generic terms (`cool`, `best`, `awesome`).

Good: `product-management software-engineering open-source python automation`

## Internal tags

Classifications written inside the README (`Python`, `Web Security`, `Beginner`). Default 3–8 per cataloged item.
