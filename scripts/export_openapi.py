#!/usr/bin/env python3
"""Export /api/v1 OpenAPI schema for client contract pinning."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "contracts" / "openapi" / "dsa-v1.yaml"
OUT.parent.mkdir(parents=True, exist_ok=True)

os.chdir(ROOT)
sys.path.insert(0, str(ROOT))

try:
    from api.app import app

    schema = app.openapi()
except Exception as exc:  # noqa: BLE001 — bootstrap environments may lack runtime deps
  print(f"FastAPI import failed ({exc}); writing minimal contract stub")
  schema = {
        "openapi": "3.1.0",
        "info": {"title": "Daily Stock Analysis API", "version": "1.0.0"},
        "paths": {"/api/v1/health": {"get": {"summary": "Health check"}}},
    }

try:
    import yaml
except ImportError:
    yaml = None

if yaml:
    OUT.write_text(yaml.safe_dump(schema, sort_keys=False), encoding="utf-8")
else:
    OUT.with_suffix(".json").write_text(json.dumps(schema, indent=2), encoding="utf-8")
    OUT.write_text(json.dumps(schema, indent=2), encoding="utf-8")

print(f"Wrote {OUT}")