# README Engineering Standard

**Version 2.0** — A reusable specification for designing, reviewing and maintaining GitHub README files, with traceable sources.

[![Standard](https://img.shields.io/badge/standard-v2.0-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A README is not a page to fill — it is a decision to make. This repository is a **documentation quality standard**: it teaches agents and humans *how to decide what to write, why to write it, and how to verify it is good* — with every rule traceable to an official source or explicitly labeled as an editorial heuristic.

## The three-layer model (new in v2.0)

Research against GitHub Docs, the Google Developer Documentation Style Guide, WCAG 2.2 and Diátaxis showed that numeric "rules" like "max 12 sections" have no official basis. v2.0 therefore separates:

| Layer | Nature | Enforcement |
|---|---|---|
| **1 — Core Standard** (`standards/core-principles.md`) | Rules backed by official sources (GitHub, Google, W3C/WCAG) | Mandatory — violations are defects |
| **2 — Editorial Defaults** (`standards/quantitative-guidelines.md`) | Heuristic quantities (6–9 sections, 3–5 badges...) | Starting points, not rejection thresholds |
| **3 — Contextual Overrides** | Exceed any default when content requires it, navigation stays clear, accessibility is preserved, and the decision is justifiable | Agent judgment, documented |

This prevents agents from rejecting an excellent README for having 13 sections or 8 images.

## Repository types

Identify the type **before** writing:

| Type | Priority |
|---|---|
| **Project** | Prove what was built and how it works |
| **Profile** | Show capability through evidence, not an endless résumé |
| **Knowledge / Catalog** | Enable finding, understanding, verifying, contributing |
| **Library / Framework** | Installation, API, usage, migration |
| **Research** | Question, method, findings, limitations, reproducibility |
| **Educational** | Learning objectives, prerequisites, progression, exercises |

## How agents should consume this repo

| File | When to consult |
|---|---|
| `AGENT_RULES.md` | Always |
| `standards/core-principles.md` | Always — the non-negotiable layer |
| `standards/quantitative-guidelines.md` | When deciding element quantities |
| `standards/information-architecture.md` | When creating/reorganizing sections or indexes |
| `standards/navigation-and-toc.md` | When building TOC/quick-navigation or testing findability |
| `standards/visual-guidelines.md` | When working with images, GIFs, videos |
| `standards/linking.md` | When inserting references |
| `standards/badges-and-topics.md` | When adding badges or topics |
| `standards/metrics-and-evidence.md` | When presenting numbers |
| `standards/product-evidence.md` | When the project has real users/distribution (product dimension) |
| `standards/content-formatting.md` | When choosing tables, lists, details blocks |
| `standards/file-architecture.md` | When organizing the repository |
| `standards/readme-types.md` | When selecting the README model |
| `standards/accessibility.md` | Always — it is Layer 1 |
| `standards/privacy.md` | Always |
| `standards/maintenance.md` | When planning upkeep |
| `frameworks/` | For platform facts (GitHub Markdown), Diátaxis, WCAG |
| `templates/` | When starting a README |
| `checklists/quality-gate.md` | Before finishing |
| `checklists/seo-quality-gate.md` | When running the `/SEO` module |
| `checklists/accessibility-gate.md` | When running the `/Acessibilidade` module |
| `skills/seo/references/` | When optimizing discoverability (via `/SEO`) |
| `skills/accessibility/references/markdown-accessibility.md` | When reviewing accessibility (via `/Acessibilidade`) |
| `skills/accessibility/SKILL.md` | When invoked as `/Acessibilidade` |
| `skills/seo/SKILL.md` | When invoked as `/SEO` |
| `research/` | To check the evidence behind any rule (incl. `seo-*` files) |
| `examples/anti-patterns/` | When reviewing recurring problems |

## Skills / commands

Specialized agent modules invoked on demand:

| Command | Responsibility |
|---|---|
| `/SEO` (`skills/seo/SKILL.md`) | Discoverability: repo metadata, topics, keywords, README opening, external SEO, measurement |
| `/Acessibilidade` (`skills/accessibility/SKILL.md`) | Accessibility: WCAG 2.2-based review of Markdown, images, media, links, `ACCESSIBILITY.md` |
| `/review` (`skills/review/SKILL.md`) | Audit: evidence-based review of repos/READMEs — read-only by default, 10 dimensions, orchestrates `/SEO` + `/Acessibilidade` |
| `/discoverability-review` (`skills/discoverability-review/SKILL.md`) | Market intelligence: evidence-based keyword research, competition benchmarks, topics and marketplace (app-store) analysis |
| `/README` (`skills/readme/SKILL.md`) | Structure, content and presentation — the base standard |

SEO and accessibility are complementary, not competing: SEO optimizes being **found**; accessibility guarantees the found content can be **understood and used**.

Key SEO insight encoded in the module: GitHub's default repository search covers **name, description and topics** — README content requires the `in:readme` qualifier. Metadata therefore comes before README optimization.

## Compliance levels

Apply one level per task. Example:

> `Apply README Engineering Standard — Level 2 — Project README.`

- **Level 1 — Structured**: Core principles + structure, hierarchy, navigation.
- **Level 2 — Professional**: + evidence, visual justification, accessibility, links, maintenance.
- **Level 3 — Verified**: + automated validation, traceable metrics, generated indexes, reproducible docs.

## Rule traceability

Rules in `core-principles.md` carry IDs (`CORE-001`, `VIS-001`, `LINK-002`, `MET-001`, `A11Y-001`, `PRIV-001`, `MNT-001`, `WRT-001`) mapped to their source. `research/` records which practices were **confirmed**, which were **relativized** to editorial defaults, and which were **rejected** — so the standard evolves with evidence, not memory.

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
3. Apply `core-principles.md` (mandatory) + relevant `standards/`.
4. Use `quantitative-guidelines.md` as defaults — override with justification when needed.
5. Run `checklists/creation.md`, then pass `checklists/quality-gate.md`.
6. Run `scripts/validate_readme.py` for structural checks.

## Sibling standards

- [Growth-Engineering-Standard](https://github.com/777SevenSeven/Growth-Engineering-Standard) — market discovery, keywords, store listings, distribution execution (where to grow)
- [Browser-Extension-Engineering-Standard](https://github.com/777SevenSeven/Browser-Extension-Engineering-Standard) — extension code quality: versioning, code-level i18n, accessibility, security, compatibility, testing, product analytics (how well it's built)
- [Browser-Extension-QA](https://github.com/777SevenSeven/Browser-Extension-QA) — behavioral validation: functional/UI/storage/analytics/accessibility/cross-browser/regression evidence (whether it works)
- [Release-Safety-Standard](https://github.com/777SevenSeven/Release-Safety-Standard) — delivery safety: git governance, feature lifecycle, release management, rollback, disaster recovery

## License

MIT — see [LICENSE](LICENSE).
