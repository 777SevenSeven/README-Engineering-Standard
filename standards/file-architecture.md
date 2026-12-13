# File Architecture

A good README also depends on an organized repository.

## Reference structure

```
repository/
├── README.md              # Entry point: what, why, quickstart, links to docs
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
│
├── docs/
│   ├── tutorials/         # Learning-oriented (Diátaxis)
│   ├── how-to/            # Goal-oriented guides
│   ├── reference/         # API, configuration, specifications
│   ├── explanation/       # Architecture, design decisions, rationale
│   └── assets/            # banner, screenshots, gifs, charts
│
├── src/
├── tests/
├── scripts/               # generate-*, validate-*
│
└── .github/
    ├── workflows/
    └── ISSUE_TEMPLATE/
```

This structure is adaptable: **do not create empty directories** just to follow the model. The `docs/` quadrants (tutorials / how-to / reference / explanation) come from the Diátaxis framework — see `frameworks/diataxis.md`. Create them only when there is enough documentation to justify the separation.

## Conventions

| Path | Purpose |
|---|---|
| `README.md` | What it is, why, evidence, quickstart, navigation — not the whole manual |
| `docs/` | In-depth documentation, organized by purpose (Diátaxis) |
| `docs/assets/` | Visual resources referenced by READMEs |
| `scripts/` | Automation (index generation, validation) |
| `CONTRIBUTING.md` | Rules for collaborators |
| `CHANGELOG.md` | Change history |
| `.github/workflows/` | CI/CD automation |

## README vs documentation

The README is the **doorway**, not the warehouse (GitHub Docs: move extensive docs to wikis/other spaces; Diátaxis: separate by purpose). A README that tries to be tutorial + reference + explanation simultaneously becomes a wall of text.

For catalogs, keep records **separate** from the README so indexes can be generated.
