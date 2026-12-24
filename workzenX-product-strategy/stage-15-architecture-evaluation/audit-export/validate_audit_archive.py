#!/usr/bin/env python3
"""Validate an extracted Stage 15 audit archive."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] if (Path(__file__).resolve().parents[1] / "AUDIT_MASTER_INDEX.md").exists() else Path.cwd()


def main() -> None:
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
    errors: list[str] = []
    required = [
        "AUDIT_MASTER_INDEX.md",
        "CURRENT_ARCHITECTURE_STATUS.md",
        "PROPOSED_VS_APPROVED_DECISION_REGISTER.csv",
        "FILE_MANIFEST.csv",
        "SHA256SUMS.txt",
        "FIELD_TYPE_COUNT_RECONCILIATION.md",
        "CAPABILITY_FIELD_TYPE_PROPOSALS.csv",
        "stage-15-architecture-evaluation/refinement/UPDATED_STAKEHOLDER_ARCHITECTURE_APPROVAL.md",
        "stage-14a-verification/AUTHORITATIVE_FEATURE_RECORDS.json",
        "stage-14a-verification/ORIGINAL_REQUIREMENT_CROSSWALK.csv",
    ]
    for name in required:
        if not (base / name).exists():
            errors.append(f"missing {name}")

    checksums = {}
    for line in (base / "SHA256SUMS.txt").read_text().splitlines():
        digest, relative = line.split("  ", 1)
        checksums[relative] = digest
        path = base / relative
        if not path.exists():
            errors.append(f"checksum path missing {relative}")
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != digest:
            errors.append(f"checksum mismatch {relative}")

    manifest = list(csv.DictReader((base / "FILE_MANIFEST.csv").open()))
    if len(manifest) + 1 != len(checksums):
        errors.append("manifest and checksum counts differ")
    if "FILE_MANIFEST.csv" not in checksums:
        errors.append("FILE_MANIFEST.csv is not checksummed")

    records = json.loads((base / "stage-14a-verification/AUTHORITATIVE_FEATURE_RECORDS.json").read_text())
    canonical = 0
    capability = 0
    for record in records:
        unnamed = sum(
            1
            for field in record.get("fields") or []
            if field.get("data_type") == "type not named in the reviewed source"
        )
        if record.get("record_kind") == "canonical feature":
            canonical += unnamed
        else:
            capability += unnamed
    if canonical != 1056 or capability != 25 or canonical + capability != 1081:
        errors.append(f"field-type counts canonical={canonical} capability={capability}")

    capability_rows = list(csv.DictReader((base / "CAPABILITY_FIELD_TYPE_PROPOSALS.csv").open()))
    if len(capability_rows) != 25:
        errors.append("capability proposal count is not 25")
    type_rows = list(csv.DictReader((base / "stage-15-architecture-evaluation/refinement/PROPOSED_FIELD_TYPE_REGISTER.csv").open()))
    if len(type_rows) != 1056:
        errors.append("canonical proposed type count is not 1056")

    backlog = list(csv.DictReader((base / "stage-15-architecture-evaluation/refinement/PROPOSED_SPECIFICATION_BACKLOG.csv").open()))
    if sum(1 for row in backlog if row["proposed_permission"]) != 280:
        errors.append("permission proposals are not 280")
    if sum(1 for row in backlog if row["proposed_api_operation"]) != 280:
        errors.append("API proposals are not 280")
    if sum(1 for row in backlog if row["proposed_field_list"]) != 73:
        errors.append("field-list proposals are not 73")
    if sum(1 for row in backlog if row["proposed_lifecycle"]) != 17:
        errors.append("lifecycle proposals are not 17")

    blocking = list((base / "stage-15-architecture-evaluation/refinement/PROPOSED_FEATURE_SPECIFICATION_ENHANCEMENTS/blocking").glob("FEAT-*.md"))
    if len(blocking) != 16:
        errors.append("blocking contract count is not 16")

    decisions = list(csv.DictReader((base / "PROPOSED_VS_APPROVED_DECISION_REGISTER.csv").open()))
    if any(row["approval_status"] == "approved" for row in decisions):
        errors.append("a decision is marked approved")
    for mbd in [f"MBD-00{i}" for i in range(1, 10)] + ["MBD-010"]:
        if not any(row["decision_id"] == mbd for row in decisions):
            errors.append(f"missing {mbd}")

    report = {"ok": not errors, "error_count": len(errors), "errors": errors, "files_checked": len(checksums)}
    print(json.dumps(report, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
