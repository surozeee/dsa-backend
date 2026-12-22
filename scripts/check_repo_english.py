#!/usr/bin/env python3
"""Fail when tracked user-facing config defaults to non-English locales."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CJK = re.compile(r"[\u4e00-\u9fff]")
WATCH = [
    ROOT / "README.md",
    ROOT / "infra" / "notes",
    ROOT / "django-core",
    ROOT / "contracts",
]

SKIP_SUFFIX = {".png", ".jpg", ".ico", ".svg", ".woff", ".woff2"}


def scan_file(path: Path) -> list[str]:
    if path.suffix.lower() in SKIP_SUFFIX:
        return []
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    hits: list[str] = []
    for idx, line in enumerate(text.splitlines(), 1):
        if CJK.search(line):
            hits.append(f"{path.relative_to(ROOT).as_posix()}:{idx}")
    return hits


def main() -> int:
    violations: list[str] = []
    for base in WATCH:
        if not base.exists():
            continue
        if base.is_file():
            violations.extend(scan_file(base))
            continue
        for file in base.rglob("*"):
            if file.is_file():
                violations.extend(scan_file(file))
    if violations:
        print("check_repo_english: FAILED (CJK in English-only paths)")
        for v in violations[:40]:
            print(f"  {v}")
        if len(violations) > 40:
            print(f"  ... {len(violations) - 40} more")
        return 1
    print("check_repo_english: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())