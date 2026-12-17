# Visual Guidelines

> **The most important rule: every visual element must justify its informational gain.** (VIS-002/003)

Research finding (v2.0): images can *hurt* documentation. An image of text is worse than Markdown; a repeated screenshot adds noise; a GIF that only decorates wastes reader attention. Justify each image by what it communicates that text cannot.

## Where to place each element

| Element | Position | Function | Rule |
|---|---|---|---|
| Banner / Hero | Below title and badges | Establish identity | Never so large it pushes key info below the fold; must add information, not just decoration |
| Screenshots | Overview, Features, or relevant section | Prove functionality visually | One per relevant context; never duplicate |
| Demonstration GIF | Right after the explanation of the feature shown | Show interaction/flow | Short, optimized; textual context required alongside (VIS-006) |
| Charts | Metrics, Results, Progress sections | Show evolution/distribution | Include source, period, methodology |
| Videos | Demo, Tutorials, Usage | In-depth demonstration | Clickable thumbnail → external video; captions/transcript when applicable (VIS-005) |

## What deserves an image

- Architecture/flow diagrams that are hard to express in text (prefer Mermaid when possible — it is text-first and accessible)
- Screenshots proving a UI works
- Charts showing data trends
- GIFs showing interaction that static images cannot

## What does NOT deserve an image

- Text that could be Markdown (VIS-004)
- Decorative banners with no information
- Repeated screenshots of the same feature
- GIFs duplicating a screenshot or a written instruction
- Images containing the only copy of important information (VIS-002)

## Chart type guidance

**Golden rule: a chart must answer a question a table or KPI cannot answer as well.** If the table already communicates it, skip the chart.

### Chart tiers

| Tier | Chart types | Use for |
|---|---|---|
| **S** | Radar, Bar, Line, Stacked Bar | Distribution across categories; comparisons; trends over time; composition |
| **A** | Donut, Heatmap, Treemap, Funnel | Proportions; activity/frequency; file/module distribution; process stages |
| **B** | Scatter, Box Plot, Sankey, Network | Correlations; statistical spread; flows; relationships — only when the project genuinely needs them |
| **C — avoid** | 3D charts, gauge charts, pies with many slices, decorative charts | Hard to read, wastes space, or carries no quantitative meaning |

### Information tiers (what deserves README space)

| Tier | Information | Examples |
|---|---|---|
| **S** | Measurable results, progress, applied skills, verifiable evidence | Problems solved, rankings, certifications, demos |
| **A** | Distribution, history, technical complexity, comparisons | Category/difficulty/language breakdowns, Big-O, before/after |
| **B** | Operational/secondary info | File counts, experimental tech — only with context |
| **C — avoid** | Vanity metrics, context-free numbers, redundancy | Raw LOC, stars, commits treated as quality; three charts of the same metric |

Commits, stars and lines of code are not inherently bad — the problem is presenting them as quality indicators without context.

### Visual density targets (editorial defaults, not limits)

- **6–10** headline indicators (KPIs, achievements)
- **2–4** charts, each answering a *different* question
- **3–6** independent data dimensions (language, difficulty, category, time…)
- **1–3** detailed tables (inventories, comparisons, docs)

Indicators ≠ dimensions ≠ charts: you can have 10 KPIs and 2 charts. Distinguish them — a KPI is a number, a dimension is an axis of analysis, a chart is a visual encoding of a dimension.

### Chart-type specifics

- **Radar / spider chart** — best for *multidimensional distribution* across 3+ categories (e.g. progress per category, skill profile). Rules:
  - Plot **percentages/completion**, not absolute counts — the shape shows balance, the table below carries the absolute numbers.
  - Static SVG (no JS), light card background or transparent, thin grid rings (e.g. 20–100%), translucent fill, legible axis labels with values.
  - Keep the data table adjacent — the chart complements, never replaces, precise figures.
  - Regenerate from the same data source as the statistics so the visual never drifts from the numbers.
  - Avoid when categories < 3 (a bar/table is clearer) or when one axis dominates so completely that the shape degenerates into a sliver — in that case a simple bar chart communicates better.
- **Bar chart** — best for comparing a single metric across a few items.
- **Line chart** — best for trends over time; always label the period.

## Quantity

Defaults (not limits): 1 banner when needed, 1 screenshot, 1 GIF when interaction matters, 2–4 charts (each answering a different question — see chart tiers above), ≤2 video thumbnails. Small projects: 1–2 elements. Textual catalogs: zero may be best. See `quantitative-guidelines.md` and the contextual-override rule.

## Quality rules

- Descriptive `alt` conveying the image's purpose; `alt=""` only for purely decorative images (VIS-001)
- Adequate resolution, consistent aspect ratio, compressed files
- No personal/internal data visible (PRIV-003)
- No third-party images without authorization/attribution
- No temporary-hosted assets — store in `docs/assets/`
- Avoid GIFs with flashes or intense visual changes (VIS-006)

## Examples

```markdown
![Dashboard showing monthly active users and retention](docs/assets/dashboard.png)
```

```markdown
<!-- Decorative divider: empty alt is correct -->
![ ](docs/assets/divider.png)
```

```markdown
[![Project demo](docs/assets/demo-thumbnail.png)](https://example.com/video)
```
