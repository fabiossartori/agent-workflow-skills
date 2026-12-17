"""Zero-dependency validator and catalog generator for SKILL.md agent skill bundles.

Checks every ``skills/<skill-name>/SKILL.md`` for:
1. Valid YAML frontmatter containing ``name`` and ``description``.
2. Kebab-case ``name`` matching the parent directory name.
3. Non-empty Markdown heading and actionable body.
4. No leaked credentials or machine-specific home directory paths.

Usage:
  python scripts/validate_skills.py [skills-dir] [--catalog]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

KEBAB_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
FORBIDDEN_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("Windows user path", re.compile(r"[A-Za-z]:\\Users\\[A-Za-z0-9._-]+", re.I)),
    ("macOS user path", re.compile(r"/Users/[A-Za-z0-9._-]+/")),
    ("Linux home path", re.compile(r"/home/[A-Za-z0-9._-]+/")),
    ("OpenAI/Stripe-style secret key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("GitHub personal access token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Parse minimal single-line YAML frontmatter delimited by ``---``."""
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        raise ValueError("Missing YAML frontmatter opening delimiter '---'.")
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        raise ValueError("Missing YAML frontmatter closing delimiter '---'.")

    meta: dict[str, str] = {}
    for raw in lines[1:end_idx]:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in stripped:
            raise ValueError(f"Invalid frontmatter line: {raw!r}")
        key, val = stripped.split(":", 1)
        meta[key.strip()] = val.strip().strip('"').strip("'")

    body = "\n".join(lines[end_idx + 1 :]).strip()
    return meta, body


def validate_skill_file(skill_path: Path) -> tuple[dict[str, Any] | None, list[str]]:
    """Validate a single SKILL.md file and return ``(metadata, errors)``."""
    errors: list[str] = []
    text = skill_path.read_text(encoding="utf-8")

    try:
        meta, body = parse_frontmatter(text)
    except ValueError as exc:
        return None, [f"{skill_path}: {exc}"]

    name = meta.get("name", "")
    description = meta.get("description", "")

    if not name:
        errors.append(f"{skill_path}: missing required 'name' field.")
    else:
        if not KEBAB_RE.match(name):
            errors.append(f"{skill_path}: 'name' ({name!r}) must be kebab-case.")
        if skill_path.parent.name != name:
            errors.append(
                f"{skill_path}: directory name ({skill_path.parent.name!r}) does not match frontmatter name ({name!r})."
            )

    if not description or len(description) < 20:
        errors.append(f"{skill_path}: 'description' must be at least 20 characters.")

    if not body or not any(line.startswith("# ") for line in body.splitlines()):
        errors.append(f"{skill_path}: body must include a level-1 Markdown heading ('# ...').")

    for label, pattern in FORBIDDEN_PATTERNS:
        if pattern.search(text):
            errors.append(f"{skill_path}: detected forbidden pattern ({label}).")

    return {"name": name, "description": description, "path": str(skill_path)}, errors


def validate_directory(skills_dir: Path) -> tuple[list[dict[str, Any]], list[str]]:
    """Validate all ``*/SKILL.md`` files inside ``skills_dir``."""
    if not skills_dir.exists():
        return [], [f"Skills directory does not exist: {skills_dir}"]

    skill_files = sorted(skills_dir.glob("*/SKILL.md"))
    if not skill_files:
        return [], [f"No SKILL.md files found under {skills_dir}"]

    catalog: list[dict[str, Any]] = []
    all_errors: list[str] = []
    for skill_file in skill_files:
        meta, errs = validate_skill_file(skill_file)
        all_errors.extend(errs)
        if meta and not errs:
            catalog.append(meta)
    return catalog, all_errors


def render_catalog_markdown(catalog: list[dict[str, Any]]) -> str:
    rows = ["| Skill | Description |", "|---|---|"]
    for item in catalog:
        rows.append(f"| `{item['name']}` | {item['description']} |")
    return "\n".join(rows)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate SKILL.md agent skill bundles.")
    parser.add_argument("skills_dir", nargs="?", default="skills", help="Directory containing skill folders")
    parser.add_argument("--catalog", action="store_true", help="Print Markdown catalog table on success")
    args = parser.parse_args(argv)

    catalog, errors = validate_directory(Path(args.skills_dir))
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: validated {len(catalog)} skill(s) cleanly.")
    if args.catalog:
        print()
        print(render_catalog_markdown(catalog))
    return 0


if __name__ == "__main__":
    sys.exit(main())
