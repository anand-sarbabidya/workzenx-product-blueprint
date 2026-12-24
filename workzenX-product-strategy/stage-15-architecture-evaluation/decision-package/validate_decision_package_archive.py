#!/usr/bin/env python3
"""Validate the Stage 15 final stakeholder decision package archive."""

from __future__ import annotations

import csv
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ZIP_PATH = ROOT / "workzenX_Stage15_Final_Stakeholder_Decision_Package.zip"
PREFIX = "workzenX_Stage15_Final_Stakeholder_Decision_Package/"

REQUIRED = [
    "MASTER_INDEX.md",
    "FILE_MANIFEST.csv",
    "SHA256SUMS.txt",
    "validation/PACKAGE_VALIDATION.md",
    "decision-package/EXECUTIVE_ARCHITECTURE_DECISION_PACKAGE.md",
    "decision-package/STAKEHOLDER_DECISION_CHECKLIST.md",
    "decision-package/RECOMMENDED_TECHNOLOGY_STACK_DECISION.md",
    "decision-package/DETAILED_ENGINEERING_DESIGN_PLAN.md",
    "decision-package/PRODUCTION_DEVELOPMENT_READINESS_GATE.md",
    "decision-package/STRUCTURING_ARTIFACT_RESOLUTION.csv",
    "decision-package/ENTERPRISE_SCALABILITY_ARCHITECTURE.md",
    "decision-package/CAPACITY_AND_WORKLOAD_MODEL.md",
    "decision-package/PERFORMANCE_AND_LOAD_TEST_STRATEGY.md",
    "decision-package/TENANT_SCALING_AND_ISOLATION_STRATEGY.md",
    "decision-package/MODULAR_MONOLITH_TO_HYBRID_EVOLUTION_PLAN.md",
    "decision-package/UPDATED_NON_FUNCTIONAL_REQUIREMENT_REGISTER.md",
    "decision-registers/RECOMMENDED_STAKEHOLDER_DECISION_REGISTER.md",
    "decision-registers/PROPOSED_VS_APPROVED_DECISION_REGISTER.csv",
    "decision-registers/15_ARCHITECTURE_DECISION_RECORDS.md",
    "decision-registers/UPDATED_STAKEHOLDER_ARCHITECTURE_APPROVAL.md",
    "decision-registers/MULTI_BUSINESS_UNRESOLVED_DECISIONS.md",
    "decision-registers/CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md",
]


def main() -> None:
    errors = []
    if not ZIP_PATH.is_file():
        raise SystemExit(f"missing {ZIP_PATH}")
    with zipfile.ZipFile(ZIP_PATH) as archive:
        bad = archive.testzip()
        if bad:
            errors.append(f"corrupt member {bad}")
        names = set(archive.namelist())
        for relative in REQUIRED:
            if PREFIX + relative not in names:
                errors.append(f"missing {relative}")
        checksum_text = archive.read(PREFIX + "SHA256SUMS.txt").decode()
        manifest = list(csv.DictReader(archive.read(PREFIX + "FILE_MANIFEST.csv").decode().splitlines()))
        manifest_paths = {row["path"] for row in manifest}
        for line in checksum_text.splitlines():
            digest, relative = line.split("  ", 1)
            data = archive.read(PREFIX + relative)
            actual = hashlib.sha256(data).hexdigest()
            if actual != digest:
                errors.append(f"checksum mismatch {relative}")
            if relative != "FILE_MANIFEST.csv" and relative not in manifest_paths:
                errors.append(f"checksum path missing from manifest {relative}")
        for row in manifest:
            data = archive.read(PREFIX + row["path"])
            if hashlib.sha256(data).hexdigest() != row["sha256"]:
                errors.append(f"manifest mismatch {row['path']}")
            if str(len(data)) != row["bytes"]:
                errors.append(f"size mismatch {row['path']}")
        checklist = archive.read(PREFIX + "decision-package/STAKEHOLDER_DECISION_CHECKLIST.md").decode()
        if "Every row is unapproved" not in checklist:
            errors.append("checklist is not labeled unapproved")
        capacity = archive.read(PREFIX + "decision-package/CAPACITY_AND_WORKLOAD_MODEL.md").decode()
        if "No capacity result has been measured" not in capacity:
            errors.append("capacity model does not preserve the unmeasured status")
    result = {
        "ok": not errors,
        "archive": ZIP_PATH.name,
        "sha256": hashlib.sha256(ZIP_PATH.read_bytes()).hexdigest(),
        "bytes": ZIP_PATH.stat().st_size,
        "errors": errors,
    }
    print(json.dumps(result, indent=2))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
