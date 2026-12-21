#!/usr/bin/env python3
"""Apply Phase 1 preflight data corrections. Does not close Phase 1."""

from __future__ import annotations

import csv
import subprocess
from pathlib import Path

ROOT = Path("/agent/repos/tmp-7f18b78bb420240f/workzenX-research")
DATA = ROOT / "data"
REPO = Path("/agent/repos/tmp-7f18b78bb420240f")


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def write_rows(path: Path, headers: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in headers})


def restore_mandate() -> None:
    historical = subprocess.check_output(
        ["git", "-C", str(REPO), "show", "d003df1:workzenX-research/data/mandate_coverage.csv"],
        text=True,
    )
    historical_rows = list(csv.DictReader(historical.splitlines()))
    current_headers, current_rows = read_rows(DATA / "mandate_coverage.csv")
    current_by_id = {row["mandate_item_id"]: row for row in current_rows}
    restored = []
    for row in historical_rows:
        item_id = row["mandate_item_id"]
        if item_id in current_by_id and item_id < "MITEM-0104":
            # Preserve legitimate Phase 1 updates already present in the current file.
            restored.append(current_by_id[item_id])
            continue
        note = row.get("approved_changes_or_limitations", "")
        if item_id == "MITEM-0104":
            note = (
                "B-1.3 recorded provisional property types and segments; B-1.4 recorded representative "
                "regional requirement patterns. Coverage is not exhaustive. Restored after the B-1.4 truncation."
            )
        elif item_id == "MITEM-0106":
            note = (
                "DEC-003/016. Phase 1 discovery exceeded the planning minima. Minima are not stopping criteria "
                "and do not complete competitor investigation."
            )
        elif item_id == "MITEM-0126":
            note = "Phase 1 Batch B-1.1 authorized and executed after Phase 0 closure. Obligation retained."
        row["approved_changes_or_limitations"] = note
        restored.append(row)
    write_rows(DATA / "mandate_coverage.csv", current_headers, restored)


def append_csv(path: Path, new_rows: list[dict[str, str]]) -> None:
    headers, rows = read_rows(path)
    existing = {tuple(row.get(headers[0], "") for _ in [0]) for row in rows}
    id_field = headers[0]
    known = {row[id_field] for row in rows}
    for row in new_rows:
        if row[id_field] in known:
            continue
        rows.append(row)
    write_rows(path, headers, rows)


