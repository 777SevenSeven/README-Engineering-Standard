---
name: readme
description: Create, restructure or review GitHub README files following the README Engineering Standard — section architecture, quantitative editorial defaults, visual/link/badge policies, metrics, templates, checklists and the 23-point quality gate. Use when writing, improving, auditing or standardizing any README (project, profile, catalog, library, research, educational), or when the user invokes /README. Apply a compliance level (1-Structured, 2-Professional, 3-Verified) when specified.
---

# README

Create and maintain GitHub READMEs that maximize clarity, discoverability, credibility, accessibility and maintainability — serving the intended audience, not looking impressive.

This skill is the entry point of the **README Engineering Standard**. It orchestrates the base standard; specialized concerns are delegated to sibling skills (`/SEO`, `/Acessibilidade`).

## Three-layer model

1. **Core** (`standards/core-principles.md`) — mandatory rules backed by GitHub Docs, Google Style Guide, WCAG. Violations are defects.
2. **Editorial defaults** (`standards/quantitative-guidelines.md`) — heuristic quantities; starting points, never rejection thresholds.
3. **Contextual overrides** — exceed any default when content requires it, navigation stays clear, accessibility preserved, and the decision is justifiable in one sentence.

## Workflow

### 1. Identify

- Repository type: Project / Profile / Knowledge-Catalog / Library / Research / Educational → `standards/readme-types.md`
- Target audience and visitor intent
- Compliance level if specified (1/2/3)

### 2. Select template

`templates/` — project, profile, catalog, library, research.

### 3. Delegate specialized concerns

This skill orchestrates; it does not duplicate sibling skills. When the task involves them, follow the sibling SKILL.md workflow rather than improvising:

- **SEO/discoverability** — repo name, About description, Topics, keywords, search visibility, traffic → `skills/seo/SKILL.md` (`/SEO`)
- **Accessibility** — alt text, heading structure, color, emoji, media alternatives, accessibility review → `skills/accessibility/SKILL.md` (`/Acessibilidade`)

For **audits and reviews** (not creation), use `skills/review/SKILL.md` (`/review`) — it orchestrates all three.

### 4. Apply base standards

Read on demand: `standards/information-architecture.md`, `visual-guidelines.md`, `linking.md`, `badges-and-topics.md`, `metrics-and-evidence.md`, `content-formatting.md`, `file-architecture.md`, `accessibility.md`, `privacy.md`, `maintenance.md`.

### 5. Checklists

- Before drafting: `checklists/creation.md`
- Before finishing: `checklists/quality-gate.md` (23 checks, all must pass)

### 6. Validate & report

Run `scripts/validate_readme.py`. Summarize changes, overrides applied, unresolved issues.

## Operating rules

- One H1; semantic heading hierarchy; no skipped levels; no arbitrary depth caps.
- README is a doorway — deep docs live in `docs/` (Diátaxis: `frameworks/diataxis.md`).
- Every visual must pass the informational-gain test; every metric needs value+unit+date+source.
- GitHub auto-generates an Outline — manual indexes only when they add curated/generated value.
- Never invent features, metrics, certifications, links or achievements.
- Preserve privacy: no credentials, personal data, sensitive documents.

## References (load on demand)

- `AGENT_RULES.md` — full agent instructions
- `standards/` — all detailed standards
- `frameworks/` — Diátaxis, GitHub Markdown facts, accessibility framework
- `research/` — evidence trail (confirmed/disputed/rejected)
- `examples/anti-patterns/` — recurring mistakes

## Final principle

A good README is not the longest or most decorated — it is the one that lets its audience understand, verify and use the repository with the least unnecessary effort, for verifiable reasons.
