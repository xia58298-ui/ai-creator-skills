#!/usr/bin/env python3
"""Validate the public skill catalog and scan for common private-data leaks."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog.json"

FORBIDDEN = {
    "local home path": re.compile(r"/home/[^/\s]+/"),
    "workspace path": re.compile(r"~/workspace/"),
    "email address": re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}"),
    "mainland mobile number": re.compile(r"\b1[3-9]\d{9}\b"),
    "IPv4 address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    "possible secret assignment": re.compile(
        r"(?i)(api[_ -]?key|access[_ -]?token|password|secret)\s*[:=]\s*[^\s`]+"
    ),
}


def main() -> int:
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    skills = data.get("skills", [])
    errors: list[str] = []

    if data.get("count") != len(skills):
        errors.append(f"catalog count {data.get('count')} != {len(skills)} entries")
    if len(skills) != 36:
        errors.append(f"expected 36 skills, found {len(skills)}")

    seen: set[str] = set()
    for item in skills:
        skill_id = item.get("id", "")
        if skill_id in seen:
            errors.append(f"duplicate skill id: {skill_id}")
        seen.add(skill_id)
        path = ROOT / item.get("path", "")
        if not path.is_file():
            errors.append(f"missing file for {skill_id}: {item.get('path')}")
            continue
        text = path.read_text(encoding="utf-8")
        if not re.search(r"^#\s+\S", text, re.MULTILINE):
            errors.append(f"{skill_id} has no Markdown H1 title")
        if len(text.strip()) < 300:
            errors.append(f"{skill_id} looks unexpectedly short")
        for label, pattern in FORBIDDEN.items():
            if pattern.search(text):
                errors.append(f"{skill_id} contains a possible {label}")

    on_disk = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
    if on_disk != seen:
        errors.append(f"catalog/disk mismatch: catalog-only={sorted(seen-on_disk)}, disk-only={sorted(on_disk-seen)}")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"OK: {len(skills)} skills, catalog matches disk, no common private-data patterns found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