def update_atomize() -> None:
    sources = [
        {
            "source_id": "SRC-000357",
            "company_name": "Mews",
            "product_name": "Atomize RMS by Mews",
            "source_title": "Atomize RMS by Mews help article",
            "source_url": "https://help.mews.com/s/article/Atomize-RMS-by-Mews?language=en_US",
            "source_type": "official help article",
            "publication_or_update_date": "",
            "access_date": "2026-12-21",
            "relevant_module_or_feature": "Phase 1 identity correction",
            "evidence_summary": (
                "Rendered official article says Atomize RMS by Mews is the standalone revenue management system "
                "acquired by Mews. It remains available alongside Mews RMS. It is offered to properties that use a PMS "
                "other than Mews Operations, and to properties that rely on a feature not yet in Mews RMS, such as price "
                "events or a multi-property view. New Mews Operations customers onboard with Mews RMS by default. "
                "Existing Atomize properties on Mews Operations move to Mews RMS in stages."
            ),
            "confidence_level": "High",
            "verification_status": "VERIFIED",
            "retrieval_result": "retrieved",
            "record_purpose": "research",
        },
        {
            "source_id": "SRC-000358",
            "company_name": "Mews",
            "product_name": "Atomize RMS by Mews",
            "source_title": "Mews product documentation topic",
            "source_url": "https://help.mews.com/s/topic/0TOQC000002Vvbx4AC/product-documentation?language=en_US",
            "source_type": "official help topic",
            "publication_or_update_date": "2026-12-04",
            "access_date": "2026-12-21",
            "relevant_module_or_feature": "Phase 1 identity correction",
            "evidence_summary": (
                "Rendered product documentation topic says Atomize RMS by Mews is the standalone revenue management "
                "system acquired by Mews and remains available for properties on other property management systems and "
                "for properties that rely on a feature not yet in Mews RMS. Properties that use Mews Operations move to "
                "Mews RMS in stages."
            ),
            "confidence_level": "High",
            "verification_status": "VERIFIED",
            "retrieval_result": "retrieved",
            "record_purpose": "research",
        },
        {
            "source_id": "SRC-000359",
            "company_name": "Mews",
            "product_name": "Atomize RMS by Mews",
            "source_title": "How to connect Cloudbeds to Atomize RMS by Mews",
            "source_url": "https://help.mews.com/s/article/How-to-connect-Cloudbeds-to-Atomize-RMS-by-Mews?language=en_US",
            "source_type": "official help article",
            "publication_or_update_date": "",
            "access_date": "2026-12-21",
            "relevant_module_or_feature": "Phase 1 identity correction",
            "evidence_summary": (
                "Rendered official article instructs a hotel using Cloudbeds to connect Atomize RMS by Mews. Cloudbeds "
                "is identified as the property management system. This supports current availability with a PMS other "
                "than Mews Operations."
            ),
            "confidence_level": "High",
            "verification_status": "VERIFIED",
            "retrieval_result": "retrieved",
            "record_purpose": "research",
        },
        {
            "source_id": "SRC-000360",
            "company_name": "Mews",
            "product_name": "Atomize RMS by Mews",
            "source_title": "How to connect VisBook and BookVisit to Atomize RMS by Mews",
            "source_url": "https://help.mews.com/s/article/How-to-connect-VisBook-and-BookVisit-to-Atomize-RMS-by-Mews?language=en_US",
            "source_type": "official help article",
            "publication_or_update_date": "",
            "access_date": "2026-12-21",
            "relevant_module_or_feature": "Phase 1 identity correction",
            "evidence_summary": (
                "Rendered official article instructs a property to connect Atomize RMS by Mews to VisBook and BookVisit. "
                "This supports current availability with booking systems other than Mews Operations."
            ),
            "confidence_level": "High",
            "verification_status": "VERIFIED",
            "retrieval_result": "retrieved",
            "record_purpose": "research",
        },
    ]
    append_csv(DATA / "sources.csv", sources)

    claims = [
        {
            "claim_id": "CLM-000212",
            "claim_statement": (
                "The rendered official help article identifies Atomize RMS by Mews as a standalone revenue management "
                "system that remains available alongside embedded Mews RMS, including for properties that use a PMS "
                "other than Mews Operations and for properties that need a feature not yet in Mews RMS."
            ),
            "claim_type": "research finding",
            "company_id": "CO-0002",
            "product_id": "PR-0225",
            "discovered_capability_id": "",
            "feature_id": "",
            "requirement_id": "",
            "confidence_level": "High",
            "verification_status": "VERIFIED",
            "source_ids": "SRC-000357",
            "access_date": "2026-12-21",
            "notes": "Preflight identity correction. Not a Phase 2 capability claim. Not an independent-competitor count.",
        },
        {
            "claim_id": "CLM-000213",
            "claim_statement": (
                "The rendered Mews product documentation topic says Atomize RMS by Mews remains available for properties "
                "on other property management systems and for properties that rely on a feature not yet in Mews RMS."
            ),
            "claim_type": "research finding",
            "company_id": "CO-0002",
            "product_id": "PR-0225",
            "discovered_capability_id": "",
            "feature_id": "",
            "requirement_id": "",
            "confidence_level": "High",
            "verification_status": "VERIFIED",
            "source_ids": "SRC-000358",
            "access_date": "2026-12-21",
            "notes": "Preflight identity correction. Shared Mews ownership is not independence.",
        },
        {
            "claim_id": "CLM-000214",
            "claim_statement": (
                "Official Mews help articles document connecting Atomize RMS by Mews to Cloudbeds and to VisBook and BookVisit."
            ),
            "claim_type": "research finding",
            "company_id": "CO-0002",
            "product_id": "PR-0225",
            "discovered_capability_id": "",
            "feature_id": "",
            "requirement_id": "",
            "confidence_level": "High",
            "verification_status": "VERIFIED",
            "source_ids": "SRC-000359 SRC-000360",
            "access_date": "2026-12-21",
            "notes": "Integration documentation supports continuing non-Mews PMS use. It does not create a second independent competitor.",
        },
    ]
    append_csv(DATA / "evidence_claims.csv", claims)

    headers, products = read_rows(DATA / "products.csv")
    for row in products:
        if row["product_id"] == "PR-0225":
            row["product_status"] = "current"
            row["source_ids"] = "SRC-000307 SRC-000308 SRC-000357 SRC-000358 SRC-000359 SRC-000360"
            row["notes"] = (
                "Preflight correction: rendered official Mews help identifies Atomize RMS by Mews as a current standalone "
                "offering for properties on other PMS platforms and for requirements not yet covered by embedded Mews RMS. "
                "PR-0012 remains the embedded Mews RMS product. Shared Mews ownership and the product-evolution relationship "
                "are preserved. This is not a second independent competitor count and not a simple rename."
            )
            row["standalone_or_suite"] = "standalone offering"
            row["outstanding_questions"] = (
                "Phase 2 should confirm current sales availability, migration timing, and which non-Mews PMS integrations remain supported."
            )
            row["official_website"] = "https://help.mews.com/s/article/Atomize-RMS-by-Mews?language=en_US"
        if row["product_id"] == "PR-0012":
            row["outstanding_questions"] = (
                "Embedded Mews RMS remains distinct from standalone Atomize RMS by Mews. Phase 2 should compare documented scope without treating the two records as independent competitors."
            )
    write_rows(DATA / "products.csv", headers, products)

    headers, drr = read_rows(DATA / "duplicate_retired_records.csv")
    for row in drr:
        if row["register_id"] == "DRR-0002":
            row["disposition"] = "current_distinct_offering"
            row["reason"] = (
                "Rendered official help confirms Atomize RMS by Mews remains commercially available as a standalone offering. "
                "The earlier transitional exclusion from the current-product count is withdrawn. The identifier is retained."
            )
            row["source_ids"] = "SRC-000357 SRC-000358 SRC-000359 SRC-000360"
            row["notes"] = (
                "Not a duplicate of PR-0012 and not a simple rename. Evolution relationship retained. Not a second independent competitor."
            )
    write_rows(DATA / "duplicate_retired_records.csv", headers, drr)

    headers, history = read_rows(DATA / "product_identity_history.csv")
    for row in history:
        if row["identity_id"] == "PIH-0003":
            row["current_name"] = "Atomize RMS by Mews"
            row["identity_event"] = "product_evolution_standalone_and_embedded_offerings"
            row["record_status"] = "current"
            row["source_ids"] = "SRC-000307 SRC-000308 SRC-000357 SRC-000358"
            row["notes"] = (
                "Not a simple rename. PR-0225 is the current standalone Atomize RMS by Mews offering. "
                "PR-0012 is the embedded Mews RMS product. Both are Mews-owned. Existing Mews Operations customers migrate in stages."
            )
    write_rows(DATA / "product_identity_history.csv", headers, history)

    headers, aliases = read_rows(DATA / "identifier_aliases.csv")
    for row in aliases:
        if row["alias_id"] == "ALS-0011":
            row["redirect_reason"] = "standalone Atomize identity retained as current PR-0225; embedded product is PR-0012"
            row["source_ids"] = "SRC-000357 SRC-000308"
        if row["alias_id"] == "ALS-0017":
            row["alias_type"] = "current_product_name"
            row["redirect_reason"] = "current standalone offering name; not retired"
            row["source_ids"] = "SRC-000357"
    write_rows(DATA / "identifier_aliases.csv", headers, aliases)

    headers, seeds = read_rows(DATA / "discovery_seed_reconciliation.csv")
    for row in seeds:
        if row["seed_id"] == "SEED-0073":
            row["source_ids"] = "SRC-000307 SRC-000308 SRC-000357 SRC-000358"
            row["notes"] = (
                "Atomize RMS by Mews remains a current standalone offering, PR-0225. Embedded Mews RMS is PR-0012. "
                "Not a simple rename and not two independent competitors."
            )
    write_rows(DATA / "discovery_seed_reconciliation.csv", headers, seeds)

    headers, companies = read_rows(DATA / "companies.csv")
    for row in companies:
        if row["company_id"] == "CO-0002":
            row["source_ids"] = row["source_ids"] + " SRC-000357 SRC-000358"
            row["notes"] = (
                row["notes"]
                + " Preflight: Atomize RMS by Mews remains a current standalone Mews offering alongside embedded Mews RMS."
            )
    write_rows(DATA / "companies.csv", headers, companies)


