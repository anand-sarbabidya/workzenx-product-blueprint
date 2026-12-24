#!/usr/bin/env python3
"""Build the Stage 15 consolidated audit archive."""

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
AUDIT = STAGE15 / "audit-export"
ROLLOUT = STRATEGY / "stage-14a-full-rollout"
AUTH = STRATEGY / "stage-14a-authoritative-specification"
STAGING = Path("/tmp/workzenx_stage15_audit")
ZIP_NAME = "workzenX_Stage15_Architecture_and_Solution_Audit.zip"

ROLLOUT_FILES = [
    "AUTHORITATIVE_FEATURE_RECORDS.json",
    "ORIGINAL_REQUIREMENT_CROSSWALK.csv",
    "STRUCTURED_SCREEN_AND_FIELD_CATALOG.csv",
    "FEATURE_DISPOSITION_REGISTER.csv",
    "CORRECTED_PERMISSION_CODE_REGISTER.csv",
    "RETAINED_DOMAIN_INVENTORY.csv",
    "RETAINED_MODULE_INVENTORY.csv",
    "RETAINED_SUBMODULE_INVENTORY.csv",
    "RETAINED_FEATURE_INVENTORY.csv",
    "RETAINED_MODULE_DEPENDENCY_BASELINE.csv",
    "CROSS_MODULE_DEPENDENCY_CONTRACTS.csv",
    "FUNCTIONAL_API_CONTRACTS.csv",
    "REMAINING_DECISION_AND_LIMITATION_REGISTER.md",
    "REQUIREMENT_CITATION_CORRECTION.md",
    "REQUIREMENT_CITATION_VALIDATION.json",
    "CROSS_DOCUMENT_CONSISTENCY_VALIDATION.json",
    "CROSS_DOCUMENT_CONSISTENCY_VALIDATION.md",
    "MASTER_FUNCTIONAL_SPECIFICATION.md",
    "MASTER_INDEX.md",
    "tools/validate_requirement_citations.py",
    "tools/validate_rollout.py",
    "tools/repair_requirement_citations.py",
]


def copy_file(src: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest)


