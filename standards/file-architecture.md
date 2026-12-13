# File Architecture

A good README also depends on an organized repository.

## Reference structure

```
repository/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
│
├── docs/
│   ├── assets/
│   │   ├── banner.png
│   │   ├── screenshots/
│   │   ├── gifs/
│   │   └── charts/
│   ├── architecture/
│   ├── methodology/
│   └── guides/
│
├── src/
├── tests/
├── scripts/
│   ├── generate-readme.*
│   └── validate-readme.*
│
└── .github/
    ├── workflows/
    └── ISSUE_TEMPLATE/
```

This structure is adaptable: **do not create empty directories** just to follow the model.

## Conventions

| Path | Purpose |
|---|---|
| `README.md` | Main presentation and navigation |
| `docs/` | In-depth documentation |
| `docs/assets/` | Visual resources |
| `scripts/` | Automation |
| `CONTRIBUTING.md` | Rules for collaborators |
| `CHANGELOG.md` | Change history |
| `.github/workflows/` | CI/CD automation |

For catalogs, keep records **separate** from the README so indexes can be generated.
