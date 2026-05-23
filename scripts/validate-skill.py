#!/usr/bin/env python3
"""Lightweight repository validator for the Figma Rebuild skill."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "agents/openai.yaml",
    "references/asset-extraction-rules.md",
    "references/figma-rebuild-rules.md",
    "references/ui-polish-rules.md",
    "references/visual-quality-rubric.md",
    "scripts/create-rebuild-manifest.py",
]


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_required_files() -> None:
    for relative_path in REQUIRED_FILES:
        path = ROOT / relative_path
        if not path.exists():
            fail(f"Missing required file: {relative_path}")
        if path.is_file() and path.stat().st_size == 0:
            fail(f"Required file is empty: {relative_path}")


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not match:
        fail("SKILL.md must start with YAML frontmatter.")

    values: dict[str, str] = {}
    for raw_line in match.group(1).splitlines():
        if ":" not in raw_line:
            continue
        key, value = raw_line.split(":", 1)
        values[key.strip()] = value.strip().strip("\"'")
    return values


def check_skill_frontmatter() -> None:
    skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(skill_text)

    if frontmatter.get("name") != "figma-rebuild":
        fail("SKILL.md frontmatter name must be figma-rebuild.")

    description = frontmatter.get("description", "")
    if len(description) < 80:
        fail("SKILL.md description is too short to trigger reliably.")

    if "$figma-rebuild" not in (ROOT / "agents/openai.yaml").read_text(encoding="utf-8"):
        fail("agents/openai.yaml default prompt should reference $figma-rebuild.")


def check_manifest_script() -> None:
    script = ROOT / "scripts/create-rebuild-manifest.py"
    result = subprocess.run(
        [sys.executable, str(script), "--title", "Smoke test", "--section", "section/hero"],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        fail(f"Manifest script failed:\n{result.stderr}")
    if "Image to Figma Rebuild Manifest" not in result.stdout:
        fail("Manifest script did not produce the expected manifest heading.")


def main() -> None:
    check_required_files()
    check_skill_frontmatter()
    check_manifest_script()
    print("Figma Rebuild skill is valid.")


if __name__ == "__main__":
    main()
