#!/usr/bin/env python3
"""Validate Phase 0 research workspace structure, CSV headers, and relative links."""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
ID_PATTERNS = {
    "sources.csv": ("source_id", re.compile(r"^SRC-\d{6}$")),
    "companies.csv": ("company_id", re.compile(r"^CO-\d{4}$")),
    "products.csv": ("product_id", re.compile(r"^PR-\d{4}$")),
    "domains.csv": ("domain_id", re.compile(r"^DOM-\d{2}$")),
    "modules.csv": ("module_id", re.compile(r"^MOD-\d{3}$")),
    "submodules.csv": ("submodule_id", re.compile(r"^SUB-\d{4}$")),
    "features.csv": ("feature_id", re.compile(r"^FEAT-\d{5}$")),
    "functional_requirements.csv": ("requirement_id", re.compile(r"^FR-\d{6}$")),
    "nonfunctional_requirements.csv": ("requirement_id", re.compile(r"^NFR-\d{4}$")),
    "workflows.csv": ("workflow_id", re.compile(r"^(WF-\d{5}|XWF-\d{4})$")),
    "use_cases.csv": ("use_case_id", re.compile(r"^UC-\d{5}$")),
    "business_rules.csv": ("rule_id", re.compile(r"^BR-\d{5}$")),
    "research_gaps.csv": ("gap_id", re.compile(r"^GAP-\d{4}$")),
    "decisions.csv": ("decision_id", re.compile(r"^DEC-\d{3}$")),
    "batches.csv": ("batch_id", re.compile(r"^B-\d+\.[A-Z0-9.]+$")),
}


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def check_headers(errors: list[str]) -> None:
    schema = json.loads((ROOT / "schemas" / "csv_headers.json").read_text())
    for name, expected in schema.items():
        path = ROOT / "data" / name
        if not path.exists():
            fail(errors, f"missing data file: {name}")
            continue
        with path.open(newline="") as handle:
            reader = csv.reader(handle)
            try:
                header = next(reader)
            except StopIteration:
                fail(errors, f"empty csv: {name}")
                continue
        if header != expected:
            fail(errors, f"header mismatch in {name}: {header} != {expected}")
        ids: set[str] = set()
        id_rule = ID_PATTERNS.get(name)
        if not id_rule:
            continue
        column, pattern = id_rule
        index = expected.index(column)
        with path.open(newline="") as handle:
            reader = csv.reader(handle)
            next(reader)
            for row_number, row in enumerate(reader, start=2):
                if not row or all(not cell.strip() for cell in row):
                    continue
                if len(row) != len(expected):
                    fail(errors, f"{name}:{row_number} has {len(row)} columns")
                    continue
                value = row[index]
                if not pattern.match(value):
                    fail(errors, f"{name}:{row_number} invalid id {value}")
                if value in ids:
                    fail(errors, f"{name}:{row_number} duplicate id {value}")
                ids.add(value)


def check_links(errors: list[str]) -> None:
    for path in ROOT.rglob("*.md"):
        text = path.read_text()
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            resolved = (path.parent / clean).resolve()
            if not resolved.exists():
                fail(errors, f"broken link in {path.relative_to(ROOT)}: {target}")


def main() -> int:
    errors: list[str] = []
    required = [
        "README.md",
        "RESEARCH_PLAN.md",
        "RESEARCH_PROGRESS.md",
        "MASTER_INDEX.md",
        "RESEARCH_METHODOLOGY.md",
        "CHANGELOG.md",
        "schemas/csv_headers.json",
    ]
    for relative in required:
        if not (ROOT / relative).exists():
            fail(errors, f"missing {relative}")
    check_headers(errors)
    check_links(errors)
    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(error)
        return 1
    print("VALIDATION PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
