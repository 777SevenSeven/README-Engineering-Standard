---
name: seo
description: Improve discoverability and presentation of GitHub repositories and technical documentation for the right audience. Optimizes repository name, About description, GitHub Topics, README content, keywords, search intent, external search visibility, social previews and traffic measurement. Use when asked about SEO, search visibility, discoverability, keywords, topics, repo description, or when the user invokes /SEO. Based on GitHub Docs and Google Search Central; never sacrifices readability, accuracy or credibility for keywords.
---

# SEO

## Mission

Improve the discoverability and presentation of software projects, repositories, and technical documentation.

Help the right audience find a project, understand its purpose, and decide whether it is relevant. Prioritize relevance, usefulness, accuracy, and discoverability over keyword volume or artificial optimization.

## Scope

Apply this Skill when working with:

- GitHub repository names, About descriptions, and Topics
- README files and profile READMEs
- Project documentation and landing pages
- Search keywords and search intent
- External search engine visibility
- Social sharing previews
- Links, images, titles, and descriptions
- Repository discoverability and performance analysis

## SEO dimensions — always distinguish these three

### 1. GitHub discoverability

Optimize the metadata and content used by GitHub's repository discovery mechanisms. Prioritize: repository name → description → Topics → README content and relevance → community discovery and project references.

> **Important distinction:** GitHub's default repository search considers name, description, and Topics. README content is searched via the `in:readme` qualifier. Do not assume optimizing README text has the same effect as optimizing repository metadata in default GitHub search.

### 2. External search engines

Improve the likelihood that external search engines understand and discover public project pages: clear titles, useful original content, relevant headings, natural keywords, descriptive links, image descriptions, content quality and freshness — within indexing limitations.

Always distinguish:
- Metadata directly editable by the repository owner
- Page elements rendered/controlled by GitHub
- Search-engine-generated titles and snippets
- Signals that cannot be reliably controlled

Never promise indexing, ranking, or a particular search result appearance.

### 3. Click-through and conversion

Help visitors understand the project *before* opening it: name clarity, About description, README opening, social preview, value proposition, demonstrations/evidence, clear next steps. A project that attracts irrelevant clicks is not well optimized.

## Workflow

### 1. Understand the project

Before optimizing, identify: what it actually does, intended audience, primary use case, differentiator, maturity/status, technologies and domain, and the searches through which the audience might discover it.

Do not infer features, users, integrations, performance, or results unsupported by evidence.

### 2. Research search intent

Classify terms:

| Type | Purpose |
|---|---|
| Primary keyword | Main subject of the project |
| Secondary keywords | Closely related concepts |
| Technical keywords | Languages, frameworks, tools, protocols |
| Intent keywords | What the audience wants to accomplish |
| Long-tail keywords | Specific, descriptive queries |

Prioritize relevance to the actual project. Sources: GitHub search, GitHub Topics, Google Search/Trends/Keyword Planner, search suggestions, community discussions. When external research is requested, verify current information — never invent volume or competition metrics.

### 3. Optimize repository name

Should be: descriptive, relevant to the primary concept, easy to understand, distinctive when possible, consistent with the actual project. Prefer meaningful words over arbitrary abbreviations.

Avoid: keyword stuffing, repeated synonyms, unnecessary punctuation, misleading technology names, unsupported claims.

Do not rename solely to insert keywords — consider existing links, users, docs and identity first.

### 4. Optimize the About description

Formula: `[project type] + [main subject] + [main functionality/purpose] + [relevant differentiator]`

Be specific, natural, describe actual functionality. No generic promotion, no keyword repetition, no invented results. No arbitrary universal character limit — prefer concise clarity.

### 5. Optimize GitHub Topics

Hard limits: **20 topics max, 50 chars each, lowercase + numbers + hyphens**. Use only topics that accurately represent the repo, across: core subject, main technology, project purpose, domain, community/ecosystem.

Do not add unrelated popular topics for traffic. The platform maximum is not a recommendation to use all 20.

### 6. Optimize the README

- **Title**: descriptive H1 identifying project/subject; no keyword repetition.
- **Opening paragraph**: answers what it is, what it offers, who it's for, why it matters — primary subject included naturally.
- **Headings**: descriptive, logically organized, relevant terminology where natural; avoid generic headings.
- **Main content**: real functionality, useful examples, technologies, original information, key info in text not images alone.
- **Links**: descriptive anchors, relevant docs, trustworthy sources; no artificial exchanges.
- **Images**: near related content, meaningful filenames/alt, textual context for key visuals; no images added just for volume.

### 7. Optimize external search presentation

On GitHub-hosted pages:
- Inspect what the owner can actually edit; distinguish owner-editable metadata from GitHub-controlled HTML.
- Do not assume README headings control Google's title link, or that About description is a Google meta description.
- Social preview ≠ ranking signal.
- Verify actual search results when available.

For independent websites (different rules): HTML title, meta descriptions, canonical URLs, indexing directives, sitemaps, structured data, internal linking, performance, mobile usability. Do not apply website-specific instructions where the platform exposes no such controls.

### 8. Optimize images and social previews

High-quality representative visuals near related text, meaningful alt, no redundant elements. Social preview must accurately represent the project — it improves presentation/sharing; do not claim direct ranking benefit without evidence.

### 9. Avoid harmful optimization — never

Keyword stuffing · irrelevant Topics · artificial backlinks · copied content for queries · invented statistics/popularity · misleading titles/descriptions · hidden keywords · promised rankings · treating stars/forks/clones as proven Google ranking factors.

Do not optimize for search engines at the expense of the audience.

### 10. Measure results

| Dimension | Indicators |
|---|---|
| GitHub visibility | Views, unique visitors |
| Discovery | Traffic sources, referral domains |
| Engagement | Stars, forks, issues, contributions |
| Usage | Clones, downloads, releases |
| External SEO | Impressions, clicks, queries, CTR, indexed pages |

Interpret in context: views ≠ unique people; clones ≠ active users; stars don't prove ranking gains; traffic ≠ audience relevance. Compare periods consistently; document method.

## Execution output

When auditing, deliver: project understanding → primary/secondary keywords → name assessment → description recommendation → recommended Topics → README findings → external search considerations → prioritized corrections → measurement recommendations.

Priority levels:
- **P0**: incorrect/missing essential metadata; misleading identity
- **P1**: important discoverability and README improvements
- **P2**: content enrichment, contextual links, visual presentation
- **P3**: measurement refinements and experimentation

Separate confirmed findings from hypotheses and recommendations. When modifying, preserve identity, technical accuracy, useful links and working functionality.

## References (load on demand)

- `references/github-discoverability.md` — GitHub Search mechanics, name/description/topics rules, README optimization
- `references/search-engine-optimization.md` — external search boundaries, what GitHub controls vs owner controls
- `references/keyword-research.md` — intent research process and validation
- `checklists/seo-quality-gate.md` — 22-point checklist
- `research/seo-sources.md`, `seo-confirmed-practices.md`, `seo-myths.md` — evidence trail

## Final principle

SEO is not the repetition of keywords. It is the alignment between what a project genuinely offers, what its audience searches for, and how clearly that project communicates its value.
