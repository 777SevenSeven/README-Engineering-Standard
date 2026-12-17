# Content Formatting: Tables, Lists, Expandable Content

| Element | Best use |
|---|---|
| List | Short, sequential, or simple items |
| Table | Comparisons and genuinely multidimensional metadata |
| Checklist | Progress and tasks |
| `<details>` / `<summary>` | Extensive, secondary content |
| Code block | Commands, code, examples |
| Mermaid | Architecture and flows — text-first, accessible |

## Tables — caution (Google Style Guide)

Tables are appropriate for **three or more related pieces of information per item**, but they can be difficult for screen readers and must not be used as page layout.

- Comparisons → table
- Multidimensional metadata → table
- Procedures → numbered list
- Features → list
- Explanations → paragraphs
- Large datasets → separate files with an index, not giant README tables

## Table size thresholds

Row count drives presentation, not just column count:

| Rows | Recommended presentation |
|---|---|
| 1–30 | Table directly in the README — prioritize immediate reading |
| 31–50 | Consider grouping by category or `<details>` |
| 51–100 | Collapsible (`<details>`/`<summary>`) recommended |
| 100+ | Collapsible sections or separate pages/files with an index |

Two rules:

- **Item count ≠ visual space.** A 5-column table with 30 rows occupies more vertical space than a 3-column table with 50 rows. Judge by rendered height, not raw row count.
- **Never hide achievements inside collapsed sections.** Keep the aggregate visible in the `<summary>` or surrounding text (e.g. `C (25) — 100% of the track 🏆`), preserving the impact of the accomplishment without a wall of rows.

## When to use expandable content

Use `<details>` when:

- Many similar items exist
- Content is useful but not priority
- The page would become too long
- The visitor can choose their detail level

```html
<details>
  <summary>View all solutions</summary>

  - Solution 001
  - Solution 002

</details>
```

**Never** hide essential information, critical instructions or the project's main proposal inside expandable sections (CORE-005).

## Headings style

Prefer sentence case (`## Installation`, `## How to use`) as an editorial default — but respect an existing consistent convention in the repository.

## Closing call-to-action (optional)

Public portfolio/catalog READMEs may end with a single star-request CTA, placed **after all substantive content** and before the license/footer:

> Like what you see? If this project helps you ..., consider giving it a star — it helps others find it too.

Rules:

- At most one per README; the middle sentence must name the repo's actual value (learning catalog, solutions portfolio, tool…).
- Never replaces methodology, license or footer navigation — it sits between them.
- Skip entirely for private, internal or enterprise documentation.
