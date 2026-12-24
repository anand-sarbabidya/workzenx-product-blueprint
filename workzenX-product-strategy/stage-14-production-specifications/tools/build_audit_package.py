#!/usr/bin/env python3
"""Build the deferral justification register and the Stage 14 audit ZIP.

Does not regenerate Stage 14 specifications.
"""

from __future__ import annotations

import csv
import hashlib
import shutil
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STAGE = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "exports"
ZIP_NAME = "workzenX_Stage14_Production_Specification_Audit.zip"
ARCHIVE_ROOT = "workzenX_Stage14_Production_Specification_Audit"

import sys

sys.path.insert(0, str(STAGE / "tools"))
from module_contracts import CONTRACTS

REQUIRED_BY = defaultdict(set)
for line in (ROOT / "workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md").read_text().splitlines():
    if line.startswith("| DEP-"):
        cols = [part.strip() for part in line.strip("|").split("|")]
        if cols[3] == "required":
            REQUIRED_BY[cols[2]].add(cols[1])


def yn_architecture(module_id: str, status: str) -> str:
    text = CONTRACTS[module_id]["limitations"] + " " + CONTRACTS[module_id]["decisions"]
    if status == "Deferred":
        return "No. Deferral is a catalog coverage decision, not an architecture approval."
    if "AR-DEC-004" in text or "architecture" in text.lower() or module_id in {"MOD-048", "MOD-054", "MOD-058", "MOD-059"}:
        return "Yes"
    return "No"


def yn_jurisdiction(module_id: str, status: str) -> str:
    text = CONTRACTS[module_id]["limitations"] + " " + CONTRACTS[module_id]["decisions"] + " " + CONTRACTS[module_id]["rules"]
    if status == "Jurisdiction-dependent" or any(token in text for token in ["WFM-DEC-008", "GAP-0018", "jurisdiction", "tax", "statutory", "fiscal"]):
        return "Yes"
    return "No"


def yn_stakeholder(module_id: str, status: str) -> str:
    decisions = CONTRACTS[module_id]["decisions"]
    if status in {"Decision-dependent", "Specified with open limitation", "Jurisdiction-dependent"} and decisions:
        return "Yes"
    if status == "Deferred":
        return "Yes. Confirm whether the deferred catalog coverage should remain deferred."
    return "No"


def missing_components(status: str, module_id: str, coverage: str) -> str:
    contract = CONTRACTS[module_id]
    if status == "Deferred":
        return (
            f"Full production specification for catalog coverage '{coverage}'. "
            "A minimum operating contract is recorded. Detailed field, state, and acceptance closure for this coverage class is not complete."
        )
    if status == "Decision-dependent":
        return f"A closable operating rule that depends on an open decision. Open decisions: {contract['decisions']}."
    if status == "Jurisdiction-dependent":
        return "Jurisdiction tax, fiscal, or statutory rule. Display and posting rules are recorded. The jurisdiction rule is not written."
    return f"Closure of the named limitation: {contract['limitations']} Open decisions: {contract['decisions'] or 'shared MBD set'}."


def evidence_sufficient(status: str) -> str:
    if status == "Deferred":
        return "No. Existing evidence supports the minimum contract only. It does not complete the deferred specification."
    if status == "Jurisdiction-dependent":
        return "No. Jurisdiction rules are not in the existing evidence and were not invented."
    if status == "Decision-dependent":
        return "No. The open decision is required before the specification can be closed."
    return "No. Existing evidence is sufficient to keep the limitation labeled. It is not sufficient to close the limitation."


def next_action(status: str, module_id: str) -> str:
    if status == "Deferred":
        return "Keep the minimum contract. Specify the deferred coverage only after review confirms it is in scope."
    if status == "Decision-dependent":
        return f"Obtain the stakeholder decision for {CONTRACTS[module_id]['decisions']} before closing the specification."
    if status == "Jurisdiction-dependent":
        return "Name the jurisdiction, then write the tax or fiscal rule. Do not invent the rule."
    return f"Resolve the open limitation and decisions: {CONTRACTS[module_id]['limitations']}"


