# Content Formatting: Tables, Lists, Expandable Content

| Element | Best use |
|---|---|
| List | Short, sequential items |
| Table | Comparisons and metadata |
| Checklist | Progress and tasks |
| `<details>` / `<summary>` | Extensive, secondary content |
| Code block | Commands, code, examples |
| Mermaid | Architecture and flows, when useful |

## When to use expandable content

Use `<details>` when:

- There are many similar items.
- The content is useful but not priority.
- The page would become too long.
- The visitor can choose the level of detail.

```html
<details>
  <summary>View all solutions</summary>

  - Solution 001
  - Solution 002
  - Solution 003

</details>
```

**Never** hide essential information, critical instructions or the project's main proposal inside expandable sections.
