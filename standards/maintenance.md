# Maintenance

A README decays. Plan for it.

## Periodic tasks

- Verify links still resolve.
- Update metrics **with their reference date**.
- Remove obsolete content.
- Validate image paths and relative links.
- Keep examples compatible with the current project version.
- Automate indexes and repeated information when possible.

## Automation opportunities

| Check | Automation |
|---|---|
| Heading count / hierarchy | Markdown parser |
| Image count | Markdown AST |
| Broken links | Link checker |
| Missing image files | File system validation |
| Invalid relative links | Custom script |
| GitHub Topics count | GitHub API |
| Stale generated indexes | Generation script |
| Oversized assets | File size check |
| Sensitive info | Secret scanning |

> Automating structure does not replace editorial judgment. The relevance of an image, the usefulness of a section and the clarity of a value proposition still require semantic review.

## Suggested cadence

- **On every PR**: link/path validation, secret scan.
- **Monthly or per release**: metrics refresh, link re-check.
- **Quarterly**: full editorial review against this standard.
