#!/usr/bin/env python3
"""Structural and fixture validation for the Stage 14A final specification.

A passing structural result does not establish semantic completeness.
"""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "workzenX-product-strategy" / "stage-14a-final-specification"
ORIGINAL = ROOT / "workzenX-product-strategy" / "advanced-research" / "02_ORIGINAL_REQUIREMENT_REGISTER.csv"
CANONICAL = ROOT / "prototype" / "lib" / "sim" / "canonical.json"

ALLOWED = {
    "Fully specified at functional level",
    "Specified with a precisely identified limitation",
    "Decision-dependent",
    "Architecture-dependent",
    "Jurisdiction-dependent",
    "Intentionally deferred with justification",
    "Conflicting and unresolved",
    "Document observation or documentation requirement",
}

REQUIRED_FIELDS = [f"{index}. " for index in range(1, 25)]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def validate_package(errors: list[str]) -> dict:
    catalog = json.loads(CANONICAL.read_text())
    features = read_csv(OUT / "FINAL_CANONICAL_FEATURE_CONTRACT_REGISTER.csv")
    requirements = read_csv(OUT / "FINAL_ORIGINAL_REQUIREMENT_CROSSWALK.csv")
    original = {row["requirement_id"]: row for row in read_csv(ORIGINAL)}
    transitions = read_csv(OUT / "FINAL_WORKFLOW_STATE_TRANSITION_REGISTER.csv")
    if len(catalog["features"]) != 443 or len(features) != 443:
        fail(errors, "Canonical feature count is not 443.")
    if {item["id"] for item in catalog["features"]} != {item["feature_id"] for item in features}:
        fail(errors, "Feature identifiers do not match the canonical catalog.")
    if len(requirements) != 500 or len(original) != 500:
        fail(errors, "Original requirement count is not 500.")
    for row in requirements:
        source = original.get(row["requirement_id"])
        if not source or source["original_requirement"] != row["original_requirement"] or source["pdf_page"] != row["pdf_page"]:
            fail(errors, f"{row['requirement_id']} original text or page changed.")
        if row["final_classification"] not in ALLOWED:
            fail(errors, f"{row['requirement_id']} has classification {row['final_classification']}.")
        if "Not re-closed" in row["final_classification"]:
            fail(errors, f"{row['requirement_id']} is not re-closed.")
        if row["final_classification"] != "Fully specified at functional level" and not row["unresolved_portion"] and row["final_classification"] not in {
            "Document observation or documentation requirement",
        }:
            fail(errors, f"{row['requirement_id']} lacks a precise unresolved portion.")
    for req_id in ("ORG-0001", "ORG-0002"):
        row = next(item for item in requirements if item["requirement_id"] == req_id)
        if row["corrected_module"]:
            fail(errors, f"{req_id} still has an operating module.")
        if "S14A-SHR-ACCESS" in row["specification_section"] or "00_SHARED_RULES" in row["specification_file"]:
            fail(errors, f"{req_id} still cites an unrelated access rule.")
    feature_ids = {item["feature_id"] for item in features}
    transition_features = {item["feature_id"] for item in transitions}
    if feature_ids - transition_features:
        fail(errors, "Some features have no workflow row.")
    for row in transitions:
        if row["current_state"] == "See contract state rule" or "Named in the contract" in row["permission_code"]:
            fail(errors, f"{row['transition_id']} uses generic state or permission text.")
        if not row["current_state"] or not row["permission_code"] or not row["data_scope"]:
            fail(errors, f"{row['transition_id']} is missing state or authority.")
    for feature in features:
        text = (OUT / feature["specification_file"]).read_text()
        marker = f"## {feature['feature_id']} "
        start = text.find(marker)
        if start < 0:
            fail(errors, f"{feature['feature_id']} contract is missing.")
            continue
        chunk = text[start:].split("\n## ", 1)[0]
        for field in REQUIRED_FIELDS:
            if field not in chunk:
                fail(errors, f"{feature['feature_id']} is missing field {field.strip()}.")
                break
    for label, hash_file, folder in (
        ("stage14", Path("/tmp/stage14_preserve.sha256"), ROOT / "workzenX-product-strategy" / "stage-14-production-specifications"),
        ("stage14a", Path("/tmp/stage14a_preserve.sha256"), ROOT / "workzenX-product-strategy" / "stage-14a-audit-corrections"),
    ):
        if not hash_file.exists():
            fail(errors, f"{label} preservation hash file is missing.")
            continue
        expected = dict(line.split("  ", 1)[::-1] for line in hash_file.read_text().splitlines() if line)
        for relative, digest in expected.items():
            path = ROOT / relative
            if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                fail(errors, f"Historical file changed: {relative}")
                break
    return {
        "features": len(features),
        "requirements": len(requirements),
        "transitions": len(transitions),
    }


def validate_fixtures(errors: list[str]) -> list[str]:
    detected = []
    for row in read_csv(OUT / "fixtures" / "invalid_requirement_mapping.csv"):
        if row["final_classification"] not in ALLOWED or row["requirement_id"] == "ORG-9999" or row["corrected_module"] == "MOD-057":
            detected.append(f"fixture requirement {row['requirement_id']}")
    for row in read_csv(OUT / "fixtures" / "invalid_workflow_row.csv"):
        if row["current_state"] == "See contract state rule" or "Named in the contract" in row["permission_code"]:
            detected.append(f"fixture workflow {row['transition_id']}")
    if len(detected) < 3:
        fail(errors, "Invalid fixtures were not detected.")
    return detected


def main() -> int:
    errors: list[str] = []
    summary = validate_package(errors)
    detected = validate_fixtures(errors)
    result = {"ok": not errors, "summary": summary, "fixture_detections": detected, "errors": errors}
    (OUT / "checkpoints" / "VALIDATION.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
