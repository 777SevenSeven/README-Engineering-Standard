# Keyword Intelligence & Competitive SEO — Reference

Load for the competitive-analysis phase of `/discoverability-review`. This module turns keyword research into market intelligence — not just a list of terms.

## 1. Keyword discovery

Identify: primary, secondary, long-tail, technical, **problem-oriented** ("F12 not working", "inspect element blocked") and alternative keywords.

Research via: search engines, GitHub, marketplaces, extension directories/aggregators, autocomplete suggestions, trends, available volume estimates.

> **Distinguish category labels from actual user queries.** "Developer Tools" is a store *category* with ~28k extensions — it is not necessarily the query users type. Category ≠ keyword.

Never fabricate search volume or claim frequency without evidence.

## 2. Competitive keyword analysis

For each candidate keyword investigate:

- Number of competing repos/extensions/products ranking for it
- Top competitors and their positions
- Their stars/forks/subscribers/installations/ratings where public
- How competitors use the term in titles, descriptions, READMEs, Topics, store metadata
- Whether competitors actually solve the **same problem**
- Whether the market is saturated or has underserved intents

## 3. Opportunity assessment — four dimensions

| Dimension | Question |
|---|---|
| **Demand** | How many people appear to search this? Volume, trends, indirect signals |
| **Competition** | How many extensions/repos compete? How strong are they? |
| **Relevance** | How closely does the keyword describe the actual solution? |
| **Intent** | Would someone searching it benefit from this project? |
| **Discoverability potential** | Realistic chances to appear in relevant searches |

Produce a comparative ranking: recommended / secondary / experimental / unsuitable — with justification for each.

## 4. Marketplace intelligence

For extensions (`manifest.json` present): official stores (Chrome, Edge, Firefox) **plus specialized directories/aggregators** (e.g. extension analytics/listing sites). Aggregators reveal which keywords they associate with your product and whether those terms surface in external search — treat them as both discovery channel and competitive data source.

## 5. Cross-platform keyword transfer

Evaluate each keyword independently per platform — do NOT assume transfer:

| Platform | What to check |
|---|---|
| Chrome Web Store | Ranking, competition, installs, listing terms |
| Edge Add-ons | Search terms field (7), competitors, position |
| Firefox Add-ons | Categories, tags, similar extensions |
| Google Search | External pages mentioning the product, related queries |
| GitHub | `in:name`, `in:description`, `in:topics`, `in:readme` results |
| Extension directories | Categories, tags, descriptions, backlinks |

## 6. Evidence and limitations

- Cite sources; record collection dates.
- Separate observed data / estimates / hypotheses.
- GitHub stars ≠ actual users; store installs ≠ GitHub stars.
- Not every extension in a broad category is a direct competitor — filter by actual problem solved.
- No keyword stuffing, no irrelevant popular terms, respect each platform's policies.
- Recommendations based on evidence, not popularity alone.

## 7. Example pattern — problem-oriented keywords

Broad category terms attract category browsers; **problem queries** attract users with the exact pain:

| Keyword type | Example | Intent |
|---|---|---|
| Category | `developer tools` | Browsing a huge category |
| Capability | `enable developer tools` | Wants the feature restored |
| Task | `inspect element` | Doing a specific job |
| Problem | `f12 not working`, `inspect element blocked` | Has the exact pain the product solves |

Problem-oriented keywords typically have less competition and higher intent-match — evaluate them explicitly.