def write_capability_proposals() -> None:
    records = json.loads((ROLLOUT / "AUTHORITATIVE_FEATURE_RECORDS.json").read_text())
    proposed = {
        "catalog_module_identifier": "reference",
        "publication_state": "select",
        "template_identifier": "reference",
        "business": "reference",
        "selected_module_identifiers": "list",
        "submodule_identifier": "reference",
        "action": "select",
        "restaurant_business_day": "reference",
        "open_check_status": "select",
        "category": "select",
        "title": "text",
        "description": "textarea",
        "site": "reference",
        "location": "reference",
        "request": "reference",
        "decision": "select",
        "rejection_reason_when_rejecting": "textarea",
        "work_order": "reference",
        "pass_or_rework": "select",
        "notes_when_rework": "textarea",
        "minutes": "textarea",
        "action_items": "list",
    }
    rows = []
    for record in records:
        if record.get("record_kind") == "canonical feature":
            continue
        for field in record.get("fields") or []:
            field_id = field.get("field_id", "")
            rows.append({
                "record_id": record["record_id"],
                "feature_name": record.get("feature_name", ""),
                "field_id": field_id,
                "display_label": field.get("display_label", ""),
                "recorded_type": field.get("data_type", ""),
                "proposed_logical_type": proposed[field_id],
                "historical_count_membership": "included in historical 1081",
                "canonical_1056_membership": "excluded from current canonical 1056",
                "approval_status": "proposed; not approved",
            })
    if len(rows) != 25:
        raise SystemExit(f"expected 25 capability fields, found {len(rows)}")
    path = AUDIT / "CAPABILITY_FIELD_TYPE_PROPOSALS.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_decision_register() -> None:
    rows = []
    decisions = [
        ("ADR-15-001", "architecture", "Modular monolith with background workers", "Microservices; hybrid service split", "recommended; not approved"),
        ("ADR-15-002", "architecture", "Shared database with tenant and business keys", "Database per tenant; schema per tenant", "recommended; not approved"),
        ("ADR-15-003", "architecture", "Application membership and authorization records", "External provider as source of business roles", "recommended; not approved"),
        ("ADR-15-004", "architecture", "In-process modules with catalog, entitlement, and activation", "Feature flags only; separately deployed modules", "recommended; not approved"),
        ("ADR-15-005", "architecture", "Shared versioned workflow runtime", "Embedded state machine; always latest definition", "recommended; not approved"),
        ("ADR-15-006", "architecture", "Transactional outbox and signed webhooks", "Publish inside the request; unsigned delivery", "recommended; not approved"),
        ("ADR-15-007", "architecture", "Same-transaction audit record", "Log file only", "recommended; not approved"),
        ("ADR-15-008", "architecture", "Business-scoped operational reports first", "Consolidated warehouse from the first release", "recommended; not approved"),
        ("ADR-15-009", "architecture", "Queue only supported offline actions", "Online only; last write wins", "recommended; not approved"),
        ("ADR-15-010", "architecture", "Resource API with explicit commands", "One operation per screen", "recommended; not approved"),
        ("ADR-15-011", "architecture", "Stack remains open; historical convention is a candidate", "Approve Laravel/React/Flutter now; approve prototype stack", "not selected"),
        ("ADR-15-012", "architecture", "Preserve MBD alternatives without approving them", "Approve Alternative A now; approve Alternative B now", "recommended; not approved"),
        ("MBD-001", "stakeholder", "Tenant is the customer isolation and membership boundary", "Tenant as contracting party; tenant as legal customer only", "recommended; not approved"),
        ("MBD-002", "stakeholder", "Business is the operating unit; legal entity is separate", "Business equals legal entity; business equals property", "recommended; not approved"),
        ("MBD-003", "stakeholder", "Tenant, business, and location; no required deeper hierarchy", "Mandatory parent-company hierarchy", "recommended; not approved"),
        ("MBD-004", "stakeholder", "Alternative A: separate membership and roles per business", "Alternative B: refuse a second membership", "recommended; not approved"),
        ("MBD-005", "stakeholder", "Operational masters stay business-owned unless a sharing rule is approved", "Tenant-wide shared masters by default", "recommended; not approved"),
        ("MBD-006", "stakeholder", "Several workflows per business; instance stays in one business", "One workflow per tenant; cross-business instance", "recommended; not approved"),
        ("MBD-007", "stakeholder", "Platform and business templates, with explicit upgrade", "Platform templates only; business templates only", "recommended; not approved"),
        ("MBD-008", "stakeholder", "Business reports by default; consolidated report only with a named grant", "Consolidated reporting without a separate grant", "recommended; not approved"),
        ("MBD-009", "stakeholder", "Tenant entitlement ceiling; business-level activation", "Tenant-wide activation; package-only activation", "recommended; not approved"),
        ("MBD-010", "stakeholder", "Optional industry templates; empty workspace remains valid", "Required industry defaults", "recommended; not approved"),
        ("AR-DEC-003", "architecture", "Do not enforce COMPANY as business scope until MBD-002 is decided", "Treat COMPANY as the current business", "recommended; not approved"),
        ("AR-DEC-004", "architecture", "No stack selected", "Historical Laravel/React/Flutter; prototype Next.js stack", "not selected"),
        ("AR-DEC-005", "stakeholder", "Meetings stay outside facility ownership; no new module number in this refinement", "Assign meetings to facility or hotel requests", "recommended; not approved"),
        ("AR-DEC-006", "architecture", "Propose audit.export separate from audit.view", "Reuse audit.view for export", "recommended; not approved"),
        ("GAP-0003", "policy", "Store provider reference; do not store raw card data", "Store card data in workzenX", "recommended; not approved"),
        ("GAP-0020", "policy", "Retain history; do not invent a retention period", "Delete history on deactivation", "recommended; not approved"),
        ("WFM-DEC-008", "jurisdiction", "Do not invent statutory formulas", "Adopt a single statutory formula now", "open; no formula proposed as law"),
    ]
    path = AUDIT / "PROPOSED_VS_APPROVED_DECISION_REGISTER.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=[
            "decision_id", "decision_class", "proposed_or_recommended_direction",
            "alternatives_preserved", "approval_status",
        ])
        writer.writeheader()
        for decision_id, decision_class, proposed, alternatives, status in decisions:
            writer.writerow({
                "decision_id": decision_id,
                "decision_class": decision_class,
                "proposed_or_recommended_direction": proposed,
                "alternatives_preserved": alternatives,
                "approval_status": status,
            })
            rows.append(decision_id)
    if len(rows) != len(set(rows)):
        raise SystemExit("duplicate decision ids")


