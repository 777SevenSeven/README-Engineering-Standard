# SEO Discoverability — Detailed Standard

Reference for the `/SEO` skill. Core principle: **metadata first, README second** — GitHub's default search covers name/description/topics; README content requires `in:readme`.

## 1. Repository name (P0)

- Descriptive, recognizable, memorable.
- Communicate the real subject; avoid generic names (`project`, `python`) and unknown abbreviations.
- Do NOT accumulate keywords artificially or rename established repos just for keywords.
- Keep name, description and content consistent.

## 2. About description (P0)

Formula: `[main subject] + [purpose] + [contents/functionality] + [differentiator]`

- Lead with the object users would search for.
- Explain what visitors will find.
- Real differentiator only — no marketing exaggeration, no keyword sequences, no repeating the repo name.
- Prefer English when the audience is international.
- Description ≠ slogan: it explains *content*, it doesn't just express identity.

## 3. GitHub Topics (P0)

- Hard limits: **20 topics**, **50 chars each**, lowercase + numbers + hyphens (GitHub Docs).
- Editorial default: 5–10, only terms that truthfully describe content.
- Classify across five groups: **core subject · technology · purpose · domain · ecosystem/community**.

| Group | Example (security-learning repo) |
|---|---|
| Core subject | `cybersecurity` |
| Technology | `python` |
| Purpose | `learning-resources`, `writeups` |
| Domain | `web-security`, `penetration-testing` |
| Community | `tryhackme`, `ctf` |

Avoid: duplicates/near-synonyms, ultra-generic tags, incidental technologies, popularity-bait topics. Topics are classifiers, not hashtags.

## 4. Keyword research (P0)

Before writing, discover how people actually search:

- **Primary keyword** (one) — the main subject phrase
- **Secondary keywords** — related concepts
- **Technical keywords** — domain terminology
- **Intent keywords** — what the user wants (`learn`, `practice`, `guide`)
- **Long-tail** — specific phrases

Research sources: GitHub Search & Topics, Google Search, Google Trends, Keyword Planner, relevant communities. **Search volume ≠ relevance** — a low-volume term can attract exactly the right audience.

## 5. README optimization (P0/P1)

| Location | Priority | Guidance |
|---|---|---|
| H1 | High | Project + subject |
| Opening paragraph | Very high | What it offers, in searchable language |
| H2 headings | High | Descriptive, specific — never generic ("More Info", "Useful Things") or keyword-only |
| Body text | High | Natural keyword distribution |
| Anchor text | Medium | Descriptive — never "click here" |
| Image alt text | Medium | Contextual descriptions |
| Code/examples | Contextual | Real technology names |

Opening structure:

```markdown
# Project Name — clear subject signal

A [what it is] of [subject], [what it offers], [differentiator].

## About
...
```

## 6. External search engines (P1)

**You do NOT control** on github.com-hosted pages: HTML `<title>`, meta description, canonical, robots directives, Open Graph tags. GitHub manages those.

**You DO control**: repo name, About description, topics, README content (H1, headings, text, links, alt), Social Preview image (repo settings).

- Do NOT add HTML meta keywords to Markdown expecting ranking benefits — Google ignores the keywords meta tag.
- Google may assemble titles/snippets from page content — clear headings and openings help.
- Social Preview: recognizable name, short value proposition, legible at thumbnail size, consistent identity. It optimizes *sharing appearance*, not ranking.

## 7. Authority & off-GitHub discovery (P1)

- Articles/tutorials mentioning the project
- Participation in relevant communities
- Release announcements
- Contributions to related projects
- Demos and documentation
- Organic references from other repos
- Keep info updated

Never: buy links, create artificial pages, trade references for ranking.

## 8. Measurement (P2)

GitHub Insights provides: views, unique visitors, referring sites (retention-limited). Complement with stars, forks, clones, issues, contributions.

> Stars/forks/clones are **engagement signals, not SEO ranking factors**. Track them as discovery indicators, not search metrics.

## 9. Anti-patterns — prohibited

| Practice | Why |
|---|---|
| Keyword stuffing | Artificial; violates spam policies |
| Irrelevant Topics | Misclassification |
| Generic description | Communicates nothing |
| Overlong repo name | Hurts identification |
| Artificial links | No value, spam signal |
| Hidden keyword text | Manipulation |
| Context-free keyword repetition | Hurts readability |
| Copied content | No originality |
| Invented metrics | Credibility damage |
| Images carrying essential info | Reduced comprehension |

## 10. Myths debunked

| Myth | Reality |
|---|---|
| More keywords = better | Artificial repetition hurts |
| Bigger README = better | No magic word count |
| Keywords in URL path rank well | Minimal isolated effect (Google) |
| Meta keywords help | Ignored by Google |
| More links = more authority | Relevance and context matter |
| 20 Topics > 8 Topics | Max allowed ≠ ideal count |
| Badges improve ranking | No official basis |
