#!/usr/bin/env python3
"""Check that every original-requirement citation names an existing file and section."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CROSSWALK = Path(__file__).resolve().parents[1] / "ORIGINAL_REQUIREMENT_CROSSWALK.csv"


def main() -> int:
    errors = []
    rows = list(csv.DictReader(CROSSWALK.open()))
    if len(rows) != 500:
        errors.append(f"row count {len(rows)}")
    master_citations = 0
    for row in rows:
        path = ROOT / row["specification_file"]
        if not path.exists():
            errors.append(f"{row['requirement_id']} missing file {row['specification_file']}")
            continue
        text = path.read_text(errors="ignore")
        section = row["specification_section"]
        if not section or section not in text:
            errors.append(f"{row['requirement_id']} section {section!r} absent from {row['specification_file']}")
        if row["specification_file"].endswith("MASTER_FUNCTIONAL_SPECIFICATION.md"):
            master_citations += 1
    result = {
        "ok": not errors,
        "rows": len(rows),
        "master_specification_citations": master_citations,
        "error_count": len(errors),
        "errors": errors[:40],
    }
    out = Path(__file__).resolve().parents[1] / "REQUIREMENT_CITATION_VALIDATION.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
