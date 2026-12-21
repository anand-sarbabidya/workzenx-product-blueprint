#!/usr/bin/env python3
"""Record the controlled B-2.B1.1 investigation.

Rerunning refuses to write if DCAP-000084 already exists.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
ACCESS = "2026-12-21"
UNKNOWN = "Not documented in the examined passage."


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def write_rows(path: Path, headers: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def blank(headers: list[str], values: dict[str, str]) -> dict[str, str]:
    row = {header: "" for header in headers}
    row.update(values)
    return row


def main() -> None:
    _, capabilities = read_rows(DATA / "discovered_capabilities.csv")
    if any(row["discovered_capability_id"] == "DCAP-000084" for row in capabilities):
        raise SystemExit("Refusing to rerun: B-2.B1.1 capability DCAP-000084 already exists. Existing evidence was not modified.")

    source_headers, sources = read_rows(DATA / "sources.csv")
    new_sources = [
        ["SRC-000394", "Mews", "Mews", "Mews official product page", "https://www.mews.com/en", "official product page", "", ACCESS, "product identity", "The official site presents Mews as a hospitality operating system for reservations, payments, housekeeping, and guest journeys. Marketing statements were not treated as procedure evidence.", "Medium", "PARTIALLY VERIFIED", "retrieved", "research"],
        ["SRC-000395", "Mews", "Mews", "How to create a reservation in Mews Operations", "https://help.mews.com/s/article/create-a-reservation?language=en_US", "official help article", "2026-02-24", ACCESS, "reservations", "Rendered official help documents reservation creation, availability, rates, permissions, and confirmed, optional, or inquired status.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000396", "Mews", "Mews", "Check in a reservation in Mews Operations", "https://help.mews.com/s/article/check-in-a-reservation?language=en_US", "official help article", "", ACCESS, "check-in", "Rendered official help documents check-in, inspected-space requirement, and key creation options.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000397", "Mews", "Mews", "The Billing screen in Mews Operations", "https://help.mews.com/s/article/billing-screen-overview?language=en_US", "official help article", "", ACCESS, "billing", "Rendered official help documents bills linked to profiles, billing automation, bill splits, unpaid items, and checkout when closing a bill.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000398", "Mews", "Mews", "Mews Help Center home", "https://help.mews.com/s/?language=en_US", "official help index", "", ACCESS, "help center coverage", "The rendered help home lists Mews Operations, Payments, Marketplace, Guest Journey, Business Intelligence, and API categories.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000399", "Cloudbeds", "Cloudbeds", "Cloudbeds official product page", "https://www.cloudbeds.com/", "official product page", "", ACCESS, "product identity", "The official site presents Cloudbeds as a hospitality management system. Marketing statements were not treated as procedure evidence.", "Medium", "PARTIALLY VERIFIED", "retrieved", "research"],
        ["SRC-000400", "Cloudbeds", "Cloudbeds", "Create a new reservation in Cloudbeds PMS", "https://myfrontdesk.cloudbeds.com/hc/en-us/articles/217997248-Create-a-new-reservation-in-Cloudbeds-PMS", "official help article", "2026-12-14", ACCESS, "reservations", "Official help documents availability search, simple and split stays, guest details, payment choice, and reservation confirmation.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000401", "Cloudbeds", "Cloudbeds", "Check-in and check-out guests in Cloudbeds PMS", "https://myfrontdesk.cloudbeds.com/hc/en-us/articles/221677468-Check-in-and-check-out-guests-in-Cloudbeds-PMS", "official help article", "2026-11-16", ACCESS, "front desk", "Official help documents check-in and check-out from calendar, dashboard, reservation details, and occupancy controls, including early checkout.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000402", "Cloudbeds", "Cloudbeds", "Reservation Details Overview and Folio actions", "https://myfrontdesk.cloudbeds.com/hc/en-us/articles/49527551635355-Reservation-Details-Overview-and-Folio-actions", "official help article", "2026-12-10", ACCESS, "folio", "Official help documents reservation folio charges, payments, adjustments, refunds, invoices, and multiple folios.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000403", "Cloudbeds", "Cloudbeds", "Manage Housekeeping in Cloudbeds PMS", "https://myfrontdesk.cloudbeds.com/hc/en-us/articles/25695101078427-Manage-Housekeeping-in-Cloudbeds-PMS", "official help article", "2026-11-06", ACCESS, "housekeeping", "Official help documents room search, housekeeper assignment, condition updates, automatic dirty status, and print or export of the housekeeping list.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000404", "Cloudbeds", "Cloudbeds", "Cloudbeds Help Center home", "https://myfrontdesk.cloudbeds.com/hc/en-us", "official help index", "", ACCESS, "help center coverage", "The help home lists General Information, Configuration Hub, Front Desk Operations, Channels and OTAs, Apps and Integrations, Payment Processing, Reporting, Digital Marketing, Guest Experience, Revenue Marketing, PIE, and What's New.", "High", "VERIFIED", "retrieved", "research"],
        ["SRC-000405", "Agilysys", "Versa PMS", "Agilysys PMS product page", "https://www.agilysys.com/en/pms/", "official product page", "", ACCESS, "product identity", "The official product page titles the current PMS as Agilysys PMS and includes a customer quotation that still uses Agilysys Versa PMS. Marketing statements were not treated as procedure evidence.", "Medium", "PARTIALLY VERIFIED", "retrieved", "research"],
        ["SRC-000406", "Agilysys", "Versa PMS", "Agilysys Versa PMS for Hotels brochure", "https://www.agilysys.com/en/wp-content/uploads/Agilysys-Versa-PMS-for-Hotels.pdf", "official product brochure", "2026", ACCESS, "product overview", "The official brochure names Agilysys Versa PMS and lists reservation, room status, guest stay, billing, integration, and reporting features. The brochure states that purchased functionality may differ.", "Medium", "PARTIALLY VERIFIED", "retrieved", "research"],
        ["SRC-000407", "Agilysys", "Versa PMS", "7 Cedars Agilysys ecosystem news release", "https://www.agilysys.com/en/news/7-cedars-resort-properties-expand-use-of-agilysys-ecosystem-to-streamline-gaming-operations-reduce-manual-processes-and-improve-staff-efficiency/", "official news release", "2026-09-29", ACCESS, "product identity", "The official news release names Agilysys Versa property management system and describes one customer implementation. It is not procedure documentation.", "Medium", "PARTIALLY VERIFIED", "retrieved", "research"],
        ["SRC-000408", "Agilysys", "Versa PMS", "Versa PMS help home", "https://versa.onagilysys.com/Help/pms/25_1_0/Versa_Home.htm", "official help", "", ACCESS, "user guide", "The official Versa help home returned an unauthorized login page. Procedure documentation was not retrieved.", "Low", "UNVERIFIED", "blocked_or_failed", "research"],
        ["SRC-000409", "Agilysys", "Versa PMS", "Agilysys Knowledge Center", "https://www.agilysys.com/en/knowledge-center/", "official training index", "", ACCESS, "training videos", "The knowledge center lists Versa PMS front desk training videos. The videos were not examined in this tranche.", "Medium", "PARTIALLY VERIFIED", "retrieved", "research"],
    ]
    existing_urls = {row["source_url"] for row in sources}
    for row in new_sources:
        if row[4] in existing_urls and row[0] != "SRC-000394":
            # mews and cloudbeds homepages already exist as discovery sources
            if row[4] not in {"https://www.mews.com/en", "https://www.cloudbeds.com/"}:
                raise SystemExit(f"duplicate source URL {row[4]}")
    # Reuse existing homepage sources instead of duplicating URLs.
    reuse = {
        "https://www.mews.com/en": "SRC-000120",
        "https://www.cloudbeds.com/": "SRC-000121",
    }
    filtered = []
    for row in new_sources:
        if row[4] in reuse:
            continue
        filtered.append(row)
    write_rows(DATA / "sources.csv", source_headers, sources + [blank(source_headers, dict(zip(source_headers, row))) for row in filtered])

    additions = [
        ("DCAP-000084", "CO-0002", "PR-0011", "Create reservation", "Mews Operations documents creating a reservation by selecting service, dates, space, rate, and guest profile, then booking a confirmed, optional, or inquired reservation.", "SRC-000395", "Native", "VERIFIED", "Reservations", "CLM-000298", "How to create a reservation in Mews Operations, Steps 1 to 3.", "documented_procedure"),
        ("DCAP-000085", "CO-0002", "PR-0011", "Check in reservation", "Mews Operations documents check-in from the reservation Status tab. An inspected space is required, and the user can check in without keys or create new or additional keys.", "SRC-000396", "Native", "VERIFIED", "Front desk", "CLM-000299", "Check in a reservation in Mews Operations, How to check in a reservation.", "documented_procedure"),
        ("DCAP-000086", "CO-0002", "PR-0011", "Manage customer bills", "The Mews Billing screen records items against profiles, creates bills and invoices, moves bills, and uses billing automation to route reservation items.", "SRC-000397", "Native", "VERIFIED", "Billing", "CLM-000300", "The Billing screen in Mews Operations, Using the billing screen.", "documented_procedure"),
        ("DCAP-000087", "CO-0002", "PR-0011", "Split an open bill", "The Billing screen documents splitting a charge, several charges, or a whole open bill between guests and companies, and restoring split items.", "SRC-000397", "Native", "VERIFIED", "Billing", "CLM-000301", "The Billing screen in Mews Operations, split bill actions.", "documented_procedure"),
        ("DCAP-000088", "CO-0002", "PR-0011", "Check out when closing a bill", "When a bill is closed, a Check out button appears if a reservation is ready for checkout and has no unbalanced bills blocking checkout. Up to 10 reservations can be selected.", "SRC-000397", "Native", "VERIFIED", "Front desk", "CLM-000302", "The Billing screen in Mews Operations, Checking out when closing a bill.", "documented_procedure"),
        ("DCAP-000089", "CO-0003", "PR-0013", "Create reservation", "Cloudbeds PMS documents searching availability, adding accommodations, entering guest details, choosing a payment option, and confirming a reservation.", "SRC-000400", "Native", "VERIFIED", "Reservations", "CLM-000303", "Create a new reservation in Cloudbeds PMS, Simple View steps.", "documented_procedure"),
        ("DCAP-000090", "CO-0003", "PR-0013", "Split-stay reservation", "Split View books consecutive dates across room types when one room type is not available for the whole stay. A gap between dates is not allowed.", "SRC-000400", "Native", "VERIFIED", "Reservations", "CLM-000304", "Create a new reservation in Cloudbeds PMS, Split View.", "documented_procedure"),
        ("DCAP-000091", "CO-0003", "PR-0013", "Check in guest", "Check-in requires an assigned room and an eligible arrival date. It can be done from the calendar, dashboard, reservation status, or occupancy toggle. A validation checklist can block check-in.", "SRC-000401", "Native", "VERIFIED", "Front desk", "CLM-000305", "Check-in and check-out guests in Cloudbeds PMS, Before check-in and check-in methods.", "documented_procedure"),
        ("DCAP-000092", "CO-0003", "PR-0013", "Check out guest", "Check-out can be done from the calendar, dashboard, reservation status, or occupancy toggle. Early checkout requires updating stay dates first.", "SRC-000401", "Native", "VERIFIED", "Front desk", "CLM-000306", "Check-in and check-out guests in Cloudbeds PMS, check-out methods and early check-out.", "documented_procedure"),
        ("DCAP-000093", "CO-0003", "PR-0013", "Reservation folio", "The reservation Folio tab manages charges, payments, adjustments, refunds, invoices, and multiple folios. Room revenue and adjustments must use a service date within the stay.", "SRC-000402", "Native", "VERIFIED", "Billing", "CLM-000307", "Reservation Details Overview and Folio actions, Manage the reservation folio.", "documented_procedure"),
        ("DCAP-000094", "CO-0003", "PR-0013", "Housekeeping room management", "The Housekeeping page searches rooms, assigns housekeepers, updates conditions, and prints or exports the list. Occupied rooms are marked Dirty automatically after check-in or the morning reset.", "SRC-000403", "Native", "VERIFIED", "Housekeeping", "CLM-000308", "Manage Housekeeping in Cloudbeds PMS, Housekeeping page and automatic dirty status.", "documented_procedure"),
        ("DCAP-000095", "CO-0004", "PR-0014", "Reservation management", "The official Versa brochure describes reservation tools for bookings, availability, and room inventory, including transient and group reservations. Procedure steps were not retrieved.", "SRC-000406", "Native", "PARTIALLY VERIFIED", "Reservations", "CLM-000309", "Agilysys Versa PMS brochure, Reservation Management Tools.", "marketing_claim"),
        ("DCAP-000096", "CO-0004", "PR-0014", "Room status management", "The official Versa brochure describes monitoring room readiness with housekeeping updates. Procedure steps were not retrieved.", "SRC-000406", "Native", "PARTIALLY VERIFIED", "Housekeeping", "CLM-000310", "Agilysys Versa PMS brochure, Room Status Management.", "marketing_claim"),
        ("DCAP-000097", "CO-0004", "PR-0014", "Billing and folio management", "The official Versa brochure describes centralized folios, multiple payment methods, and charge management. Procedure steps were not retrieved.", "SRC-000406", "Native", "PARTIALLY VERIFIED", "Billing", "CLM-000311", "Agilysys Versa PMS brochure, Billing and Folio Management.", "marketing_claim"),
        ("DCAP-000098", "CO-0004", "PR-0014", "Operational performance reporting", "The official Versa brochure describes reports on occupancy, revenue, and trends. Report procedures were not retrieved.", "SRC-000406", "Native", "PARTIALLY VERIFIED", "Reporting", "CLM-000312", "Agilysys Versa PMS brochure, Operational Performance Reporting.", "marketing_claim"),
    ]

    cap_headers, capabilities = read_rows(DATA / "discovered_capabilities.csv")
    claim_headers, claims = read_rows(DATA / "evidence_claims.csv")
    map_headers, mappings = read_rows(DATA / "product_capability_mappings.csv")
    new_caps, new_claims, new_maps = [], [], []
    mapping_number = 84
    for item in additions:
        cap_id, company_id, product_id, term, description, source_id, availability, status, process, claim_id, locator, nature = item
        new_caps.append(blank(cap_headers, {
            "discovered_capability_id": cap_id,
            "company_id": company_id,
            "product_id": product_id,
            "vendor_term": term,
            "capability_description": description,
            "category_id": "CAT-001",
            "business_process": process,
            "industry_applicability": "hospitality",
            "product_version": "examined official documentation",
            "edition": "See capability detail record.",
            "deployment_scope": "cloud",
            "documented_limitations": "Limits are recorded only where the examined source stated them.",
            "source_ids": source_id,
            "verification_status": status,
            "discovery_batch": "B-2.B1.1",
            "normalization_status": "pending",
            "notes": f"Claim {claim_id}. B-2.B1.1 partial investigation. Not a canonical workzenX feature.",
        }))
        new_claims.append(blank(claim_headers, {
            "claim_id": claim_id,
            "claim_statement": description,
            "claim_type": "documented product capability",
            "company_id": company_id,
            "product_id": product_id,
            "discovered_capability_id": cap_id,
            "confidence_level": "High" if status == "VERIFIED" else "Medium",
            "verification_status": status,
            "source_ids": source_id,
            "access_date": ACCESS,
            "notes": f"Evidence location: {locator} B-2.B1.1. Not a canonical workzenX feature.",
        }))
        new_maps.append(blank(map_headers, {
            "mapping_id": f"PCM-{mapping_number:04d}",
            "product_id": product_id,
            "discovered_capability_id": cap_id,
            "availability_classification": availability,
            "source_ids": source_id,
            "verification_status": status,
            "notes": "Availability classification from the examined source. Not a workzenX feature mapping.",
        }))
        mapping_number += 1
    write_rows(DATA / "discovered_capabilities.csv", cap_headers, capabilities + new_caps)
    write_rows(DATA / "evidence_claims.csv", claim_headers, claims + new_claims)
    write_rows(DATA / "product_capability_mappings.csv", map_headers, mappings + new_maps)

    _, sources = read_rows(DATA / "sources.csv")
    sources_by_id = {row["source_id"]: row for row in sources}
    detail_headers, details = read_rows(DATA / "capability_details.csv")
    evidence_headers, evidence_rows = read_rows(DATA / "claim_source_evidence.csv")
    coverage_headers, coverage = read_rows(DATA / "documentation_coverage.csv")
    detail_n = len(details)
    evidence_n = len(evidence_rows)
    for item in additions:
        cap_id, company_id, product_id, term, description, source_id, availability, status, process, claim_id, locator, nature = item
        detail_n += 1
        details.append({
            "detail_id": f"CDT-{detail_n:06d}",
            "discovered_capability_id": cap_id,
            "research_classification": "independent_capability",
            "record_status": "active",
            "user_roles": UNKNOWN,
            "preconditions": UNKNOWN,
            "inputs": UNKNOWN,
            "outputs": UNKNOWN,
            "triggers": UNKNOWN,
            "workflow_steps": locator if nature == "documented_procedure" else "Procedure steps were not retrieved.",
            "business_rules": UNKNOWN,
            "configuration_options": UNKNOWN,
            "permissions": UNKNOWN,
            "approval_override": UNKNOWN,
            "exceptions_failures": UNKNOWN,
            "dependencies": UNKNOWN,
            "integration_direction": "none documented",
            "subscription_edition_restrictions": UNKNOWN,
            "regional_restrictions": UNKNOWN,
            "outstanding_questions": "Remaining help categories for this product are pending or blocked.",
            "business_problem": description,
            "business_users": "Hotel operations users where the source named them; otherwise not documented.",
            "target_industries": "hospitality",
            "required_master_data": UNKNOWN,
            "works_independently": "yes",
            "external_system_required": "no",
            "cross_industry_applicability": "Documented for hospitality operations.",
            "integration_portability": UNKNOWN,
            "evidence_verification_level": status,
            "notes": "Research classification only. Not a workzenX feature.",
        })
        source = sources_by_id[source_id]
        evidence_n += 1
        evidence_rows.append({
            "evidence_id": f"CSE-{evidence_n:06d}",
            "claim_id": claim_id,
            "source_id": source_id,
            "exact_url": source["source_url"],
            "document_title": source["source_title"],
            "document_version": source["publication_or_update_date"],
            "chapter_or_section": locator,
            "page_number": "",
            "passage_locator": locator,
            "retrieval_status": source["retrieval_result"],
            "access_date": ACCESS,
            "evidence_nature": nature,
            "reviewer_disposition": "accepted_for_claim" if status == "VERIFIED" else "accepted_as_partial_marketing_description",
            "notes": "Locator recorded so the claim can be checked without reproducing the source passage.",
        })
    write_rows(DATA / "capability_details.csv", detail_headers, details)
    write_rows(DATA / "claim_source_evidence.csv", evidence_headers, evidence_rows)

    units = [
        ("PR-0011", "help category", "Mews Operations", "Retrieved", "SRC-000398", "Category listed. Only reservation, check-in, and billing articles were examined."),
        ("PR-0011", "help article", "Create a reservation", "Capabilities extracted", "SRC-000395", ""),
        ("PR-0011", "help article", "Check in a reservation", "Capabilities extracted", "SRC-000396", ""),
        ("PR-0011", "help article", "Billing screen", "Capabilities extracted", "SRC-000397", ""),
        ("PR-0011", "help category", "Mews Payments", "Pending", "SRC-000398", ""),
        ("PR-0011", "help category", "Mews Marketplace", "Pending", "SRC-000398", ""),
        ("PR-0011", "help category", "Mews Guest Journey", "Pending", "SRC-000398", ""),
        ("PR-0011", "help category", "Mews Business Intelligence", "Pending", "SRC-000398", ""),
        ("PR-0011", "help category", "Mews API", "Pending", "SRC-000398", ""),
        ("PR-0011", "product page", "Mews official site", "Reviewed with no new capability", "SRC-000120", "Marketing page used for identity context only."),
        ("PR-0011", "help article", "Housekeeping space status article guessed URL", "Unavailable", "", "The guessed space-status URL returned an invalid page. Housekeeping procedure remains pending."),
        ("PR-0013", "help category", "Cloudbeds help home", "Retrieved", "SRC-000404", "Category list retrieved. Most categories remain pending."),
        ("PR-0013", "help article", "Create a new reservation", "Capabilities extracted", "SRC-000400", ""),
        ("PR-0013", "help article", "Check-in and check-out", "Capabilities extracted", "SRC-000401", ""),
        ("PR-0013", "help article", "Reservation folio", "Capabilities extracted", "SRC-000402", ""),
        ("PR-0013", "help article", "Manage Housekeeping", "Capabilities extracted", "SRC-000403", ""),
        ("PR-0013", "help category", "Configuration Hub", "Pending", "SRC-000404", ""),
        ("PR-0013", "help category", "Channels and OTAs", "Pending", "SRC-000404", ""),
        ("PR-0013", "help category", "Apps and Integrations", "Pending", "SRC-000404", ""),
        ("PR-0013", "help category", "Payment Processing", "Pending", "SRC-000404", ""),
        ("PR-0013", "help category", "Reporting and Insights", "Pending", "SRC-000404", ""),
        ("PR-0013", "help category", "Guest Experience", "Pending", "SRC-000404", ""),
        ("PR-0013", "help category", "PIE revenue", "Pending", "SRC-000404", ""),
        ("PR-0013", "product page", "Cloudbeds official site", "Reviewed with no new capability", "SRC-000121", "Marketing page used for identity context only."),
        ("PR-0014", "product page", "Agilysys PMS product page", "Reviewed", "SRC-000405", "Marketing page reviewed for identity. Current public title is Agilysys PMS."),
        ("PR-0014", "brochure", "Versa PMS brochure", "Capabilities extracted", "SRC-000406", "Marketing brochure only. Procedure behavior was not established."),
        ("PR-0014", "news release", "7 Cedars Versa implementation", "Reviewed with no new capability", "SRC-000407", "Used for identity. Not treated as procedure evidence."),
        ("PR-0014", "user guide", "Versa PMS help", "Blocked", "SRC-000408", "Official help returned a login wall."),
        ("PR-0014", "training index", "Knowledge Center Versa videos", "Pending", "SRC-000409", "Video index retrieved. Videos were not examined."),
        ("PR-0014", "help category", "Versa administration, API, release notes, and regional documentation", "Blocked", "SRC-000408", "Public procedure documentation was not accessible without login."),
    ]
    for product_id, unit_type, title, status, source_id, note in units:
        coverage.append({
            "coverage_unit_id": f"DCV-{len(coverage)+1:06d}",
            "product_id": product_id,
            "research_batch_id": "B-2.B1.1",
            "unit_type": unit_type,
            "unit_title": title,
            "parent_unit_id": "",
            "source_id": source_id,
            "coverage_status": status,
            "disposition_justification": note if status in {"Not applicable", "Unavailable", "Blocked", "Duplicate"} else "",
            "notes": note or "Declared research unit. Absence from examined text is not evidence that a capability does not exist.",
        })
    write_rows(DATA / "documentation_coverage.csv", coverage_headers, coverage)

    batch_headers, batches = read_rows(DATA / "batches.csv")
    if not any(row["batch_id"] == "B-2.B1.1" for row in batches):
        batches.append(blank(batch_headers, {
            "batch_id": "B-2.B1.1",
            "phase": "2",
            "assignment": "Controlled first production tranche: Mews, Cloudbeds, and Agilysys Versa PMS",
            "status": "Complete",
            "depends_on": "B-2.P1",
            "authorization_status": "Authorized after corrective methodology gates",
            "gate_notes": "Partial investigations only. Remaining B-2.B1 products are not authorized. No taxonomy or feature IDs.",
        }))
        write_rows(DATA / "batches.csv", batch_headers, batches)

    assign_headers, assignments = read_rows(DATA / "phase2_product_assignments.csv")
    for row in assignments:
        if row["product_id"] in {"PR-0011", "PR-0013", "PR-0014"}:
            row["research_status"] = "b2_b1_1_partial"
            row["notes"] = (row["notes"] + " Investigated under controlled sub-batch B-2.B1.1. Canonical assignment batch remains B-2.B1. Investigation is partial.").strip()
        if row["product_id"] in {"PR-0001", "PR-0226", "PR-0227", "PR-0228"}:
            row["research_status"] = "pilot_deepened_partial"
            row["notes"] = (row["notes"] + " Pilot records were corrected and deepened. Publicly documented coverage is not complete.").strip()
    write_rows(DATA / "phase2_product_assignments.csv", assign_headers, assignments)

    product_headers, products = read_rows(DATA / "products.csv")
    updates = {
        "PR-0001": "Pilot investigation deepened. Chapter review remains partial. Not a completed competitor investigation.",
        "PR-0226": "Pilot investigation deepened across housekeeping, service, projects, and above-property notes. Not a completed product investigation.",
        "PR-0227": "Pilot investigation deepened as a horizontal workforce product. Remaining help categories are pending. Not a completed product investigation.",
        "PR-0228": "Pilot investigation deepened as a horizontal work-management product. Remaining help categories are pending. Not a completed product investigation.",
        "PR-0011": "B-2.B1.1 partial investigation from rendered official help. Identity remains partially verified. Not a completed product investigation.",
        "PR-0013": "B-2.B1.1 partial investigation from official help. Identity remains partially verified. Not a completed product investigation.",
        "PR-0014": "B-2.B1.1 partial investigation. Official help is login-blocked. Current public page uses Agilysys PMS while official news still names Versa PMS. Not a completed product investigation.",
    }
    for row in products:
        if row["product_id"] in updates:
            row["research_status"] = "partial_investigation"
            row["notes"] = updates[row["product_id"]]
            if row["product_id"] == "PR-0014":
                row["former_names"] = "Versa PMS remains in official news and the product brochure; the current product page titles the PMS as Agilysys PMS."
                row["outstanding_questions"] = "Whether Agilysys PMS and Versa PMS are the same current product, and the contents of the login-blocked help."
    write_rows(DATA / "products.csv", product_headers, products)
    print("B-2.B1.1 records written")


if __name__ == "__main__":
    main()
