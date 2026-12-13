# External Search Engine Optimization — Reference

What you control vs what GitHub controls on `github.com/user/repo` pages.

## You DO control (via repo settings + Markdown)

- Repository name
- About description
- GitHub Topics
- README content: H1, headings, body text, links, image alt text
- Social Preview image (repository settings)

## You do NOT control (GitHub manages the page HTML)

- HTML `<title>` tag
- Meta description
- Canonical URL
- Robots directives
- Open Graph / Twitter Card tags

## Implications

- **Never** add HTML meta tags (`keywords`, `description`, etc.) to Markdown expecting ranking effects — they don't reach the page head, and Google ignores the keywords meta tag regardless.
- Do not assume README headings directly control Google's title link — Google assembles titles/snippets from page content (headings, links, text) at its discretion.
- The About description is **not** a Google meta description.
- Social Preview optimizes *sharing appearance* (link unfurls), not ranking.
- Clear H1 + opening paragraph still help: they are prominent content Google may use in snippets.

## What actually helps external discovery

- Descriptive H1 and headings (Google uses them for titles/snippets)
- Original, useful, fresh content
- Descriptive anchor text on links
- Images with descriptive filenames + alt text, placed near related content
- Legitimate external references (articles, community posts, docs sites)
- Consistent project identity across platforms

## For independent project websites (different rules)

When the project has its own site, additional levers exist: HTML title elements, meta descriptions, canonical URLs, indexing directives (`robots`), sitemaps, structured data, internal linking, page performance, mobile usability.

> Do not apply website-specific technical instructions to GitHub-hosted repos — the platform exposes no such controls.

## Sources

- Google Search Essentials / SEO Starter Guide
- Google: influencing title links, writing meta descriptions, supported meta tags, spam policies, link best practices
- See `research/seo-sources.md`