def blocks(module_id: str) -> str:
    dependents = sorted(REQUIRED_BY.get(module_id, []))
    if not dependents:
        return "No. No other module records a required dependency on this module."
    return "Yes. Required by " + ", ".join(dependents) + "."


def build_register() -> Path:
    rows_in = list(csv.DictReader((STAGE / "18_PRODUCTION_REQUIREMENT_TRACEABILITY.csv").open()))
    out_rows = []
    for row in rows_in:
        if row["record_type"] not in {"module", "feature"}:
            continue
        if row["specification_status"] == "Functionally specified for review":
            continue
        module_id = row["record_id"] if row["record_type"] == "module" else None
        if row["record_type"] == "feature":
            # feature ids are FEAT-xxxxx; module is in the traceability file? not stored. Read feature register.
            pass
        out_rows.append(row)

    features = {
        row["feature_id"]: row
        for row in csv.DictReader((STAGE / "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv").open())
    }
    register = []
    for row in out_rows:
        if row["record_type"] == "module":
            module_id = row["record_id"]
            name = row["name"]
        else:
            module_id = features[row["record_id"]]["module_id"]
            name = row["name"]
        status = row["specification_status"]
        register.append({
            "record_type": row["record_type"],
            "record_id": row["record_id"],
            "name": name,
            "module_id": module_id,
            "catalog_coverage": row["catalog_coverage"],
            "current_specification_status": status,
            "exact_missing_specification_components": missing_components(status, module_id, row["catalog_coverage"]),
            "reason_for_deferral_or_limitation": CONTRACTS[module_id]["limitations"],
            "stakeholder_input_required": yn_stakeholder(module_id, status),
            "architecture_approval_required": yn_architecture(module_id, status),
            "jurisdiction_research_required": yn_jurisdiction(module_id, status),
            "existing_evidence_sufficient_to_complete_specification": evidence_sufficient(status),
            "recommended_next_action": next_action(status, module_id),
            "blocks_dependent_modules": blocks(module_id),
            "specification_file": row["specification_file"],
            "specification_section": row["specification_section"],
            "completion_note": "A file and section reference is traceability only. It does not mark this record complete.",
        })
    path = STAGE / "22_DEFERRAL_JUSTIFICATION_REGISTER.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(register[0].keys()))
        writer.writeheader()
        writer.writerows(register)
    return path


def write_classification_note() -> Path:
    path = STAGE / "23_CLASSIFICATION_DIFFERENCE_NOTE.md"
    path.write_text(
        """# Classification difference note

Date: 2026-12-24
Status: Audit explanation. Stage 15 is not started.

## Previous Fully specified

The previous semantic coverage register used Fully specified for 151 original requirements. That classification meant the earlier Stages 8 to 12 review found the obligation specified in the documentation then under review. It was not a Stage 14 completion decision, not an implementation result, and not production approval.

## Current Functionally specified for review

Stage 14 uses Functionally specified for review. That classification means the Stage 14 package records operating behavior, refusal, permission, and acceptance, and the review did not find an open decision that blocks that behavior. It is a review classification. It is not marked complete. It is not implemented. It is not production-ready.

## Why the counts differ

The two classifications use different tests and different dates. A previous Fully specified row was reassessed for Stage 14. It was not copied forward as completion.

Of the 151 requirements previously marked Fully specified:

- 131 are now Functionally specified for review.
- 20 are now Specified with open limitation.

Of the requirements now marked Functionally specified for review, only 131 were previously Fully specified. The others were previously Referenced, Partially specified, Specified with open limitation, Proposed, Awaiting stakeholder clarification, or Conflicting and unresolved.

## Reference is not completion

A requirement is not complete merely because `02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv` names a file and section. The reference is the place a reviewer must read. Completion requires the cited section to specify the obligation, including refusal, permission, and acceptance, and requires open decisions to be closed. Records that are not Functionally specified for review are listed in `22_DEFERRAL_JUSTIFICATION_REGISTER.csv`.
"""
    )
    return path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def copy_tree(src: Path, dest: Path):
    if src.is_dir():
        shutil.copytree(src, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)