def write_notes() -> None:
    notes = {
        "SRC-000357": (
            "SRC-000357 — Atomize RMS by Mews help article",
            "https://help.mews.com/s/article/Atomize-RMS-by-Mews?language=en_US",
            "Atomize RMS by Mews",
            "Rendered official article says Atomize RMS by Mews is the standalone revenue management system acquired by Mews, remains available alongside Mews RMS, and is offered to properties using a PMS other than Mews Operations and to properties that rely on a feature not yet in Mews RMS.",
        ),
        "SRC-000358": (
            "SRC-000358 — Mews product documentation topic",
            "https://help.mews.com/s/topic/0TOQC000002Vvbx4AC/product-documentation?language=en_US",
            "Atomize RMS by Mews",
            "Rendered topic text says Atomize RMS by Mews remains available for properties on other property management systems and for properties that rely on a feature not yet in Mews RMS.",
        ),
        "SRC-000359": (
            "SRC-000359 — Cloudbeds connection article",
            "https://help.mews.com/s/article/How-to-connect-Cloudbeds-to-Atomize-RMS-by-Mews?language=en_US",
            "Atomize RMS by Mews",
            "Rendered official article documents connecting Atomize RMS by Mews to Cloudbeds.",
        ),
        "SRC-000360": (
            "SRC-000360 — VisBook and BookVisit connection article",
            "https://help.mews.com/s/article/How-to-connect-VisBook-and-BookVisit-to-Atomize-RMS-by-Mews?language=en_US",
            "Atomize RMS by Mews",
            "Rendered official article documents connecting Atomize RMS by Mews to VisBook and BookVisit.",
        ),
    }
    note_dir = ROOT / "15_source_registry" / "notes"
    for source_id, (title, url, product, summary) in notes.items():
        (note_dir / f"{source_id}_preflight.md").write_text(
            f"# {title}\n\n"
            f"- Exact URL: {url}\n"
            f"- Access date: 2026-12-21\n"
            f"- Retrieval result: retrieved after JavaScript rendering of the public help page\n"
            f"- Company: Mews\n"
            f"- Product: {product}\n\n"
            f"## Evidence summary\n\n{summary}\n\n"
            f"## Limitations\n\n"
            f"The earlier static fetch returned only a loading shell. The rendered page was examined. "
            f"Search snippets were not used as verification.\n"
        )


