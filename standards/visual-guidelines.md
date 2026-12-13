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

## Quantity

Defaults (not limits): 1 banner when needed, 1 screenshot, 1 GIF when interaction matters, ≤2 charts, ≤2 video thumbnails. Small projects: 1–2 elements. Textual catalogs: zero may be best. See `quantitative-guidelines.md` and the contextual-override rule.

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
