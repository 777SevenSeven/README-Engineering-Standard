# Visual Guidelines

> **The most important rule: every visual element must justify its space.**

## Where to place each element

| Element | Position | Function | Rule |
|---|---|---|---|
| Banner / Hero image | Right below title and badges | Establish identity, present the product | Never so large it pushes key info below the fold |
| Screenshots | Overview, Features or the relevant section | Visually prove it works | One image per relevant context; avoid redundant captures |
| Demonstration GIF | Right after the explanation of the feature shown | Show interaction, flow, behavior | Short, optimized; must not duplicate a screenshot |
| Charts | Metrics, Results, Progress or analytics sections | Show evolution, distribution, results | Include source, period and methodology when needed |
| Videos | Demo, Tutorials or Usage sections | In-depth demonstration | Use a clickable thumbnail linking to external video — never embed a player |

## Visual limits

For a conventional README:

- 1 banner, when needed
- 1 presentation screenshot
- 1 demonstration GIF, when interaction is relevant
- Up to 2 complementary charts
- Up to 2 video thumbnails

Practical ceiling: **~4–5 visual elements**, excluding badges and small icons.

A small project may need only 1–2 elements. A textual catalog may be best with **zero images**.

## Quality rules

- No merely decorative images.
- No repeated screenshots of the same functionality.
- Descriptive `alt` text on every image.
- Adequate resolution and consistent aspect ratio.
- Compress images before adding them.
- No long or heavy GIFs.
- No charts without caption, source or context.
- No personal information in screenshots.
- No third-party images without verifying authorization and attribution.
- No images hosted on temporary URLs.

## Examples

```markdown
![Application dashboard showing project metrics](docs/assets/dashboard.png)
```

```markdown
[![Project demonstration](docs/assets/demo-thumbnail.png)](https://www.youtube.com/watch?v=VIDEO_ID)
```