def update_coverage() -> None:
    _, products = read_rows(DATA / "products.csv")
    current = [row for row in products if row["product_status"] == "current"]
    verified_current = [row for row in current if row["verification_status"] == "VERIFIED"]
    partial_current = [row for row in current if row["verification_status"] == "PARTIALLY VERIFIED"]
    transitional = [row for row in products if row["product_status"] == "transitional"]
    _, sources = read_rows(DATA / "sources.csv")
    research_sources = [row for row in sources if row["record_purpose"] == "research"]
    _, claims = read_rows(DATA / "evidence_claims.csv")
    headers, coverage = read_rows(DATA / "coverage_dimensions.csv")
    updates = {
        "COV-0014": (str(len(current)), "Current distinct products. PR-0034 remains retired. PR-0225 is current after the preflight identity correction."),
        "COV-0025": (str(len(verified_current)), "current products only"),
        "COV-0026": (str(len(partial_current)), "current products only"),
        "COV-0028": (str(len(transitional)), "PR-0225 is no longer transitional. No transitional product records remain."),
        "COV-0031": (str(len(research_sources)), "tool-assessment sources counted separately"),
        "COV-0032": (str(len(claims)), "claims are not capability profiles"),
    }
    for row in coverage:
        if row["coverage_row_id"] in updates:
            value, note = updates[row["coverage_row_id"]]
            row["current_value"] = value
            row["notes"] = note
            if row["coverage_row_id"] == "COV-0028":
                row["metric_name"] = "transitional_product_records"
                row["status"] = "recorded"
    write_rows(DATA / "coverage_dimensions.csv", headers, coverage)


