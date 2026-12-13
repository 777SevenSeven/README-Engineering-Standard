---
name: review
description: Audit GitHub repositories, READMEs and technical documentation for quality — evidence-based findings, severity prioritization and actionable recommendations. Read-only by default; applies corrections only when explicitly requested. Orchestrates the seo and accessibility skills for specialized dimensions. Use when asked to review, audit, evaluate or give feedback on a README, repo docs, or documentation quality, or when the user invokes /review or /REVIEW.
---

# Review

## Mission

Evaluate the quality of GitHub repositories, README files, and technical documentation from the perspective of their intended audience.

Identify what works, what is missing, what is inaccurate, and what should be improved. Produce an evidence-based review with actionable, prioritized recommendations.

A review must help the author make better decisions — not merely produce a list of stylistic preferences.

## Scope

Apply to: repository presentation, READMEs and profile READMEs, project descriptions and metadata, documentation directories, images/diagrams/badges/tables/links, onboarding and usage instructions, documentation consistency and maintenance, overall documentation quality.

This skill is **not** a substitute for source-code security audits, penetration tests, software QA, or full WCAG compliance assessment. For source code reviews, use the appropriate specialized process.

## Core principles

### Evidence before opinion

- Read relevant files before evaluating them.
- Support findings with file paths, section names, line references or concrete examples.
- Distinguish verified facts from assumptions.
- Never invent missing project information.
- Never report something broken without checking when verification is possible.
- Personal preference is not a quality defect.

### Audience first

Evaluate from the perspective of intended readers: first-time visitors, potential users, developers, contributors, maintainers, recruiters/technical evaluators when relevant. Not every README serves all equally.

### Context matters

Adapt to project type, maturity, audience, purpose, ecosystem and complexity. **No universal structure, word count, section count, image count or badge limit is enforced** — editorial defaults in `standards/quantitative-guidelines.md` are heuristics, not quotas.

### Read-only by default

A review identifies and explains problems. Do not automatically modify files, rename repos, change metadata, remove sections or rewrite content. Apply corrections only when the user explicitly requests implementation.

## Review workflow

### Step 1 — Identify the target

One README · full repo documentation · metadata/presentation · multiple repos · a specific section · a previous review. If unclear and undeterminable from context, ask for the location.

### Step 2 — Inspect the material

README review: read the complete README, inspect linked local docs and visual assets when available, check internal links, identify apparent purpose and audience.

Repo-wide review: inspect root directory, identify documentation files, check metadata when accessible, verify README claims against actual project files, find duplicate/outdated/conflicting docs.

Never assume the README accurately describes the current implementation.

### Step 3 — Establish project context

What it does, why it exists, who it serves, maturity/status, main functionality, technologies, expected interaction. Verify important technical claims against source files, config, releases or other evidence. When verification is impossible, mark the claim **unverified**.

### Step 4 — Evaluate quality dimensions

| Dimension | What to check |
|---|---|
| **A. Purpose & positioning** | Purpose clear? Value understandable? Audience identifiable? Capabilities accurate? Status clear? |
| **B. Information architecture** | Logical organization? Sections locatable? Consistent hierarchy? Duplicates? Right for project type? Apply the **Information Findability test** (`standards/navigation-and-toc.md` §6): can each audience find its content in seconds? Is manual navigation (type A/B/C) warranted? |
| **C. Content completeness** | Overview, functionality, install/access, usage examples, requirements, config, limitations, support, contribution, license — as applicable, not all required |
| **D. Technical accuracy** | Commands match project? Install current? Dependencies exist? Features implemented? Examples match code? Links valid? Metrics evidenced? Outdated claims flagged? **Accuracy precedes presentation.** |
| **E. Readability & editorial** | Clear language, consistent terms, organized paragraphs, actionable instructions, descriptive headings, no needless repetition, audience fit |
| **F. Visual presentation** | Badges relevant? Images informative? Screenshots current? Diagrams clear? Hierarchy consistent? GIFs/videos useful? Understandable without visuals? |
| **G. Discoverability** | Name, description, topics, H1, opening, headings, links, terminology communicate the subject |
| **H. Accessibility** | Heading hierarchy, alt text, link labels, table complexity, color dependence, badge descriptions, media alternatives, readability |
| **I. Maintenance & consistency** | Reflects current project? Outdated instructions? Broken references? Contradictory docs? Maintenance responsibilities? Doc changes needed with code changes? |
| **J. Product evidence** *(when the project has real users/distribution)* | Problem→value→distribution→acquisition→adoption→engagement→retention→evolution chain evidenced? Metrics have definition+source+date+limitations? See `standards/product-evidence.md`. Dual-audience serving (users vs evaluators)? |

**Delegation rule:** for dimensions G and H, invoke the sibling skills rather than duplicating their checklists:

- **G → `skills/seo/SKILL.md` (`/SEO`)** — deeper keyword research, GitHub search mechanics, external search
- **H → `skills/accessibility/SKILL.md` (`/Acessibilidade`)** — deeper WCAG-based accessibility review

### Step 5 — Verify findings

Before reporting: exact location, confirmed vs assumption, relevant evidence checked, meaningfulness for the audience, smallest effective correction. Unverifiable → classify as **requiring verification**, not fact.

### Step 6 — Prioritize

| Level | Meaning |
|---|---|
| **P0 — Critical** | Materially misleading, unusable, or missing essential information |
| **P1 — High** | Significant problems affecting understanding, onboarding, accuracy, navigation |
| **P2 — Medium** | Meaningful improvements to organization, completeness, discoverability, accessibility |
| **P3 — Low** | Polish, consistency, optional enhancements |

Prioritize by **reader impact**, not implementation ease.

### Step 7 — Produce the report

#### 1. Executive summary
Overall assessment · main strengths · most important weaknesses · documentation readiness.

#### 2. Findings table

| Priority | Location | Finding | Evidence | Recommendation |
|---|---|---|---|---|

No unsupported findings.

#### 3. Dimension assessment

| Dimension | Status | Explanation |
|---|---|---|

Status: `PASS` (sufficiently meets) · `WARN` (partial/improvement needed) · `FAIL` (confirmed defect) · `N/A` (not applicable). Never PASS what couldn't be inspected.

#### 4. Strengths
What should be preserved — no change recommendations without concrete reason.

#### 5. Top 3 recommendations
The three changes with greatest improvement and expected benefit.

#### 6. Remaining uncertainties
Claims, links, images or details that could not be verified.

#### 7. Next action
Explicit distinction: **review completed** vs **corrections recommended** vs **corrections implemented**. Never imply files were modified in a read-only review.

## Optional review modes

| Mode | Scope |
|---|---|
| **Quick** | Main document, most important problems, significant findings only, Top 3 |
| **Standard** | Full workflow on one README/docs target |
| **Deep** | Doc inventory, docs-vs-implementation comparison, metadata/assets, consistency, stale content, broken refs, + SEO and Accessibility skill reviews |
| **Comparative** | Multiple repos: same criteria, account for purpose/maturity differences, shared strengths/weaknesses, no arbitrary ranking |

## Applying corrections (only on explicit request)

Confirm scope → preserve correct existing info → apply highest-priority fixes first → avoid unrelated redesigns → recheck modified content → report changes and unresolved items. Never silently remove meaningful sections or make unsupported claims.

## Final principle

A good review is not the one that finds the most problems — it is the one that accurately identifies the problems that matter, explains why they matter, and helps the author improve with confidence.
