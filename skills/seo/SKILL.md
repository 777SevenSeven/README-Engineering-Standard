---
name: seo
description: Optimize GitHub repositories for discoverability — repository name, About description, GitHub Topics, README opening, keywords, headings, links, alt text, Social Preview and traffic measurement. Use when asked to improve search visibility, SEO, discoverability, keywords, topics, or repo description, or when the user invokes /SEO. Based on GitHub Docs and Google Search Central; never sacrifices readability or credibility for keywords.
---

# SEO — GitHub Repository Discoverability

Optimize GitHub repositories for internal GitHub discoverability, external search-engine visibility and qualified visitor engagement — for the *right* audience, accurately.

## Priority hierarchy

| Priority | Surface | Why |
|---|---|---|
| **P0** | Repository metadata — name, About description, Topics | In GitHub's *default* repo search |
| **P0** | README opening — H1, first paragraph, value proposition | First thing humans and crawlers read |
| **P1** | Content — keyword research, headings, terminology, links, alt text | `in:readme` search + Google relevance |
| **P1** | External — references, community participation, Social Preview | Off-platform authority and share appearance |
| **P2** | Measurement — traffic, visitors, referring sites | Verify it helped |

> **Key technical fact:** GitHub's default repository search covers name, description and topics. README content requires the explicit `in:readme` qualifier — which is why metadata comes first.

## Workflow

1. **Inspect** — repo contents, actual purpose, existing name/description/topics, README opening.
2. **Research** — target audience and community terminology via GitHub Search, github.com/topics, Google Trends. Volume ≠ relevance.
3. **Metadata (P0)** — evaluate name (descriptive, not keyword-stuffed); rewrite About description as `[subject] + [purpose] + [contents] + [differentiator]`; recommend 5–10 Topics across subject/technology/purpose/domain/ecosystem (hard limits: 20 topics, 50 chars, lowercase+hyphens).
4. **README opening (P0)** — descriptive H1 with subject; opening paragraph states what it offers in searchable language.
5. **Content (P1)** — distribute one primary + secondary keywords naturally; specific descriptive headings (never generic or keyword-only); descriptive anchor text; contextual alt text; keep essentials as text.
6. **External (P1)** — Social Preview (repo settings: recognizable name, legible thumbnail, consistent identity); legitimate references/community participation.
7. **Validate** — run `checklists/seo-quality-gate.md` (22 checks); confirm no spam practices.
8. **Report** — changes made + remaining opportunities + baseline metrics for future comparison.

## You do NOT control on github.com pages

HTML `<title>`, meta description, canonical URL, robots directives, Open Graph tags — GitHub manages these. Never add HTML meta tags to Markdown expecting ranking effects; Google ignores the keywords meta tag.

## Prohibited

Keyword stuffing · irrelevant Topics · artificial link building · hidden keyword text · invented metrics · misleading descriptions · SEO-only headings · copied documentation · guaranteed-ranking claims · renaming established repos just for keywords.

## Reporting

Summarize: metadata changes, README changes, topics recommended, remaining opportunities, baseline traffic snapshot (views/unique visitors/referring sites via Insights).

## References (load on demand)

- `references/discoverability.md` — full rules: name, description formula, topic groups, keyword categories, README optimization table, external SEO boundaries, anti-patterns, myths
- `checklists/seo-quality-gate.md` — 22-point pre-flight checklist
- `research/seo-sources.md` — official sources
- `research/seo-confirmed-practices.md` / `research/seo-myths.md` — evidence and debunked claims

## Final principle

Optimize for discoverability without compromising usefulness. The goal is not to appear in every search — it is to make the right repository appear for the right audience and accurately communicate its value.
