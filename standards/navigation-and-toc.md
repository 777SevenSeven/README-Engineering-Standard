# Navigation & Table of Contents

Ensure readers can quickly understand a README's structure and locate information without unnecessary scrolling. **Navigation is not decoration — its purpose is reducing the time and effort to find information.**

> Relationship: `information-architecture.md` decides *whether* manual navigation beats GitHub's automatic Outline; this file defines *how* to build it when needed.

## 1. When to include manual navigation

Evaluate whether a manual TOC/navigation adds value beyond GitHub's auto-generated **Outline** (which already lists headings). Guidelines — not absolute rules:

- More than ~5–6 major sections
- Document spans ~3–4+ screen heights
- Multiple audiences need different sections
- Several nested subsections where Outline depth is unclear
- Readers likely to revisit specific sections rather than read linearly

**Do not add** a manual TOC when it creates more visual noise than navigational value. For short, linear READMEs, the Outline suffices.

## 2. Three navigation types

| Type | Use case |
|---|---|
| **A. No manual TOC** | Short, linear READMEs; rely on GitHub Outline |
| **B. Table of Contents** | Linked list of major sections (+ meaningful H3s); standard docs |
| **C. Quick Navigation / Documentation Map** | Task-oriented routing by reader goal — best for multi-audience projects |

Type C example:

| I want to… | Go to… |
|---|---|
| Install it | Installation |
| Understand the product | Features / Demo |
| Evaluate the engineering | How it works |
| Check results | Product Analytics |
| Contribute | Community |

## 3. Placement

Navigation goes **after the introduction and before the first major content section** — it must never push identity, value proposition or the primary call-to-action below the fold.

## 4. Hierarchy rules

- Include all major H2 sections.
- Include H3s only when they add real navigation value.
- Avoid deep trees; descriptive, concise labels.
- Use the same terminology as the actual headings.
- For Type C, labels describe the *reader's goal*, destinations use real anchor links.

## 5. Validation

Before finishing, verify:

- [ ] Every link resolves to an existing heading/document
- [ ] No broken or outdated anchors (GitHub slugifies headings: lowercase, spaces → hyphens)
- [ ] Labels accurately describe destinations
- [ ] TOC reflects the *current* structure (regenerate after edits)
- [ ] It doesn't merely duplicate the auto-Outline without added value

## 6. Information Findability test

Apply when reviewing navigation quality — turns a subjective design concern into a checkable criterion:

| Test | Question |
|---|---|
| Discovery | Can a first-time visitor quickly grasp what the README contains? |
| Navigation | Can they reach sections without manual hunting? |
| Audience routing | Can each audience type find *their* content fast? |
| Link clarity | Do links clearly signal what they'll find? |
| Documentation depth | Do they know where deeper docs live? |

A README that fails findability contains information; a README that passes it is *designed* for discovery.

## 7. Review output

When auditing, report: whether manual navigation is necessary · recommended type (A/B/C) · whether current navigation suffices · broken anchors or misleading links found · whether content should move to separate files.
