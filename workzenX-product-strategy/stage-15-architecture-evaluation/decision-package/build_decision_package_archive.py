#!/usr/bin/env python3
"""Package the existing Stage 15 stakeholder decision materials. Does not change source documents."""

from __future__ import annotations

import csv
import hashlib
import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STRATEGY = ROOT / "workzenX-product-strategy"
STAGE15 = STRATEGY / "stage-15-architecture-evaluation"
PACKAGE = STAGE15 / "decision-package"
STAGING = Path("/tmp/workzenx_stage15_final_decision_package")
ZIP_NAME = "workzenX_Stage15_Final_Stakeholder_Decision_Package.zip"

DECISION_FILES = [
    "EXECUTIVE_ARCHITECTURE_DECISION_PACKAGE.md",
    "STAKEHOLDER_DECISION_CHECKLIST.md",
    "RECOMMENDED_TECHNOLOGY_STACK_DECISION.md",
    "DETAILED_ENGINEERING_DESIGN_PLAN.md",
    "PRODUCTION_DEVELOPMENT_READINESS_GATE.md",
    "STRUCTURING_ARTIFACT_RESOLUTION.csv",
    "ENTERPRISE_SCALABILITY_ARCHITECTURE.md",
    "CAPACITY_AND_WORKLOAD_MODEL.md",
    "PERFORMANCE_AND_LOAD_TEST_STRATEGY.md",
    "TENANT_SCALING_AND_ISOLATION_STRATEGY.md",
    "MODULAR_MONOLITH_TO_HYBRID_EVOLUTION_PLAN.md",
    "UPDATED_NON_FUNCTIONAL_REQUIREMENT_REGISTER.md",
]

REGISTERS = [
    (STAGE15 / "15_ARCHITECTURE_DECISION_RECORDS.md", "decision-registers/15_ARCHITECTURE_DECISION_RECORDS.md"),
    (STAGE15 / "18_STAKEHOLDER_ARCHITECTURE_APPROVAL.md", "decision-registers/18_STAKEHOLDER_ARCHITECTURE_APPROVAL.md"),
    (STAGE15 / "14_TECHNOLOGY_STACK_RECOMMENDATION.md", "decision-registers/14_TECHNOLOGY_STACK_RECOMMENDATION.md"),
    (STAGE15 / "16_REMAINING_SPECIFICATION_CLOSURE_REGISTER.md", "decision-registers/16_REMAINING_SPECIFICATION_CLOSURE_REGISTER.md"),
    (STAGE15 / "12_NON_FUNCTIONAL_REQUIREMENTS.md", "decision-registers/12_NON_FUNCTIONAL_REQUIREMENTS.md"),
    (STAGE15 / "refinement" / "RECOMMENDED_STAKEHOLDER_DECISION_REGISTER.md", "decision-registers/RECOMMENDED_STAKEHOLDER_DECISION_REGISTER.md"),
    (STAGE15 / "refinement" / "UPDATED_STAKEHOLDER_ARCHITECTURE_APPROVAL.md", "decision-registers/UPDATED_STAKEHOLDER_ARCHITECTURE_APPROVAL.md"),
    (STAGE15 / "refinement" / "REMAINING_IMPLEMENTATION_READINESS_BACKLOG.md", "decision-registers/REMAINING_IMPLEMENTATION_READINESS_BACKLOG.md"),
    (STAGE15 / "audit-export" / "PROPOSED_VS_APPROVED_DECISION_REGISTER.csv", "decision-registers/PROPOSED_VS_APPROVED_DECISION_REGISTER.csv"),
    (STRATEGY / "advanced-research" / "28_TECHNICAL_DECISION_AND_TRADEOFF_REGISTER.md", "decision-registers/28_TECHNICAL_DECISION_AND_TRADEOFF_REGISTER.md"),
    (STRATEGY / "stage-14a-full-rollout" / "REMAINING_DECISION_AND_LIMITATION_REGISTER.md", "decision-registers/REMAINING_DECISION_AND_LIMITATION_REGISTER.md"),
    (STRATEGY / "stage-14a-authoritative-specification" / "CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md", "decision-registers/CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md"),
    (STRATEGY / "stage-14-production-specifications" / "16_STAKEHOLDER_DECISION_REGISTER.md", "decision-registers/16_STAKEHOLDER_DECISION_REGISTER.md"),
    (STRATEGY / "stage-14-production-specifications" / "11_NON_FUNCTIONAL_REQUIREMENTS.md", "decision-registers/stage-14_NON_FUNCTIONAL_REQUIREMENTS.md"),
    (ROOT / "workzenX-research" / "00_governance" / "mandates" / "MULTI_BUSINESS_UNRESOLVED_DECISIONS.md", "decision-registers/MULTI_BUSINESS_UNRESOLVED_DECISIONS.md"),
]


