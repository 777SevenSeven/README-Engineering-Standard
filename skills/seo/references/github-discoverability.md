# GitHub Discoverability — Reference

Rules for GitHub's native discovery mechanisms. Load when optimizing name, description, topics or README for GitHub Search.

## How GitHub repository search works

Default search (no qualifier) covers: **name, description, Topics**.

| Qualifier | Searches |
|---|---|
| `in:name` | Repository name |
| `in:description` | About description |
| `in:topics` | Topics |
| `in:readme` | README content |

Example: `python automation in:name`, `tryhackme in:readme`.

> Metadata and README content are different search surfaces — optimize both, but know which lever affects default search.

## Repository name

- Descriptive, recognizable, memorable; communicates the real subject.
- Meaningful words over arbitrary abbreviations; consistent with actual content.
- Avoid: keyword stuffing, synonym repetition, unnecessary punctuation, misleading tech names, unsupported claims.
- Never rename an established repo solely for keywords — weigh existing links, users, docs, identity.
- Names help internal GitHub search and human scanning; isolated keywords in the URL path have minimal Google ranking effect.

## About description

Formula: `[project type] + [main subject] + [main functionality/purpose] + [relevant differentiator]`

- Lead with what users would search for.
- Specific, natural language; describe actual contents.
- Real differentiator only — no exaggeration, no keyword sequences, no repeating the repo name.
- English when the audience is international.
- Description explains *content*; it is not a slogan.

## GitHub Topics

Hard limits (GitHub Docs): **20 max · 50 chars each · lowercase + numbers + hyphens**. Public even on private repos.

Classify across five groups:

| Group | Example |
|---|---|
| Core subject | `cybersecurity` |
| Technology | `python` |
| Purpose | `learning-resources`, `writeups` |
| Domain | `web-security`, `penetration-testing` |
| Community/ecosystem | `tryhackme`, `ctf` |

Editorial default: 5–10 accurate terms. Avoid: duplicates/near-synonyms, ultra-generic tags, incidental technologies, popularity bait. Topics are classifiers, not hashtags. Max allowed ≠ recommended count.

## README optimization for GitHub search

| Location | Priority | Guidance |
|---|---|---|
| H1 | High | Project + subject |
| Opening paragraph | Very high | What it offers, searchable language |
| H2 headings | High | Descriptive and specific — never generic or keyword-only |
| Body text | High | Natural keyword distribution |
| Anchor text | Medium | Descriptive, never "click here" |
| Image alt text | Medium | Contextual descriptions |
| Code/examples | Contextual | Real technology names |

Structure: `# Name — subject signal` → one-paragraph value proposition → `## About` → sections.

## Off-GitHub authority (legitimate only)

Articles mentioning the project · community participation · release announcements · contributions to related projects · demos/docs · organic references · keeping info updated.

Never: buy links, artificial pages, reference trading.
