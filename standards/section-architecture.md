# Section Architecture

Section order should follow the visitor's journey:

1. Understand what this is.
2. Identify its value.
3. See evidence.
4. Find specific information.
5. Understand how to use or contribute.

## Reference structure

```
01 · Identity        — Title + short description (value proposition, 1–2 sentences)
02 · Visual identity — Badges and relevant indicators
03 · Presentation    — Hero image or screenshot
04 · Context         — About / Overview (problem, audience, goal, solution)
05 · Navigation      — Quick Navigation / Table of Contents
06 · Evidence        — Features / Results / Technical Highlights
07 · Main content    — Documentation / Catalog / Index
08 · Usage           — Installation / Usage
09 · Collaboration   — Contributing / Development
10 · Transparency    — Methodology / Privacy / Limitations
11 · Closing         — License / Acknowledgments / Contact
```

This is a reference structure, not an obligation to use every section.

## Hierarchy rules

- `H1`: exactly one main title, preferably the project name.
- `H2`: main sections.
- `H3`: subdivisions.
- `H4`: exceptionally, only when complexity justifies it.
- Never skip from `H2` directly to `H4`.
- Do not create sections containing a single line that could be merged into another section.

## Example

```markdown
# Project Name

## Overview
## Features
## Technical Highlights
### Architecture
### Technologies
## Installation
## Usage
## Contributing
## License
```

## When to create an index

| Condition | Recommendation |
|---|---|
| Up to 4 short sections | Unnecessary |
| 5–6 sections | Optional |
| 7–9 sections | Recommended |
| 10+ sections | Strongly recommended |
| Long document with many subsections | Recommended regardless of section count |

Other triggers:

- More than 15–20 items in a listing.
- Catalog with different categories.
- Documentation with multiple levels.
- Repository with many pages and directories.

## Index types

| Type | Use case |
|---|---|
| **Quick Navigation** | Links to main sections. Best for conventional READMEs. |
| **Table of Contents** | Hierarchical index with sections and subsections. Best for long docs. |
| **Catalog Index** | Index of items, categories, technologies or knowledge areas. Best for solutions/certificates/projects repos. |
| **Generated Index** | Automatically updated by scripts. Best for constantly growing catalogs. |

> If content changes frequently, prefer a **generated index** with structured data and validation. Never keep two manual indexes that can diverge.