def copy_file(src: Path, dest: Path) -> None:
    if not src.is_file():
        raise SystemExit(f"missing source {src}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest)


def write_index() -> None:
    (STAGING / "MASTER_INDEX.md").write_text(
        """# Stage 15 final stakeholder decision package

Date: 2026-12-24
Status: Packaged for final stakeholder approval. No decision in this archive is approved.

This archive collects the existing decision documents. It does not regenerate research, architecture evaluation, or the functional specification. Production implementation does not start from this package.

## Decision documents

| Document | Path |
| --- | --- |
| Executive architecture decision package | `decision-package/EXECUTIVE_ARCHITECTURE_DECISION_PACKAGE.md` |
| Stakeholder decision checklist | `decision-package/STAKEHOLDER_DECISION_CHECKLIST.md` |
| Technology stack recommendation | `decision-package/RECOMMENDED_TECHNOLOGY_STACK_DECISION.md` |
| Detailed engineering design plan | `decision-package/DETAILED_ENGINEERING_DESIGN_PLAN.md` |
| Production development readiness gate | `decision-package/PRODUCTION_DEVELOPMENT_READINESS_GATE.md` |
| Structuring artifact resolution register | `decision-package/STRUCTURING_ARTIFACT_RESOLUTION.csv` |
| Enterprise scalability architecture | `decision-package/ENTERPRISE_SCALABILITY_ARCHITECTURE.md` |
| Capacity and workload model | `decision-package/CAPACITY_AND_WORKLOAD_MODEL.md` |
| Performance and load test strategy | `decision-package/PERFORMANCE_AND_LOAD_TEST_STRATEGY.md` |
| Tenant scaling and isolation strategy | `decision-package/TENANT_SCALING_AND_ISOLATION_STRATEGY.md` |
| Modular monolith to hybrid evolution plan | `decision-package/MODULAR_MONOLITH_TO_HYBRID_EVOLUTION_PLAN.md` |
| Updated non-functional requirements | `decision-package/UPDATED_NON_FUNCTIONAL_REQUIREMENT_REGISTER.md` |

## Proposed decision registers

The registers in `decision-registers/` are copies of the existing proposed and unresolved decision records. They remain unapproved.

## Integrity

- File list: `FILE_MANIFEST.csv`
- Checksums: `SHA256SUMS.txt`
- Validation scope: `validation/PACKAGE_VALIDATION.md`

## Stop condition

Stop for final stakeholder approval. Do not select the final architecture or start production implementation from this archive.
"""
    )
    (STAGING / "validation").mkdir(parents=True, exist_ok=True)
    (STAGING / "validation" / "PACKAGE_VALIDATION.md").write_text(
        """# Package validation scope

Date: 2026-12-24
Status: Archive validation only. Not an approval.

The archive is valid when:

- Every required decision document is present.
- Every included decision register is present.
- `FILE_MANIFEST.csv` and `SHA256SUMS.txt` match the packaged files.
- `unzip -t` succeeds.
- Source research and specification files are unchanged by packaging.

This validation does not approve architecture, stack, capacity, or business decisions.
"""
    )


def stage() -> None:
    if STAGING.exists():
        shutil.rmtree(STAGING)
    STAGING.mkdir(parents=True)
    write_index()
    for name in DECISION_FILES:
        copy_file(PACKAGE / name, STAGING / "decision-package" / name)
    for src, relative in REGISTERS:
        copy_file(src, STAGING / relative)


def write_manifest_and_checksums() -> None:
    files = sorted(
        path
        for path in STAGING.rglob("*")
        if path.is_file() and path.name not in {"SHA256SUMS.txt", "FILE_MANIFEST.csv"}
    )
    rows = []
    lines = []
    for path in files:
        relative = path.relative_to(STAGING).as_posix()
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        rows.append({"path": relative, "bytes": str(path.stat().st_size), "sha256": digest})
        lines.append(f"{digest}  {relative}")
    with (STAGING / "FILE_MANIFEST.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "bytes", "sha256"])
        writer.writeheader()
        writer.writerows(rows)
    manifest_digest = hashlib.sha256((STAGING / "FILE_MANIFEST.csv").read_bytes()).hexdigest()
    lines.append(f"{manifest_digest}  FILE_MANIFEST.csv")
    (STAGING / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n")


def zip_staging() -> Path:
    archive = Path("/tmp") / ZIP_NAME
    if archive.exists():
        archive.unlink()
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as handle:
        for path in sorted(STAGING.rglob("*")):
            if path.is_file():
                handle.write(path, Path(ZIP_NAME.removesuffix(".zip")) / path.relative_to(STAGING))
    return archive


def main() -> None:
    stage()
    write_manifest_and_checksums()
    archive = zip_staging()
    print(json.dumps({
        "archive": str(archive),
        "sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
        "bytes": archive.stat().st_size,
        "files": sum(1 for path in STAGING.rglob("*") if path.is_file()),
    }, indent=2))


if __name__ == "__main__":
    main()
