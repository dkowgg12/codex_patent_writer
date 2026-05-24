#!/usr/bin/env python3
"""Minimal validator for Agent Skill frontmatter and naming conventions."""
from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("unclosed YAML frontmatter")
    raw = text[4:end].splitlines()
    data = {}
    for line in raw:
        if not line.strip() or line.startswith(" ") or line.startswith("  "):
            continue
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip('"')
    return data


def validate(root: Path) -> int:
    errors = []
    skills_dir = root / "skills"
    if not skills_dir.exists():
        errors.append(f"missing skills directory: {skills_dir}")
        return 1
    for skill in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        skill_md = skill / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"{skill.name}: missing SKILL.md")
            continue
        try:
            fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"{skill.name}: {e}")
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if name != skill.name:
            errors.append(f"{skill.name}: name field {name!r} does not match directory")
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{skill.name}: invalid name {name!r}")
        if not desc or len(desc) > 1024:
            errors.append(f"{skill.name}: invalid description length {len(desc)}")
    if errors:
        print("Skill validation failed:")
        for e in errors:
            print("-", e)
        return 1
    print("All skills passed minimal validation.")
    return 0


if __name__ == "__main__":
    sys.exit(validate(Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()))