def parse_dispositions() -> dict[str, tuple[str, str]]:
    text = (ROOT / "reports" / "PHASE2_PROPOSED_EXECUTION_PLAN.md").read_text()
    dispositions: dict[str, tuple[str, str]] = {}
    in_products = False
    for line in text.splitlines():
        if line.startswith("## Product investigation dispositions"):
            in_products = True
            continue
        if in_products and line.startswith("## "):
            break
        if in_products and line.startswith("| PR-"):
            parts = [part.strip() for part in line.strip("|").split("|")]
            if len(parts) >= 3:
                product_id = parts[0].split()[0]
                dispositions[product_id] = (parts[1], parts[2])
    return dispositions


BATCH_BY_CATEGORY = {}
for category in ["CAT-001"]:
    BATCH_BY_CATEGORY[category] = "B-2.B1"
for category in [
    "CAT-002", "CAT-003", "CAT-004", "CAT-005", "CAT-006", "CAT-007", "CAT-008",
    "CAT-009", "CAT-010", "CAT-011", "CAT-051", "CAT-052", "CAT-055",
]:
    BATCH_BY_CATEGORY[category] = "B-2.B2"
for category in [
    "CAT-012", "CAT-013", "CAT-014", "CAT-015", "CAT-016", "CAT-017", "CAT-018",
    "CAT-019", "CAT-020", "CAT-021", "CAT-022", "CAT-023", "CAT-024", "CAT-025",
    "CAT-026", "CAT-027", "CAT-028", "CAT-029", "CAT-030", "CAT-031", "CAT-032",
    "CAT-033", "CAT-034", "CAT-035", "CAT-036", "CAT-053", "CAT-054", "CAT-056",
]:
    BATCH_BY_CATEGORY[category] = "B-2.B3"
for category in [
    "CAT-037", "CAT-038", "CAT-039", "CAT-040", "CAT-041", "CAT-042", "CAT-043",
    "CAT-044", "CAT-045", "CAT-046", "CAT-047", "CAT-048", "CAT-049", "CAT-050",
]:
    BATCH_BY_CATEGORY[category] = "B-2.B4"

PILOT = {"PR-0001", "PR-0226", "PR-0227", "PR-0228"}


