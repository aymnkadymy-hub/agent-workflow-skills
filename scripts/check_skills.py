#!/usr/bin/env python3
"""Check the documentation-only skill collection's structure and index."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
LINK = re.compile(r"\]\((skills/[^)]+)\)")


def read_text(path: Path, label: str, errors: list[str]) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        errors.append(f"{label}: cannot read UTF-8 text")
        return None


def validate_skill(path: Path, root: Path, readme: str, errors: list[str]) -> None:
    relative = path.relative_to(root).as_posix()
    if path.is_symlink() or path.parent.is_symlink():
        errors.append(f"{relative}: symlink not allowed")
        return
    text = read_text(path, relative, errors)
    if text is None:
        return
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        errors.append(f"{relative}: invalid or empty frontmatter/body")
        return
    end = lines.index("---", 1)
    if not "\n".join(lines[end + 1:]).strip():
        errors.append(f"{relative}: invalid or empty frontmatter/body")
        return
    frontmatter = "\n".join(lines[1:end])
    names = re.findall(r"^name: (.+)$", frontmatter, re.M)
    descriptions = re.findall(r"^description: (.+)$", frontmatter, re.M)
    if (len(names) != 1 or names[0] != path.parent.name
            or not NAME.fullmatch(names[0]) or len(names[0]) > 64):
        errors.append(f"{relative}: invalid or mismatched name")
    if len(descriptions) != 1 or not descriptions[0].strip() or len(descriptions[0]) > 1024:
        errors.append(f"{relative}: missing or oversized description")
    if f"]({relative})" not in readme:
        errors.append(f"{relative}: missing from README")


def validate(root: Path) -> tuple[int, list[str]]:
    """Return the number of complete skill entrypoints and any validation errors."""
    errors: list[str] = []
    readme = read_text(root / "README.md", "README.md", errors) or ""
    skills = root / "skills"
    if not skills.is_dir() or skills.is_symlink():
        return 0, errors + ["Missing or invalid skills directory"]

    paths = []
    for directory in sorted(skills.iterdir()):
        if directory.is_symlink():
            errors.append(f"{directory.relative_to(root)}: symlink not allowed")
        elif directory.is_dir():
            path = directory / "SKILL.md"
            if path.is_symlink() or not path.is_file():
                errors.append(f"{path.relative_to(root)}: missing or invalid SKILL.md")
            else:
                paths.append(path)
    if not paths:
        errors.append("No skills found")
    for path in paths:
        validate_skill(path, root, readme, errors)
    for link in LINK.findall(readme):
        target = root / link
        if not target.resolve().is_relative_to(skills.resolve()) or not target.is_file():
            errors.append(f"README: broken link {link}")
    return len(paths), errors


def main() -> int:
    count, errors = validate(ROOT)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {count} skills and README index links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
