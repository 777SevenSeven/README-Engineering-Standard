# Accessibility

Accessibility is a default, not an afterthought.

## Rules

- Use hierarchical headings (never skip levels).
- Describe images with meaningful `alt` text.
- Do not rely on color alone to convey information.
- Avoid all-caps paragraphs.
- Use comprehensible link names.
- Keep tables simple and legible on small screens.
- Ensure adequate contrast for text and badges.
- Do not autoplay media or use motion that cannot be paused.
- Provide text alternatives for diagrams (or use Mermaid, which renders as text-first SVG).

## Alt text guidance

```markdown
<!-- Bad -->
![image](dashboard.png)

<!-- Good -->
![Project dashboard showing monthly active users and retention chart](docs/assets/dashboard.png)
```

Alt text should describe **what the image shows in context**, not repeat the filename.
