#!/usr/bin/env python3
"""Allow only root README.md; fail CI on any other markdown in the tree."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}


def main() -> int:
    bad: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".md", ".mdx"}:
            continue
        rel = path.relative_to(ROOT).as_posix()
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if rel == "README.md":
            continue
        if rel.startswith("tests/fixtures/"):
            continue
        bad.append(rel)
    if bad:
        print("check_markdown_policy: FAILED")
        for item in sorted(bad)[:50]:
            print(f"  - {item}")
        if len(bad) > 50:
            print(f"  ... and {len(bad) - 50} more")
        return 1
    print("check_markdown_policy: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())