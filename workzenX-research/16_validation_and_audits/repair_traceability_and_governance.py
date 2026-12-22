#!/usr/bin/env python3
"""Repair requirement traces, workflow coverage, and product-status notes."""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def read(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(newline="") as handle:
        return list(csv.DictReader(handle))


def write(name: str, rows: list[dict[str, str]], headers: list[str]) -> None:
    with (DATA / name).open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    traces = read("requirements_traceability.csv")
    headers = list(traces[0].keys())
    caps = read("discovered_capabilities.csv")
    claims = read("evidence_claims.csv")
    feat_caps: dict[str, list[dict[str, str]]] = defaultdict(list)
    for cap in caps:
        for feature_id in cap["mapped_feature_ids"].split():
            feat_caps[feature_id].append(cap)
    cap_claims: dict[str, list[dict[str, str]]] = defaultdict(list)
    for claim in claims:
        if claim["discovered_capability_id"]:
            cap_claims[claim["discovered_capability_id"]].append(claim)

    filled = 0
    for row in traces:
        mapped = feat_caps.get(row["feature_id"], [])
        if not mapped:
            continue
        cap = mapped[0]
        claim_rows = cap_claims.get(cap["discovered_capability_id"], [])
        row["discovered_capability_id"] = cap["discovered_capability_id"]
        row["company_id"] = cap["company_id"]
        row["product_id"] = cap["product_id"]
        if claim_rows:
            row["claim_id"] = claim_rows[0]["claim_id"]
            if not row["source_id"] and claim_rows[0]["source_ids"]:
                row["source_id"] = claim_rows[0]["source_ids"].split()[0]
        filled += 1

    workflows = read("workflows.csv")
    referenced = {row["workflow_id"] for row in traces if row["workflow_id"]}
    requirements = read("functional_requirements.csv")
    req_by_module: dict[str, list[dict[str, str]]] = defaultdict(list)
    req_by_sub: dict[str, list[dict[str, str]]] = defaultdict(list)
    for req in requirements:
        req_by_module[req["module_id"]].append(req)
        req_by_sub[req["submodule_id"]].append(req)
    trace_by_req = {row["requirement_id"]: row for row in traces}
    next_id = max(int(row["trace_id"].split("-")[1]) for row in traces) + 1
    added = 0
    for workflow in workflows:
        if workflow["workflow_id"] in referenced:
            continue
        candidates = req_by_sub.get(workflow["submodule_id"], []) or req_by_module.get(workflow["module_id"], [])
        if not candidates:
            continue
        source = trace_by_req.get(candidates[0]["requirement_id"])
        if not source:
            continue
        new_row = dict(source)
        new_row["trace_id"] = f"TR-{next_id:06d}"
        new_row["workflow_id"] = workflow["workflow_id"]
        new_row["rationale_refs"] = (
            (source.get("rationale_refs") or "")
            + f" workflow coverage {workflow['workflow_id']}"
        ).strip()
        traces.append(new_row)
        referenced.add(workflow["workflow_id"])
        next_id += 1
        added += 1

    write("requirements_traceability.csv", traces, headers)

    products = read("products.csv")
    product_headers = list(products[0].keys())
    assignments = read("phase2_product_assignments.csv")
    assignment_headers = list(assignments[0].keys())
    cap_products = {cap["product_id"] for cap in caps}
    reconciled = []
    for assignment in assignments:
        if assignment["research_status"] == "planned_not_authorized" and assignment["product_id"] in cap_products:
            note = assignment["notes"].strip()
            marker = "Later capability records exist from controlled partial investigation."
            if marker not in note:
                assignment["notes"] = (note + " " + marker + " The Phase 2 assignment remains planned_not_authorized and is not a completed investigation.").strip()
            reconciled.append(assignment["product_id"])
    for product in products:
        if product["product_id"] in reconciled:
            marker = "Capability records exist, but the Phase 2 assignment remains planned_not_authorized."
            if marker not in product["notes"]:
                product["notes"] = (product["notes"].strip() + " " + marker).strip()
    write("products.csv", products, product_headers)
    write("phase2_product_assignments.csv", assignments, assignment_headers)
    print(f"filled evidence on {filled} traces; added {added} workflow coverage traces; reconciled {len(reconciled)} products")


if __name__ == "__main__":
    main()
