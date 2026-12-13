# Review Examples — Accessibility Findings

Before/after patterns for common README accessibility issues. Use as calibration for severity and fix style.

## Example 1 — Missing alt text (Critical/High)

```markdown
<!-- Before -->
![Dashboard](assets/dash.png)

<!-- After -->
![Dashboard showing monthly repository traffic and unique visitors](assets/dash.png)
```

Finding: informative image, generic alt. Fix: purpose-driven description. If image uninspectable → flag for human, don't guess.

## Example 2 — Color-only status (High)

```markdown
<!-- Before -->
🟢 Build passing  🔴 Tests failing

<!-- After -->
✅ Build passing · ❌ Tests failing — or plain text: "Build: passing, Tests: failing"
```

Finding: status conveyed by color/emoji alone (1.4.1). Fix: pair with text labels.

## Example 3 — Complex table (Medium)

```markdown
<!-- Before: 8-column comparison table -->
| Room | Difficulty | OS | Services | Vector | Flag1 | Flag2 | Notes |

<!-- After: heading + list per room, or split into two simpler tables -->
### Room Name
- Difficulty: medium
- OS: Linux
- Services: SSH, HTTP
```

Finding: table hard to parse (1.3.1). Fix: simplify structure or convert to lists.

## Example 4 — Generic link labels (Medium)

```markdown
<!-- Before -->
[Click here](docs/install.md) for setup and [this](docs/config.md) for options.

<!-- After -->
See the [installation guide](docs/install.md) for setup and [configuration reference](docs/config.md) for options.
```

Finding: link purpose unclear out of context (2.4.4). Fix: descriptive anchors.

## Example 5 — Emoji as list markers (Low)

```markdown
<!-- Before -->
🚀 Features
💡 Why
🔥 Results

<!-- After (as headings, not fake lists) -->
## Features
## Why this project
## Results
```

Finding: emoji simulating structure; not real headings (1.3.1). Fix: real Markdown headings.

## Example 6 — Video without alternative (High)

```markdown
<!-- Before -->
[Watch the demo](https://youtube.com/watch?v=xxx)

<!-- After -->
[Watch the demo: deploying the dashboard in 3 minutes](https://youtube.com/watch?v=xxx)
The demo shows: creating a project, configuring a token, and viewing the first report.
```

Finding: essential info only in video. Fix: descriptive link + text summary of key content.

## Example 7 — Fake accessibility claim (process violation)

```markdown
<!-- Never write without evidence -->
"This README is fully WCAG 2.2 compliant and screen-reader tested."

<!-- Acceptable -->
"Accessibility notes: all informative images include alt text; known limitation:
the architecture diagram is raster-only — text description in docs/architecture.md."
```

Finding: unverifiable claim. Fix: state concrete measures and known limitations only.