def main():
    register = build_register()
    note = write_classification_note()
    staging = ROOT / ".audit-stage14"
    if staging.exists():
        shutil.rmtree(staging)
    root = staging / ARCHIVE_ROOT
    root.mkdir(parents=True)

    copy_tree(STAGE, root / "01_stage14_specification_directory")
    copies = {
        "02_original_requirement_register/02_ORIGINAL_REQUIREMENT_REGISTER.csv": ROOT / "workzenX-product-strategy/advanced-research/02_ORIGINAL_REQUIREMENT_REGISTER.csv",
        "03_previous_semantic_coverage/26_SEMANTIC_COVERAGE_REGISTER.csv": ROOT / "workzenX-product-strategy/advanced-research/26_SEMANTIC_COVERAGE_REGISTER.csv",
        "03_previous_semantic_coverage/26_SEMANTIC_COVERAGE_NOTE.md": ROOT / "workzenX-product-strategy/advanced-research/26_SEMANTIC_COVERAGE_NOTE.md",
        "04_current_requirement_completion/02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv": STAGE / "02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv",
        "05_module_submodule_feature_specifications/FEATURE_BEHAVIOR_REGISTER.csv": STAGE / "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv",
        "05_module_submodule_feature_specifications/18_PRODUCTION_REQUIREMENT_TRACEABILITY.csv": STAGE / "18_PRODUCTION_REQUIREMENT_TRACEABILITY.csv",
        "18_historical_baseline/canonical.json": ROOT / "prototype/lib/sim/canonical.json",
        "18_historical_baseline/17_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V2.md": ROOT / "workzenX-product-strategy/advanced-research/17_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V2.md",
        "18_historical_baseline/DEPENDENCY_REGISTER.md": ROOT / "workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md",
        "18_historical_baseline/OUTSTANDING_DECISION_REGISTER.md": ROOT / "workzenX-research/04_module_specifications/OUTSTANDING_DECISION_REGISTER.md",
        "18_historical_baseline/MULTI_BUSINESS_UNRESOLVED_DECISIONS.md": ROOT / "workzenX-research/00_governance/mandates/MULTI_BUSINESS_UNRESOLVED_DECISIONS.md",
        "18_historical_baseline/12_CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md": ROOT / "workzenX-product-strategy/stage-7-reconciliation-prototype-plan/12_CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md",
        "18_historical_baseline/REVISED_MASTER_DOMAIN_AND_MODULE_CATALOG.md": ROOT / "workzenX-research/03_product_taxonomy/REVISED_MASTER_DOMAIN_AND_MODULE_CATALOG.md",
        "18_historical_baseline/WORKZENX_TECHNICAL_DIRECTION_V1.md": ROOT / "workzenX-product-strategy/advanced-research/WORKZENX_TECHNICAL_DIRECTION_V1.md",
        "18_historical_baseline/stage-13-05_QA_REPORT.md": ROOT / "workzenX-product-strategy/stage-13/05_QA_REPORT.md",
        "18_historical_baseline/stage-13-04_LIMITATIONS.md": ROOT / "workzenX-product-strategy/stage-13/04_LIMITATIONS.md",
        "18_historical_baseline/WorkzenX_Actor_Wise_Structured_Functionality_Guide.pdf": ROOT / "workzenX-product-strategy/advanced-research/source/WorkzenX_Actor_Wise_Structured_Functionality_Guide.pdf",
    }
    for rel, src in copies.items():
        if not src.exists():
            raise SystemExit(f"Missing source {src}")
        copy_tree(src, root / rel)
    copy_tree(STAGE / "03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS", root / "05_module_submodule_feature_specifications/03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS")
    copy_tree(STAGE / "04_ACTOR_WISE_SPECIFICATIONS", root / "06_actor_wise_specifications")
    copy_tree(STAGE / "05_SCREEN_AND_FIELD_SPECIFICATIONS", root / "07_screen_and_field_specifications")
    copy_tree(STAGE / "08_API_FUNCTIONAL_CONTRACTS", root / "08_api_and_integration_contracts/08_API_FUNCTIONAL_CONTRACTS")
    copy_tree(STAGE / "09_INTEGRATION_CONTRACTS", root / "08_api_and_integration_contracts/09_INTEGRATION_CONTRACTS")
    copy_tree(STAGE / "06_LOGICAL_DATA_REQUIREMENTS", root / "09_logical_data_requirements")
    copy_tree(STAGE / "07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS", root / "10_workflow_state_transition_specifications")
    copy_tree(STAGE / "10_PERMISSION_AND_DATA_SCOPE_MATRIX.csv", root / "11_permissions_and_data_scope/10_PERMISSION_AND_DATA_SCOPE_MATRIX.csv")
    copy_tree(STAGE / "11_NON_FUNCTIONAL_REQUIREMENTS.md", root / "12_non_functional_requirements/11_NON_FUNCTIONAL_REQUIREMENTS.md")
    copy_tree(STAGE / "14_ACCEPTANCE_TEST_SPECIFICATIONS", root / "13_acceptance_test_specifications")
    copy_tree(STAGE / "19_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V3.md", root / "14_master_functional_specification_v3/19_WORKZENX_MASTER_FUNCTIONAL_SPECIFICATION_V3.md")
    copy_tree(STAGE / "16_STAKEHOLDER_DECISION_REGISTER.md", root / "15_controlled_change_and_decision_registers/16_STAKEHOLDER_DECISION_REGISTER.md")
    copy_tree(STAGE / "17_CONTROLLED_REQUIREMENT_CHANGES.md", root / "15_controlled_change_and_decision_registers/17_CONTROLLED_REQUIREMENT_CHANGES.md")
    copy_tree(STAGE / "21_ARCHITECTURE_READINESS_ASSESSMENT.md", root / "16_architecture_readiness/21_ARCHITECTURE_READINESS_ASSESSMENT.md")
    copy_tree(STAGE / "tools", root / "17_validation/tools")
    copy_tree(STAGE / "checkpoints", root / "17_validation/checkpoints")
    copy_tree(register, root / "19_deferral_justification/22_DEFERRAL_JUSTIFICATION_REGISTER.csv")
    copy_tree(note, root / "19_deferral_justification/23_CLASSIFICATION_DIFFERENCE_NOTE.md")

    files = sorted(path for path in root.rglob("*") if path.is_file())
    checksum_lines = []
    manifest = [
        "# Stage 14 audit manifest",
        "",
        "Archive: workzenX_Stage14_Production_Specification_Audit.zip",
        "Date: 2026-12-24",
        "Stage 15: not started.",
        "Existing Stage 14 specifications were packaged. They were not regenerated for this archive.",
        "A file and section reference does not mark a requirement complete.",
        "",
        f"Files: {len(files)}",
        "",
    ]
    for path in files:
        rel = path.relative_to(root).as_posix()
        digest = sha256(path)
        checksum_lines.append(f"{digest}  {rel}")
        manifest.append(f"- `{rel}`")
    (root / "MANIFEST.md").write_text("\n".join(manifest) + "\n")
    (root / "SHA256SUMS.txt").write_text("\n".join(checksum_lines) + "\n")

    OUT_DIR.mkdir(exist_ok=True)
    zip_path = ROOT / ZIP_NAME
    export_path = OUT_DIR / ZIP_NAME
    for target in (zip_path, export_path):
        if target.exists():
            target.unlink()
        with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(root.rglob("*")):
                if path.is_file():
                    archive.write(path, path.relative_to(staging).as_posix())
    shutil.rmtree(staging)
    rows = list(csv.DictReader(register.open()))
    print(f"register_rows {len(rows)}")
    print(f"zip {zip_path} {zip_path.stat().st_size}")
    print(f"sha256 {sha256(zip_path)}")


if __name__ == "__main__":
    main()
