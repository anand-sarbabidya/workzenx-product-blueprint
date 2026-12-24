#!/usr/bin/env python3
"""Write rollout narrative deliverables from the authoritative records.

This script counts and cites existing records. It does not add feature behavior.
"""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def main() -> None:
    records = json.loads((OUT / "AUTHORITATIVE_FEATURE_RECORDS.json").read_text())
    canonical = [item for item in records if item["record_id"].startswith("FEAT-")]
    capabilities = [item for item in records if item["record_id"].startswith("S14A-CAP-")]
    dimensions = list(csv.DictReader((OUT / "FEATURE_QUALITY_DIMENSION_REGISTER.csv").open()))
    requirements = list(csv.DictReader((OUT / "ORIGINAL_REQUIREMENT_CROSSWALK.csv").open()))
    sources = Counter(item["source_class"] for item in canonical)
    unnamed_permission = sum(1 for item in canonical if item["permission_code"] == "not named in reviewed sources")
    unnamed_api = sum(1 for item in canonical if item["api_request"].startswith("Functional API operation identifier is not named"))
    unnamed_fields = sum(1 for item in canonical if item["fields"][0]["field_id"] == "inputs_not_named")
    unnamed_state = sum(1 for item in canonical if item["lifecycle_states"].startswith("No lifecycle"))
    validation_path = OUT / "CROSS_DOCUMENT_CONSISTENCY_VALIDATION.json"
    validation = json.loads(validation_path.read_text()) if validation_path.exists() else {"ok": False}

    master = f"""# workzenX master functional specification

Date: 2026-12-24
Status: Stage 14A full rollout for review. Not stakeholder approval. Stage 15 is not authorized.

## Authority

`AUTHORITATIVE_FEATURE_RECORDS.json` is the single structured source for each canonical feature and each additional capability contract.

Module specifications, submodule specifications, the authorization matrix, the field catalog, the workflow register, API contracts, acceptance criteria, dependency contracts, and the quality-dimension register are rendered from those records. They are not separately authored.

A populated record does not establish semantic completeness. Approved requirements, proposed product designs, and unresolved decisions remain distinguished on each record.

## Retained baseline

- Domains: 10
- Modules: 59
- Submodules: 86
- Canonical features: {len(canonical)}
- Additional capability contracts: {len(capabilities)}
- Original requirements: {len(requirements)}

Historical research, earlier Stage 14A packages, and open stakeholder decisions remain evidence. They are not rewritten by this rollout.

## How a feature is specified

Each record stores module and submodule identifiers, actor, permission code, a separate data scope, structured fields, business rules, validation, lifecycle statement, functional API behavior, failure and recovery, audit, acceptance, evidence, and limitations.

Permission text is not copied into data scope. Allowed scopes are platform, tenant, business, site, team, assigned record, and own record. Where an earlier reviewed source used a combined or caller-specific scope, the record uses an explicitly named alternative: own record or assigned record, caller scope, configured scope, or tenant or site.

## Source classes

- Reviewed foundation records: {sources.get('reviewed foundation record', 0)}
- Reviewed prior operational contracts: {sources.get('reviewed prior operational contract', 0)}
- Submodule research and acceptance criteria: {sources.get('submodule research and acceptance criterion', 0)}

Prior contract detail is preserved. Research-only records copy the functional requirement, acceptance criterion, and submodule statements. They do not invent a permission code, API operation, or state transition from the feature name.

## Recorded limitations

- Permission not named in the reviewed sources: {unnamed_permission} canonical features
- Functional API operation identifier not named: {unnamed_api} canonical features
- Field list not named: {unnamed_fields} canonical features
- Lifecycle state name not recorded: {unnamed_state} canonical features

These limitations remain open. Filling a catalog cell with a proposed design was not used to close them.

## Open decisions

MBD-004 remains open. Alternative A stores membership in each business and assigns roles separately. Alternative B refuses a second membership until the stakeholder decides. Temporary demonstration refusal is not proposed production behavior. FEAT-00230 records both alternatives in the business rule, validation, stored-record statement, and API response.

Other decisions that remain open include MBD-001 through MBD-010, HRS-DEC-001 through HRS-DEC-005, PX-LIM-006, WFM-DEC-008, AR-DEC-003, AR-DEC-004, AR-DEC-005, AR-DEC-006, GAP-0018, GAP-0020, and GAP-0022. Unaffected specifications continue.

## Reading order

1. This master specification
2. `AUTHORITATIVE_FEATURE_RECORDS.json`
3. `MODULE_AND_SUBMODULE_SPECIFICATIONS/` and `SUBMODULE_SPECIFICATIONS/`
4. Authorization, field, workflow, API, and acceptance catalogs
5. `ORIGINAL_REQUIREMENT_CROSSWALK.csv`
6. `REMAINING_DECISION_AND_LIMITATION_REGISTER.md`
7. `STAGE_14A_COMPLETION_ASSESSMENT.md`
8. `STAGE_15_ARCHITECTURE_READINESS_ASSESSMENT.md`
"""
    (OUT / "MASTER_FUNCTIONAL_SPECIFICATION.md").write_text(master)

    completion = f"""# Stage 14A completion assessment

Date: 2026-12-24
Status: Full Stage 14A rollout submitted for review. Stage 15 is not authorized.

## What this rollout completed

The accepted single-source method was applied to all 443 canonical features and the nine additional capability contracts. Foundation schema refinements were applied before the records were saved:

- Canonical module and submodule identifiers are stored on every canonical record.
- Permission codes and data scopes are separate fields.
- Inputs are structured field objects with identifier, label, type, required condition, validation, default, visibility, and source status.
- MBD-004 is stated as two unapproved alternatives. Temporary demonstration refusal is not represented as the production rule.
- Consistency validation checks these rules on the records and the derived catalogs.

## What this rollout does not claim

A saved record is not semantic completeness and is not product approval.

| Source class | Canonical features |
| --- | --- |
| Reviewed foundation record | {sources.get('reviewed foundation record', 0)} |
| Reviewed prior operational contract | {sources.get('reviewed prior operational contract', 0)} |
| Submodule research and acceptance criterion | {sources.get('submodule research and acceptance criterion', 0)} |

| Limitation still recorded | Canonical features |
| --- | --- |
| Permission not named in the reviewed sources | {unnamed_permission} |
| Functional API operation not named | {unnamed_api} |
| Field list not named | {unnamed_fields} |
| Lifecycle state name not recorded | {unnamed_state} |

Quality-dimension rows: {len(dimensions)}. Structural validation result: {'pass' if validation.get('ok') else 'fail'}.

## Tranches

Checkpoints are in `checkpoints/TRANCHE_1.md` through `checkpoints/TRANCHE_8.md`. Each tranche kept one authoritative record per feature and rendered the catalogs from those records.

## Stop

Stage 15 architecture selection, prototype redesign, and production implementation are not started.
"""
    (OUT / "STAGE_14A_COMPLETION_ASSESSMENT.md").write_text(completion)

    readiness = """# Stage 15 architecture readiness assessment

Date: 2026-12-24
Status: Assessment only. Stage 15 is not authorized.

## Ready inputs

The functional baseline retains 10 domains, 59 modules, 86 submodules, 443 canonical features, 500 original requirements, and nine capability contracts. Each canonical feature has one authoritative structured record. Derived catalogs agree with those records when the consistency validation passes.

## Not ready for architecture selection

- Stakeholder decisions remain open, including MBD-004 membership, MBD-005 shared master data, MBD-008 consolidated reporting, and AR-DEC-005 meeting ownership.
- Architecture decisions remain open, including AR-DEC-003 COMPANY scope enforcement, AR-DEC-004 technology stack, and AR-DEC-006 audit export permission.
- Jurisdiction items remain open, including WFM-DEC-008 payroll formulas and unresolved tax or fiscal rules.
- Many research-only features still lack a named permission, field list, API operation, or lifecycle state. Those gaps are recorded. They are not closed by invented detail.
- Proposed permissions and proposed field types are unapproved.

## Assessment

Stage 14A has a reviewable functional specification package. It is not an architecture selection, and it does not authorize implementation. Stage 15 may start only after separate authorization.

No production implementation, prototype redesign, screenshot, or video is part of this delivery.
"""
    (OUT / "STAGE_15_ARCHITECTURE_READINESS_ASSESSMENT.md").write_text(readiness)

    index = """# Stage 14A full rollout master index

Date: 2026-12-24
Stage 15 is not authorized.

| Deliverable | Path |
| --- | --- |
| Authoritative structured feature dataset | `AUTHORITATIVE_FEATURE_RECORDS.json` |
| Master functional specification | `MASTER_FUNCTIONAL_SPECIFICATION.md` |
| Module specifications | `MODULE_AND_SUBMODULE_SPECIFICATIONS/` |
| Submodule specifications | `SUBMODULE_SPECIFICATIONS/` |
| Actor and authorization matrix | `ACTOR_AND_AUTHORIZATION_MATRIX.csv` |
| Structured screen and field catalog | `STRUCTURED_SCREEN_AND_FIELD_CATALOG.csv` |
| Workflow and transition register | `WORKFLOW_AND_TRANSITION_REGISTER.csv` |
| Functional API contracts | `FUNCTIONAL_API_CONTRACTS.csv` |
| Acceptance criteria | `ACCEPTANCE_CRITERIA.csv` |
| Cross-module dependency contracts | `CROSS_MODULE_DEPENDENCY_CONTRACTS.csv` |
| Original requirement crosswalk | `ORIGINAL_REQUIREMENT_CROSSWALK.csv` |
| Remaining decision and limitation register | `REMAINING_DECISION_AND_LIMITATION_REGISTER.md` |
| Cross-document consistency validation | `CROSS_DOCUMENT_CONSISTENCY_VALIDATION.md` |
| Stage 14A completion assessment | `STAGE_14A_COMPLETION_ASSESSMENT.md` |
| Stage 15 architecture readiness assessment | `STAGE_15_ARCHITECTURE_READINESS_ASSESSMENT.md` |
| Retained domain, module, submodule, and feature inventories | `RETAINED_*_INVENTORY.csv` |
| File manifest | `FILE_MANIFEST.txt` |
| Checksums | `SHA256SUMS` |
"""
    (OUT / "MASTER_INDEX.md").write_text(index)

    readme = """# Stage 14A authoritative specification rollout

This directory is the Stage 14A functional specification package. It is not an implementation and it does not authorize Stage 15.

Read `MASTER_INDEX.md` first. The authoritative source is `AUTHORITATIVE_FEATURE_RECORDS.json`. Derived catalogs are rendered by `tools/build_authoritative_rollout.py` and checked by `tools/validate_rollout.py`.

```bash
python3 tools/build_authoritative_rollout.py
python3 tools/validate_rollout.py
python3 tools/write_rollout_delivery.py
```

The scripts structure, render, and validate reviewed text. They do not invent feature behavior from feature titles.
"""
    (OUT / "README.md").write_text(readme)

    register = OUT / "REMAINING_DECISION_AND_LIMITATION_REGISTER.md"
    register_text = register.read_text()
    marker = "\n## Recorded specification limitations\n"
    if marker in register_text:
        register_text = register_text.split(marker, 1)[0].rstrip() + "\n"
    register_text += (
        marker
        + "\nThese limitations are recorded on the authoritative feature records. They are not closed by a populated catalog.\n\n"
        + f"- Permission not named in the reviewed sources: {unnamed_permission} canonical features.\n"
        + f"- Functional API operation identifier not named: {unnamed_api} canonical features.\n"
        + f"- Field list not named: {unnamed_fields} canonical features.\n"
        + f"- Lifecycle state name not recorded: {unnamed_state} canonical features.\n"
        + "- Proposed permissions, proposed field types, and capability designs remain unapproved.\n"
    )
    register.write_text(register_text)

    files = sorted(
        path for path in OUT.rglob("*")
        if path.is_file() and path.name not in {"FILE_MANIFEST.txt", "SHA256SUMS"} and "__pycache__" not in path.parts
    )
    manifest = ["Stage 14A full rollout file manifest", ""]
    sums = []
    for path in files:
        relative = path.relative_to(OUT).as_posix()
        manifest.append(relative)
        sums.append(f"{sha256(path)}  {relative}")
    (OUT / "FILE_MANIFEST.txt").write_text("\n".join(manifest) + "\n")
    sums.append(f"{sha256(OUT / 'FILE_MANIFEST.txt')}  FILE_MANIFEST.txt")
    (OUT / "SHA256SUMS").write_text("\n".join(sums) + "\n")


if __name__ == "__main__":
    main()
