#!/usr/bin/env python3
"""Ensure default report locale is English in the env template."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ENV = Path(__file__).resolve().parents[1] / ".env.example"


def main() -> int:
    text = ENV.read_text(encoding="utf-8")
    if not re.search(r"^REPORT_LANGUAGE=en\s*$", text, re.MULTILINE):
        print("check_default_locale: REPORT_LANGUAGE=en not set in .env.example")
        return 1
    print("check_default_locale: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())