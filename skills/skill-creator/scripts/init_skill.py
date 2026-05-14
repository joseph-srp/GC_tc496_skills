#!/usr/bin/env python3
import argparse
import re
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")


def main() -> int:
    p = argparse.ArgumentParser(description="Initialize an Anthropic-style skill folder")
    p.add_argument("skill_name")
    p.add_argument("--path", required=True, help="Parent directory where the skill folder is created (e.g. repo/skills)")
    p.add_argument("--resources", default="", help="Comma-separated optional dirs: scripts,references,assets")
    args = p.parse_args()

    name = args.skill_name.strip()
    if not NAME_RE.fullmatch(name):
        raise SystemExit("skill_name must match ^[a-z0-9-]{1,64}$")

    root = Path(args.path).expanduser().resolve()
    skill_dir = root / name
    skill_dir.mkdir(parents=True, exist_ok=False)

    skill_md = skill_dir / "SKILL.md"
    skill_md.write_text(
        "---\n"
        f"name: {name}\n"
        "description: Replace with what the skill does and when Claude should use it.\n"
        "---\n\n"
        "# Instructions\n",
        encoding="utf-8",
    )

    resources = [r.strip() for r in args.resources.split(",") if r.strip()]
    allowed = {"scripts", "references", "assets"}
    invalid = [r for r in resources if r not in allowed]
    if invalid:
        raise SystemExit(f"invalid resources: {', '.join(invalid)}")

    for r in resources:
        (skill_dir / r).mkdir(parents=True, exist_ok=True)

    print(f"Created {skill_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
