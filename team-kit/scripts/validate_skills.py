#!/usr/bin/env python3
"""Validate every skill in team-kit/skills: frontmatter, naming, size."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors, count = [], 0
for skill_md in sorted(ROOT.glob("*/SKILL.md")):
    count += 1
    name = skill_md.parent.name
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{name}: missing YAML frontmatter"); continue
    fm = dict(re.findall(r"^(\w[\w-]*):\s*(.+)$", m.group(1), re.M))
    if fm.get("name") != name:
        errors.append(f"{name}: frontmatter name '{fm.get('name')}' != folder name")
    if not NAME_RE.match(name):
        errors.append(f"{name}: name must be lowercase-with-hyphens")
    desc = fm.get("description", "")
    if len(desc) < 80:
        errors.append(f"{name}: description too short ({len(desc)} chars); say what AND when")
    if len(desc) > 1024:
        errors.append(f"{name}: description over 1024 chars")
    lines = text.count("\n")
    if lines > 500:
        errors.append(f"{name}: SKILL.md is {lines} lines; move detail into references/")
    for ref in re.findall(r"`(references/[\w./-]+)`", text):
        if not (skill_md.parent / ref).exists():
            errors.append(f"{name}: references missing file {ref}")
print(f"Checked {count} skills.")
if errors:
    print("\n".join("FAIL " + e for e in errors)); sys.exit(1)
print("All skills valid.")