def write_master_index() -> None:
    (AUDIT / "AUDIT_MASTER_INDEX.md").write_text(
        """# Stage 15 audit master index

Date: 2026-12-24
Status: Consolidated audit export. Not an approval.

## Latest authoritative documents

| Document | Path in this archive | Authority |
| --- | --- | --- |
| Current architecture status | `CURRENT_ARCHITECTURE_STATUS.md` | Audit status |
| Stage 15 architecture evaluation | `stage-15-architecture-evaluation/` | Latest architecture evaluation. Unapproved. |
| Research-driven refinement | `stage-15-architecture-evaluation/refinement/` | Latest solution recommendations. Unapproved. |
| Updated stakeholder approval request | `stage-15-architecture-evaluation/refinement/UPDATED_STAKEHOLDER_ARCHITECTURE_APPROVAL.md` | Current approval request. Not approved. |
| Stage 14A authoritative feature records | `stage-14a-verification/AUTHORITATIVE_FEATURE_RECORDS.json` | Latest functional baseline |
| Corrected requirement crosswalk | `stage-14a-verification/ORIGINAL_REQUIREMENT_CROSSWALK.csv` | Latest requirement citations |
| Canonical inventories | `stage-14a-verification/RETAINED_*_INVENTORY.csv` | Latest canonical scope |
| Dependency register | `stage-14a-verification/RETAINED_MODULE_DEPENDENCY_BASELINE.csv` | Latest dependency baseline |
| Field type reconciliation | `FIELD_TYPE_COUNT_RECONCILIATION.md` | Explains 1081 and 1056 without changing either measurement |
| Proposed versus approved decisions | `PROPOSED_VS_APPROVED_DECISION_REGISTER.csv` | All listed decisions remain unapproved |

## Proposed solution registers

- 16 blocking feature contracts: `stage-15-architecture-evaluation/refinement/PROPOSED_FEATURE_SPECIFICATION_ENHANCEMENTS/blocking/`
- 280 permissions, 280 API operations, 73 field lists, and 17 lifecycle models: `stage-15-architecture-evaluation/refinement/PROPOSED_SPECIFICATION_BACKLOG.csv`
- 1056 canonical unspecified field types: `stage-15-architecture-evaluation/refinement/PROPOSED_FIELD_TYPE_REGISTER.csv`
- 25 capability-contract unspecified field types: `CAPABILITY_FIELD_TYPE_PROPOSALS.csv`

## Architecture contents

Diagrams, logical data models, module boundaries, architecture decisions, technology evaluation, roadmap, and readiness assessments are in `stage-15-architecture-evaluation/` and `stage-15-architecture-evaluation/refinement/`.

## Superseded or non-authoritative material

- Earlier Stage 14A drafts, semantic-correction packages, and foundation packages are superseded by `stage-14a-full-rollout`. They are not the current baseline.
- `WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V4.md` is included only as a citation source for document-observation requirements. It is not the current master specification.
- `MASTER_FUNCTIONAL_SPECIFICATION.md` in the Stage 14A rollout is an index of the rollout. It is not the citation source for original requirements.
- The original Stage 15 approval document `18_STAKEHOLDER_ARCHITECTURE_APPROVAL.md` remains the evaluation approval request. The later refinement request is `UPDATED_STAKEHOLDER_ARCHITECTURE_APPROVAL.md`.
- Phase 0–5 research archives are referenced in `RESEARCH_REFERENCE_INDEX.md` and are not duplicated here.
- The Stage 13 prototype is not part of this architecture audit archive.

## Validation

Validation scripts and results are under `validation/`. File checksums are in `SHA256SUMS.txt`. The file list is in `FILE_MANIFEST.csv`.
"""
    )


