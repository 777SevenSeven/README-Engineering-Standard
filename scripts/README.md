# scripts/

Automation helpers for the standard.

| Script | Purpose |
|---|---|
| `validate_readme.py` | Structural validation: H1 count, heading hierarchy, image/link/badge counts, empty alt text, missing local files. |

Run against any README:

```bash
python scripts/validate_readme.py /path/to/README.md
python scripts/validate_readme.py /path/to/README.md --json
```

Exit code `0` = no errors, `1` = errors found. Warnings are editorial hints, not failures.

Planned extensions (see `standards/maintenance.md`): link checking, generated indexes, secret scanning, GitHub Topics validation via API.
