#!/usr/bin/env python3
"""Restore precise original-requirement citations.

The full-rollout crosswalk pointed many requirements at
MASTER_FUNCTIONAL_SPECIFICATION.md sections that do not exist.
This script restores the earlier precise citation when that section exists,
or cites the requirement-specific section that already records the obligation.
It does not change requirement classifications.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STRATEGY = ROOT / "workzenX-product-strategy"
ROLLOUT = Path(__file__).resolve().parents[1]
CURRENT = ROLLOUT / "ORIGINAL_REQUIREMENT_CROSSWALK.csv"
PRIOR = STRATEGY / "stage-14a-foundation-quality-control" / "CORRECTED_ORIGINAL_REQUIREMENT_CROSSWALK.csv"
ORIGINAL = STRATEGY / "advanced-research" / "02_ORIGINAL_REQUIREMENT_REGISTER.csv"
AUTH = STRATEGY / "stage-14a-authoritative-specification"

REQUIREMENT_FILES = [
    AUTH / "ACTOR_WISE_FUNCTIONAL_SPECIFICATIONS" / "ORIGINAL_ACTOR_REQUIREMENTS.md",
    AUTH / "SCREEN_AND_FIELD_SPECIFICATIONS" / "ORIGINAL_FIELD_REQUIREMENTS.md",
    AUTH / "ORIGINAL_REQUIREMENT_COMPLETION.md",
]


def locate(relative: str) -> Path | None:
    candidates = [
        ROLLOUT / relative,
        AUTH / relative,
        STRATEGY / "stage-14a-final-specification" / relative,
        STRATEGY / "stage-14-production-specifications" / relative,
    ]
    for path in candidates:
        if path.exists():
            return path
    return None


def requirement_section(requirement_id: str) -> tuple[str, str] | None:
    marker = f"## {requirement_id}"
    for path in REQUIREMENT_FILES:
        if path.exists() and marker in path.read_text():
            return path.relative_to(ROOT).as_posix(), requirement_id
    return None


def main() -> None:
    prior = {row["requirement_id"]: row for row in csv.DictReader(PRIOR.open())}
    originals = {row["requirement_id"]: row for row in csv.DictReader(ORIGINAL.open())}
    rows = list(csv.DictReader(CURRENT.open()))
    repaired = 0
    for row in rows:
        if row["specification_file"] != "MASTER_FUNCTIONAL_SPECIFICATION.md":
            # Keep permission and feature citations, but store a resolvable path.
            if row["specification_file"] == "CORRECTED_PERMISSION_CODE_REGISTER.csv":
                row["specification_file"] = "workzenX-product-strategy/stage-14a-full-rollout/CORRECTED_PERMISSION_CODE_REGISTER.csv"
            elif row["specification_file"] == "AUTHORITATIVE_FEATURE_RECORDS.json":
                row["specification_file"] = "workzenX-product-strategy/stage-14a-full-rollout/AUTHORITATIVE_FEATURE_RECORDS.json"
            continue
        source = prior[row["requirement_id"]]
        cited = locate(source["specification_file"])
        section = source["specification_section"]
        if cited and section and section in cited.read_text(errors="ignore"):
            row["specification_file"] = cited.relative_to(ROOT).as_posix()
            row["specification_section"] = section
            row["evidence"] = (
                f"Precise citation restored to {row['specification_file']} section {section}. "
                "The Stage 14A master specification is an index, not the section source."
            )
            repaired += 1
            continue
        fallback = requirement_section(row["requirement_id"])
        if fallback:
            row["specification_file"], row["specification_section"] = fallback
            row["evidence"] = (
                f"Precise citation restored to the requirement section {row['specification_section']} "
                f"in {row['specification_file']}."
            )
            repaired += 1
            continue
        feature_id = originals[row["requirement_id"]].get("canonical_feature", "")
        module_id = originals[row["requirement_id"]].get("canonical_module", "")
        if feature_id:
            row["specification_file"] = "workzenX-product-strategy/stage-14a-full-rollout/AUTHORITATIVE_FEATURE_RECORDS.json"
            row["specification_section"] = feature_id
            row["evidence"] = f"Citation restored to authoritative feature record {feature_id}."
            repaired += 1
            continue
        if module_id:
            module_path = ROLLOUT / "MODULE_AND_SUBMODULE_SPECIFICATIONS" / f"{module_id}.md"
            if module_path.exists():
                row["specification_file"] = module_path.relative_to(ROOT).as_posix()
                row["specification_section"] = module_id
                row["evidence"] = f"Citation restored to module specification {module_id}."
                repaired += 1
                continue
        raise SystemExit(f"No precise citation found for {row['requirement_id']}")

    fields = list(rows[0].keys())
    with CURRENT.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print({"rows": len(rows), "repaired_or_repathed": repaired})


if __name__ == "__main__":
    main()
