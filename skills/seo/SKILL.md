# /SEO — GitHub Repository SEO & Discoverability

> Invoke with: `/SEO` or "apply README Engineering Standard — SEO module"

## Mission

Optimize GitHub repositories for **internal GitHub discoverability**, **external search-engine visibility** and **qualified visitor engagement**.

SEO must improve the ability of the intended audience to find and understand a repository. **Never sacrifice accuracy, readability or credibility for keyword placement.**

## Priority hierarchy

| Priority | Surface | Why |
|---|---|---|
| **P0** | Repository metadata — name, About description, Topics | Participates in GitHub's *default* repository search |
| **P0** | README opening — H1, first paragraph, value proposition | First thing humans and crawlers read |
| **P1** | Content — keyword research, headings, terminology, links, alt text | Relevance signals for `in:readme` search and Google |
| **P1** | External discoverability — references, community, Social Preview | Off-platform authority and share appearance |
| **P2** | Measurement — traffic, visitors, referring sites | Verify the work actually helped |

> **Key technical distinction:** GitHub's default repo search covers name, description and topics. README content requires the explicit `in:readme` qualifier. This is why metadata comes first.

## Detailed reference

- `standards/seo-discoverability.md` — full rules for name, description, topics, keywords, README optimization, external SEO, anti-patterns, measurement
- `checklists/seo-quality-gate.md` — 22-point pre-flight checklist
- `research/seo-sources.md` — official sources
- `research/seo-confirmed-practices.md` — what evidence supports
- `research/seo-myths.md` — debunked SEO claims

## Agent execution workflow

1. Inspect repository contents and identify its actual purpose.
2. Research the target audience and community terminology (GitHub Search, Topics, Google Trends).
3. Evaluate repository name — descriptive and recognizable, not keyword-stuffed.
4. Rewrite the About description using: `[subject] + [purpose] + [contents] + [differentiator]`.
5. Recommend GitHub Topics (5–10 relevant; hard limits: 20 topics, 50 chars, lowercase+hyphens).
6. Review README H1 and opening paragraph — subject + value proposition up front.
7. Optimize headings, anchor text, alt text and keyword distribution — naturally.
8. Review Social Preview image (repository settings, not Markdown).
9. Validate accuracy; run anti-pattern and quality-gate checks.
10. Report changes made and remaining opportunities.

## Prohibited practices

Keyword stuffing · irrelevant Topics · artificial link building · hidden keyword text · invented metrics · misleading descriptions · SEO-only headings · copied documentation · guaranteed-ranking claims.

## Final principle

> Optimize for discoverability without compromising usefulness.
> The objective is not to appear in every possible search — it is to make the **right** repository appear for the **right** audience and accurately communicate its value.
