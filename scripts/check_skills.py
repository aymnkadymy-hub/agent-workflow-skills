#!/usr/bin/env python3
"""Check the documentation-only skill collection's structure and index."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
errors = []
paths = sorted((ROOT / "skills").glob("*/SKILL.md"))
if not paths:
    errors.append("No skills found")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
for path in paths:
    rel = path.relative_to(ROOT).as_posix()
    if path.is_symlink() or path.parent.is_symlink():
        errors.append(f"{rel}: symlink not allowed")
        continue
    text = path.read_text(encoding="utf-8")
    parts = text.split("---\n", 2)
    if len(parts) != 3 or parts[0] or not parts[2].strip():
        errors.append(f"{rel}: invalid or empty frontmatter/body")
        continue
    names = re.findall(r"^name: (.+)$", parts[1], re.M)
    descriptions = re.findall(r"^description: (.+)$", parts[1], re.M)
    if len(names) != 1 or names[0] != path.parent.name or not NAME.fullmatch(names[0]) or len(names[0]) > 64:
        errors.append(f"{rel}: invalid or mismatched name")
    if len(descriptions) != 1 or not descriptions[0].strip() or len(descriptions[0]) > 1024:
        errors.append(f"{rel}: missing or oversized description")
    if f"]({rel})" not in readme:
        errors.append(f"{rel}: missing from README")
for link in re.findall(r"\]\((skills/[^)]+)\)", readme):
    if not (ROOT / link).is_file():
        errors.append(f"README: broken link {link}")
if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)
print(f"Validated {len(paths)} skills and README index links.")
