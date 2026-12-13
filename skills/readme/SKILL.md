---
name: readme
description: Create, improve, audit or maintain GitHub README files. Inspects the actual project before writing, adapts structure to project type, preserves correct existing content, delegates SEO/accessibility/review concerns to sibling skills, and validates against the real repository. Use when writing, rewriting, restructuring, updating or evaluating any README, or when the user invokes /readme or /README.
---

# README

## Mission

Create READMEs that help the intended audience understand a project, recognize its value, and know what to do next.

A README is not merely a project description or a collection of badges — it is the primary entry point to understanding a repository. Prioritize clarity, technical accuracy, useful information and appropriate structure over decorative complexity.

## Operating modes

Select from the user's request and repository state:

| Mode | Use when |
|---|---|
| **1. Create** | No README exists; user wants a new README for a new project. Inspect the project before drafting. |
| **2. Improve** | README exists; user requests rewrite/redesign/improvement. Preserve correct info, useful links, project identity, relevant existing decisions. |
| **3. Audit** | User asks whether a README is good, wants feedback/evaluation, or wants missing sections identified. Do not modify unless implementation is explicitly requested — use the `review` skill for comprehensive audits. |
| **4. Maintain** | Functionality changed, install instructions outdated, new features/releases/limitations need documenting, README no longer reflects implementation. Update only relevant info, preserve consistency. |

## Workflow

### 1. Understand the project

Inspect available evidence before writing. For an existing repo, prioritize: existing README → directory structure → config/manifest files → main source files → install/run instructions → existing docs → license/contribution policies → releases and actually implemented features.

Identify: project type, purpose, audience, use cases, technologies, maturity, how to use/contribute.

Never assume the README accurately describes the current implementation. If essential information cannot be verified, ask the user or mark it as requiring confirmation.

### 2. Choose the architecture

No universal template. Adapt to project type:

| Type | Main documentation needs |
|---|---|
| Application | Purpose, features, demo, installation, usage |
| Library/package | Purpose, installation, API, examples, compatibility |
| CLI tool | Requirements, installation, commands, options, examples |
| Browser extension | Supported browsers, functionality, installation, permissions |
| Learning repository | Organization, learning path, exercises, progress, references |
| Documentation collection | Categories, navigation, classification, contribution |
| Portfolio project | Problem, solution, role, implementation, evidence, results |
| Profile README | Identity, interests, projects, relevant achievements |
| Product / case study | Real users + distribution → add product snapshot, analytics, evolution (`standards/product-evidence.md`) |

Include only sections that provide value to the intended audience.

### 3. Define the opening

Communicate identity immediately: project name, concise explanation of what it does, main value proposition, relevant visual/demo when useful, primary next step.

The opening must be understandable without scrolling past decorative content. No exaggerated marketing or unsupported claims.

### 4. Organize information

Possible sections (not a mandatory checklist): title/overview, features, demo/screenshots, installation, requirements, usage, examples, configuration, architecture, limitations, roadmap, contributing, support, license, acknowledgments.

Avoid unnecessary sections, duplicated information, excessive nesting.

### 5. Write useful content

- **Overview**: what it does, why it exists, who benefits.
- **Features**: implemented capabilities, not aspirations — separate existing from planned.
- **Installation**: accurate prerequisites and commands; verify against project config when possible.
- **Usage**: realistic examples with inputs, outputs, limitations.
- **Configuration**: env vars, settings, permissions, dependencies — never secrets or real credentials.
- **Limitations**: transparent about unsupported environments, constraints, incomplete functionality.
- **Contribution**: how to contribute *when welcome* — never invent policies or review processes.

### 6. Use visuals intentionally

| Element | Appropriate use |
|---|---|
| Badges | Relevant status, license, build, version |
| Screenshots | Actual interface/product behavior |
| GIFs | Short interaction demonstrations |
| Diagrams | Architecture, workflows, relationships |
| Charts | Relevant metrics and results |
| Video | Demos/tutorials needing audiovisual explanation |

Place each visual near the section it supports. Never add visuals to look impressive. Inspect assets before describing them — never invent screenshots, metrics or demos.

### 7. Maintain consistency

Logical heading hierarchy, consistent terminology, working internal links, correct relative paths, commands matching current implementation, accurate badges, current images, no self-contradiction.

Prefer native Markdown; avoid unnecessary HTML or complex formatting that reduces portability.

### 8. Apply specialized skills — delegate, don't duplicate

This skill owns overall creation and structure. Delegate specialized concerns:

- `seo` → repo discoverability, About description, Topics, keywords, search presentation
- `discoverability-review` → keyword research, competition benchmarks, app-store/marketplace analysis
- `accessibility` → alt text, document structure, tables, links, inclusive content
- `review` → comprehensive quality assessment and evidence-based findings

Apply their recommendations without compromising technical accuracy or readability.

### 9. Validate before completion

Review the final README against the actual repository. Verify: description matches implementation, install instructions are evidence-backed, examples valid or labeled illustrative, links/paths correct, images exist and are relevant, badges accurate, planned features not presented as implemented, limitations disclosed, document serves its audience.

If a check cannot be performed, disclose the limitation.

## Editorial principles

- Useful information over length
- Clear headings over decorative titles
- Concise paragraphs over long explanations
- Examples over vague claims
- Meaningful visuals over decorative images
- Verified information over impressive-sounding statements
- Project-specific structure over rigid templates

**No universal numerical limits** for sections, links, badges, images, GIFs or words. Editorial defaults live in `standards/quantitative-guidelines.md` — heuristics, not rules. Let project complexity and purpose decide.

Detailed standards live in `standards/` — including `navigation-and-toc.md` (when/how to build TOCs and quick-navigation, plus the Information Findability test) and `product-evidence.md` (product/case-study dimension). Load them on demand.

## Output and implementation

- Creating: deliver complete Markdown, preserve valid repo paths, placeholders only when info is genuinely unavailable — identify placeholders needing author confirmation.
- Editing: preserve correct content, stay within requested scope, avoid unrelated rewrites, verify the result.
- Never claim a README was published, committed or modified unless that actually occurred.

## Final principle

A successful README allows the right person to understand the project, evaluate its usefulness, and take the next step without unnecessary effort.
