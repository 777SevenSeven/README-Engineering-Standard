# README Skill Research Sources

References that informed the `/readme` skill design.

## Agent skill patterns studied

- [mthines/agent-skills — authoring/docs SKILL.md](https://github.com/mthines/agent-skills/blob/main/skills/authoring/docs/SKILL.md) — separation of README creation modes vs audit modes
- [Anthropic — skill-creator SKILL.md](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) — skill structure example
- [Anthropic — Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) — concise instructions, concrete examples, progressive disclosure
- [ravidsrk/agent-skills — skill anatomy](https://github.com/ravidsrk/agent-skills/blob/main/docs/skill-anatomy.md) — difference between README.md and SKILL.md

## Platform guidance

- [GitHub — About README files](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) — README should explain what the project does, why it's useful, how to start, where to get help, who maintains it

## Design decisions recorded

- Four operating modes: **create / improve / audit / maintain** — audit delegates comprehensive review to `/review`.
- No rigid numeric limits inside the skill — quantitative guidance stays in `standards/quantitative-guidelines.md` as editorial defaults.
- Delegation model: `seo`, `accessibility`, `review` are invoked, not duplicated.

## Suggested validation scenarios

| Test | Request | Expected behavior |
|---|---|---|
| R1 | Create README for undocumented project | Inspect files, produce evidence-based content |
| R2 | Improve existing README | Preserve correct information |
| R3 | README for exercise collection | Prioritize navigation and organization |
| R4 | Incomplete project README | Identify unknowns without inventing them |
| R5 | Update README after code change | Fix outdated documentation |
