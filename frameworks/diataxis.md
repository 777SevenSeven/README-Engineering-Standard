# Framework: Diátaxis

Source: https://www.diataxis.fr — used to organize `docs/` and decide what belongs in a README vs elsewhere.

## The four modes

Documentation is not one thing. Diátaxis separates it by **user need**:

| Mode | Oriented to | Answers | Example |
|---|---|---|---|
| **Tutorial** | Learning | "Teach me by doing" — a lesson with a successful outcome | "Your first contribution in 10 minutes" |
| **How-to guide** | Goals | "How do I achieve X?" — steps to a specific objective | "Deploy to production", "Migrate from v1 to v2" |
| **Reference** | Information | "What are the exact parameters/behavior?" — accurate, complete, dry | API docs, config options, CLI flags |
| **Explanation** | Understanding | "Why is it built this way?" — concepts, decisions, context | Architecture rationale, design decisions |

## Why it matters for READMEs

A README that tries to be tutorial + reference + explanation at once becomes a wall of text (anti-pattern #1). The README should be the **doorway**: enough to understand, try and navigate — with deep material delegated:

```
docs/
├── tutorials/     # learning-oriented
├── how-to/        # goal-oriented
├── reference/     # information-oriented
└── explanation/   # understanding-oriented
```

Create these directories only when content justifies them — do not scaffold empty quadrants.

## Practical rule for agents

When a README section grows beyond its purpose, ask: *which Diátaxis mode is this?* If it's a tutorial, move it to `docs/tutorials/` and link. If it's reference material, move to `docs/reference/`. The README keeps the doorway summary.
