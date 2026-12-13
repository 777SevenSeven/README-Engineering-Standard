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
