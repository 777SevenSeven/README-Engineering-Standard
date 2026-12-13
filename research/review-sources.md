# Review Research Sources

Examples and references that informed the `/review` skill design.

## Agent skill review patterns studied

- [mthines/agent-skills — docs SKILL.md](https://github.com/mthines/agent-skills/blob/main/skills/authoring/docs/SKILL.md) — README audit vs documentation inventory vs stale-content verification; multi-dimensional review
- [agent-skill-review (colchuck-ai)](https://github.com/colchuck-ai/agent-skill-review) — five-dimension skill review: premise, conformance, activation, instruction quality, outcome
- [richtabor/agent-skills — skill-review](https://github.com/richtabor/agent-skills/blob/main/skills/skill-review/SKILL.md) — structural verification: metadata, references, auxiliary files, anti-patterns

Patterns adopted: separate inspection → criteria evaluation → severity classification → final report; distinguish audit from creation; read-only default.

## Documentation review guidance

- [Google — Developer Documentation Style Guide](https://developers.google.com/style)
- [Google — Documentation Best Practices](https://google.github.io/styleguide/docguide/best_practices.html) — technical review vs audience-perspective review vs editorial review are distinct activities
- [GitHub — About README files](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)

## Design decisions recorded

- `/review` is **read-only by default** — corrections only on explicit request.
- Delegates dimensions G (discoverability) and H (accessibility) to `/SEO` and `/Acessibilidade` instead of duplicating their checklists.
- No universal numeric quotas — consistent with the standard's three-layer model.
