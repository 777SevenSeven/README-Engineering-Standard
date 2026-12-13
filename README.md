# README Engineering Standard

**Version 1.0** — A reusable specification for designing, reviewing and maintaining GitHub README files.

[![Standard](https://img.shields.io/badge/standard-v1.0-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A README is not a page to fill — it is a decision to make. This repository is a **documentation engineering standard**: it teaches agents and humans *how to decide what to write, why to write it, and how to verify it is good*.

Templates show how to write a README. This standard teaches how to **decide**.

## What this is

A modular specification covering:

- Quantitative editorial limits (sections, topics, links, images, GIFs, videos)
- Section architecture and ordering
- When to create an index / table of contents
- Visual asset policy (banners, screenshots, GIFs, charts, videos)
- Link and badge policies
- Metrics and evidence rules
- Accessibility, privacy and maintenance
- Three specialized README models (Project, Profile, Knowledge/Catalog)
- A 23-point quality gate checklist
- Automation guidance for validation

## Repository types

Not every README has the same purpose. Identify the type **before** writing:

| Type | Priority |
|---|---|
| **Project** | Prove what was built and how it works |
| **Profile** | Show capability through evidence, not an endless résumé |
| **Knowledge / Catalog** | Enable finding, understanding, verifying and contributing |
| **Library / Framework** | Installation, API, usage, migration |
| **Research** | Question, method, findings, limitations, reproducibility |
| **Educational** | Learning objectives, prerequisites, progression, exercises |

## How agents should consume this repo

| File | When to consult |
|---|---|
| `AGENT_RULES.md` | Always |
| `standards/quantitative-limits.md` | When deciding element quantities |
| `standards/section-architecture.md` | When creating or reorganizing sections |
| `standards/visual-guidelines.md` | When working with images and videos |
| `standards/link-guidelines.md` | When inserting references |
| `standards/badges-and-topics.md` | When adding badges or topics |
| `standards/metrics-and-evidence.md` | When presenting numbers |
| `standards/content-formatting.md` | When choosing tables, lists, details blocks |
| `standards/file-architecture.md` | When organizing the repository |
| `standards/readme-types.md` | When selecting the README model |
| `standards/accessibility.md` | Always (accessibility is default) |
| `standards/privacy.md` | Always |
| `standards/maintenance.md` | When planning upkeep |
| `templates/` | When starting a README |
| `checklists/quality-gate.md` | Before finishing |
| `examples/anti-patterns/` | When reviewing recurring problems |

## Compliance levels

Apply one level per task. Example instruction:

> `Apply README Engineering Standard — Level 2 — Project README.`

- **Level 1 — Structured**: structure, hierarchy, navigation, essential information.
- **Level 2 — Professional**: evidence, visual consistency, accessibility, links, maintenance.
- **Level 3 — Verified**: automated validation, traceable metrics, generated indexes, reproducible docs.

## The ten principles

1. **Clarity over decoration**
2. **Evidence over claims**
3. **Navigation over volume**
4. **Context over metrics**
5. **Relevance over quantity**
6. **Consistency over improvisation**
7. **Accessibility by default**
8. **Automation where possible**
9. **Privacy by design**
10. **Audience-first documentation**

## Quick usage

1. Identify the repository type.
2. Pick the matching template in `templates/`.
3. Apply the relevant standards in `standards/`.
4. Run the creation checklist in `checklists/creation.md`.
5. Pass the quality gate in `checklists/quality-gate.md` before finishing.
6. Run `scripts/validate_readme.py` for automated checks where possible.

## License

MIT — see [LICENSE](LICENSE).