def stage() -> None:
    if STAGING.exists():
        shutil.rmtree(STAGING)
    STAGING.mkdir(parents=True)
    write_capability_proposals()
    write_decision_register()
    write_master_index()

    for name in [
        "AUDIT_MASTER_INDEX.md",
        "CURRENT_ARCHITECTURE_STATUS.md",
        "PROPOSED_VS_APPROVED_DECISION_REGISTER.csv",
        "FIELD_TYPE_COUNT_RECONCILIATION.md",
        "CAPABILITY_FIELD_TYPE_PROPOSALS.csv",
        "RESEARCH_REFERENCE_INDEX.md",
    ]:
        copy_file(AUDIT / name, STAGING / name)

    shutil.copytree(
        STAGE15,
        STAGING / "stage-15-architecture-evaluation",
        ignore=shutil.ignore_patterns("audit-export", "__pycache__", "*.pyc"),
    )

    for relative in ROLLOUT_FILES:
        copy_file(ROLLOUT / relative, STAGING / "stage-14a-verification" / relative)

    crosswalk = list(csv.DictReader((ROLLOUT / "ORIGINAL_REQUIREMENT_CROSSWALK.csv").open()))
    for relative in sorted({row["specification_file"] for row in crosswalk}):
        source = ROOT / relative
        if not source.exists():
            raise SystemExit(f"missing citation source {relative}")
        copy_file(source, STAGING / "specification-references" / relative)

    prior = STRATEGY / "stage-14a-foundation-quality-control" / "CORRECTED_ORIGINAL_REQUIREMENT_CROSSWALK.csv"
    copy_file(prior, STAGING / "historical-references" / "CORRECTED_ORIGINAL_REQUIREMENT_CROSSWALK.csv")
    copy_file(
        AUTH / "CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md",
        STAGING / "historical-references" / "CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md",
    )

    validation = STAGING / "validation"
    validation.mkdir()
    for relative in [
        STAGE15 / "STAGE_15_VALIDATION.json",
        STAGE15 / "tools" / "validate_stage15.py",
        STAGE15 / "refinement" / "REFINEMENT_VALIDATION.json",
        STAGE15 / "refinement" / "tools" / "validate_refinement.py",
        ROLLOUT / "REQUIREMENT_CITATION_VALIDATION.json",
        ROLLOUT / "tools" / "validate_requirement_citations.py",
        ROLLOUT / "CROSS_DOCUMENT_CONSISTENCY_VALIDATION.json",
    ]:
        copy_file(relative, validation / relative.name)
    copy_file(AUDIT / "validate_audit_archive.py", validation / "validate_audit_archive.py")


def write_manifest_and_checksums(base: Path) -> None:
    files = sorted(path for path in base.rglob("*") if path.is_file() and path.name not in {"SHA256SUMS.txt", "FILE_MANIFEST.csv"})
    manifest_rows = []
    checksum_lines = []
    for path in files:
        relative = path.relative_to(base).as_posix()
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        manifest_rows.append({
            "path": relative,
            "bytes": str(path.stat().st_size),
            "sha256": digest,
        })
        checksum_lines.append(f"{digest}  {relative}")
    with (base / "FILE_MANIFEST.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "bytes", "sha256"])
        writer.writeheader()
        writer.writerows(manifest_rows)
    manifest_digest = hashlib.sha256((base / "FILE_MANIFEST.csv").read_bytes()).hexdigest()
    checksum_lines.append(f"{manifest_digest}  FILE_MANIFEST.csv")
    (base / "SHA256SUMS.txt").write_text("\n".join(checksum_lines) + "\n")


def zip_staging() -> Path:
    archive = Path("/tmp") / ZIP_NAME
    if archive.exists():
        archive.unlink()
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as handle:
        for path in sorted(STAGING.rglob("*")):
            if path.is_file():
                handle.write(path, path.relative_to(STAGING).as_posix())
    return archive


def main() -> None:
    stage()
    write_manifest_and_checksums(STAGING)
    archive = zip_staging()
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    print(json.dumps({
        "archive": str(archive),
        "sha256": digest,
        "bytes": archive.stat().st_size,
        "files": sum(1 for path in STAGING.rglob("*") if path.is_file()),
    }, indent=2))


if __name__ == "__main__":
    main()
