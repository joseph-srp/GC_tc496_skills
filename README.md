# GC_tc496_skills

This repository captures practical knowledge and skills from **TC496: Technical Communication**.
Its main purpose is to turn course concepts into reusable communication skills for academic, workplace, and professional contexts.

## Repository Purpose

The repository is designed to:

- Record TC496 course knowledge in a structured format.
- Convert classroom learning into real-world communication tactics.
- Build a reusable reference for writing, workplace communication, applications, presentations, and collaboration.
- Support future use by the repository owner, collaborators, and AI agents.

## Current Skills

The `skills/` directory contains practical skill modules. Each substantial topic has its own folder with a `SKILL.md` file and, when useful, supporting reference notes.

Current skill modules:

- `workplace-email`: drafting, revising, and evaluating professional workplace emails.
- `cover-letter`: drafting, revising, and evaluating formal cover letters for applications.
- `skill-creator`: creating and validating new skill folders in this repository.

## Skill Standard

Each communication skill should be practical, testable, and reusable. A strong skill entry should include:

- Context: where the communication problem appears.
- Communication problem: what confusion or failure risk the skill addresses.
- Tactic: the method used to improve clarity or outcome.
- Concrete example: a draft, template, before/after sample, or structure.
- Adaptation guide: how the skill can be used beyond the classroom.
- Common pitfalls: mistakes to avoid.
- References: course notes, readings, or external sources when relevant.

## How to Use This Repository

Use this repository as a working reference when preparing real communication tasks, such as:

- writing workplace emails;
- preparing job application materials;
- adapting course concepts to professional settings;
- checking whether a message has a clear audience, purpose, structure, and next action.

Before applying a skill, confirm:

- the audience is clearly defined;
- the desired action or decision is explicit;
- the message is structured from purpose to evidence;
- ownership, timing, and next steps are clear;
- possible misunderstandings have been reduced.

## Adding New Skills

New skills should be added under `skills/` using lowercase, hyphenated folder names.
When possible, use the existing `skill-creator` workflow:

```powershell
python skills\skill-creator\scripts\init_skill.py <skill-name> --path .\skills
python skills\skill-creator\scripts\quick_validate.py .\skills\<skill-name>
```

See `AGENT.md` for the full repository guidance and quality expectations.