def write_assignments() -> None:
    _, products = read_rows(DATA / "products.csv")
    _, mappings = read_rows(DATA / "product_category_mappings.csv")
    secondary: dict[str, list[str]] = {}
    for row in mappings:
        if row.get("is_primary") == "no" or row.get("primary_mapping") == "no":
            secondary.setdefault(row["product_id"], []).append(row["category_id"])
    # detect actual primary flag column
    mapping_headers, _ = read_rows(DATA / "product_category_mappings.csv")
    print("product_category_mappings headers", mapping_headers)
    dispositions = parse_dispositions()
    rows = []
    for index, product in enumerate(sorted(products, key=lambda item: item["product_id"]), start=1):
        product_id = product["product_id"]
        category_id = product["category_id"]
        batch_id = "B-2.P1" if product_id in PILOT else BATCH_BY_CATEGORY[category_id]
        disposition, rationale = dispositions.get(product_id, ("Standard Phase 2 investigation", "Discovered product retained."))
        if product_id == "PR-0225":
            disposition = "Current standalone offering; investigate with Mews RMS without a second independent-competitor count"
            rationale = "Rendered official help confirms current standalone availability. Shared Mews ownership and evolution relationship retained."
        priority = "pilot" if product_id in PILOT else (
            "priority" if disposition.startswith("Priority") else (
                "identity_first" if "Identity" in disposition or "identity" in disposition else "standard"
            )
        )
        if product["product_status"] == "retired":
            status = "deferred_retired_record"
            deferral = "Retired identifier retained. Do not profile as a current distinct product unless later evidence reverses the retirement."
            depth = "identity confirmation only unless retirement is reversed"
        elif product_id in PILOT:
            status = "authorized_for_B-2.P1"
            deferral = ""
            depth = "detailed official-documentation capability extraction for the authorized pilot"
        else:
            status = "planned_not_authorized"
            deferral = "Phase 2 large-scale profiling is not authorized. Record retained for a later authorized batch."
            depth = "detailed product investigation when the assigned batch is authorized"
        identity = "Confirm legal or commercial identity, product URL, and ownership status before comparative claims."
        if product["verification_status"] != "VERIFIED":
            identity = "Discovery verification is partial. Confirm product identity, official product URL, and vendor relationship before capability claims."
        if product_id == "PR-0225":
            identity = "Confirm continuing standalone availability, migration state, and distinction from embedded Mews RMS."
        rows.append(
            {
                "assignment_id": f"ASN-{index:06d}",
                "company_id": product["company_id"],
                "product_id": product_id,
                "phase2_batch_id": batch_id,
                "primary_category_id": category_id,
                "secondary_category_ids": " ".join(sorted(set(secondary.get(product_id, [])))),
                "research_priority": priority,
                "investigation_depth": depth,
                "identity_verification_requirements": identity,
                "evidence_requirements": "Official product documentation, help, manuals, API or integration docs, and release notes where public. Marketing pages alone are insufficient for verified capabilities.",
                "research_status": status,
                "completion_criteria": "One product profile, discovered-capability records with supporting claims, native versus integration classification, and documented limitations. No canonical workzenX feature IDs.",
                "dependencies": "VAL-B2 validation; Phase 1 limitations retained; open gaps GAP-0008 and GAP-0023 remain dependencies for comparative or independence claims.",
                "exclusion_or_deferral_rationale": deferral,
                "phase1_disposition": disposition,
                "notes": rationale,
            }
        )
    headers = [
        "assignment_id", "company_id", "product_id", "phase2_batch_id", "primary_category_id",
        "secondary_category_ids", "research_priority", "investigation_depth",
        "identity_verification_requirements", "evidence_requirements", "research_status",
        "completion_criteria", "dependencies", "exclusion_or_deferral_rationale",
        "phase1_disposition", "notes",
    ]
    write_rows(DATA / "phase2_product_assignments.csv", headers, rows)
    print("assignments", len(rows), "dispositions parsed", len(dispositions))


def update_batches() -> None:
    headers, rows = read_rows(DATA / "batches.csv")
    known = {row["batch_id"] for row in rows}
    additions = [
        ["B-2.P1", "2", "Representative product research pilot", "Not started", "B-1.7", "", "Authorized only after preflight corrections pass", "Pilot products PR-0001 PR-0226 PR-0227 PR-0228. Large-scale Phase 2 is not authorized."],
        ["B-2.B1", "2", "Hospitality PMS and operating-system products", "Not started", "B-2.P1", "", "Not authorized", "Planned assignment batch only."],
        ["B-2.B2", "2", "Distribution revenue and commercial products", "Not started", "B-2.P1", "", "Not authorized", "Planned assignment batch only."],
        ["B-2.B3", "2", "Operations guest experience and specialist hospitality products", "Not started", "B-2.P1", "", "Not authorized", "Planned assignment batch only."],
        ["B-2.B4", "2", "Horizontal and shared-platform products", "Not started", "B-2.P1", "", "Not authorized", "Planned assignment batch only."],
    ]
    for item in additions:
        if item[0] not in known:
            rows.append(dict(zip(headers, item)))
    write_rows(DATA / "batches.csv", headers, rows)


def main() -> None:
    _, mandate_rows = read_rows(DATA / "mandate_coverage.csv")
    if len(mandate_rows) >= 59 and any(row.get("mandate_item_id") == "MITEM-0104" for row in mandate_rows):
        raise SystemExit("Refusing to rerun: mandate coverage already contains the restored records. Existing evidence was not modified.")
    restore_mandate()
    update_atomize()
    write_notes()
    update_coverage()
    update_batches()
    write_assignments()
    print("preflight data update complete")


if __name__ == "__main__":
    main()
