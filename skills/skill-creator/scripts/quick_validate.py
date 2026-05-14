#!/usr/bin/env python3
import argparse
import re
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")


def parse_frontmatter(text: str):
    text = text.lstrip("\ufeff")
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return None

    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None

    kv = {}
    for line in lines[1:end_idx]:
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        kv[k.strip()] = v.strip()
    return kv


def main() -> int:
    p = argparse.ArgumentParser(description="Validate basic Anthropic-style skill structure")
    p.add_argument("skill_path", help="Path to a single skill directory")
    args = p.parse_args()

    skill_dir = Path(args.skill_path).expanduser().resolve()
    errors = []

    if not skill_dir.exists() or not skill_dir.is_dir():
        errors.append("skill path does not exist or is not a directory")
    if not NAME_RE.fullmatch(skill_dir.name):
        errors.append("skill folder name must match ^[a-z0-9-]{1,64}$")

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        errors.append("missing SKILL.md")
    else:
        text = skill_md.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if fm is None:
            errors.append("SKILL.md missing valid YAML frontmatter block")
        else:
            name = fm.get("name", "")
            desc = fm.get("description", "")
            if name != skill_dir.name:
                errors.append("frontmatter name must equal folder name")
            if not desc:
                errors.append("frontmatter description is required")

    if errors:
        print("Validation failed:")
        for e in errors:
            print(f"- {e}")
        return 1

    print("Validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
