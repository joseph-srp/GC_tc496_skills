---
name: skill-creator
description: Create or update Anthropic-style Claude skills in this repository. Use when defining a new skill folder with required SKILL.md frontmatter, adding optional scripts/references/assets, or validating skill structure and naming.
---

# Skill Creator

Create or update a skill under `skills/` using Anthropic's official structure.

## Create a New Skill

1. Choose a skill name using lowercase letters, digits, and hyphens.
2. Create folder `skills/<skill-name>/`.
3. Add required file `skills/<skill-name>/SKILL.md` with YAML frontmatter:

```markdown
---
name: <skill-name>
description: <what it does and when to use it>
---

# Instructions
```

4. Add optional folders only when needed:
- `scripts/` for deterministic automation.
- `references/` for long documentation loaded on demand.
- `assets/` for reusable output resources.

## Preferred Workflow In This Repo

1. Run `python skills/skill-creator/scripts/init_skill.py <skill-name> --path <repo>/skills`.
2. Edit generated `SKILL.md` to include concrete triggers and concise instructions.
3. Run `python skills/skill-creator/scripts/quick_validate.py <repo>/skills/<skill-name>`.
4. Fix validation issues and rerun.

## Quality Rules

- Keep SKILL.md concise and imperative.
- Put trigger conditions in frontmatter `description`, not in a separate "when to use" section.
- Avoid extra docs like `README.md` inside skill folders unless explicitly required.
- Keep detailed content in `references/` and link from SKILL.md.
