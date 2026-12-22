#!/usr/bin/env python3
"""Phased validation for the workzenX research workspace.

Phases:
  immediate  - always required
  pre_phase2 - required before competitor research rows are trusted
  taxonomy   - activated once taxonomy records exist
  specs      - activated once specifications/workflows/use cases exist

Synthetic fixtures live under fixtures/ and are never written into data/.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SCHEMA = ROOT / "schemas" / "csv_headers.json"
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

VERIFICATION_STATUSES = {
    "VERIFIED",
    "PARTIALLY VERIFIED",
    "INFERRED",
    "PROPOSED",
    "UNVERIFIED",
}
APPLICABILITY_STATUSES = {
    "documented applicable",
    "conditionally applicable",
    "not applicable",
    "insufficient evidence",
}
OWNERSHIP_RELATIONSHIP_TYPES = {
    "group_membership",
    "majority_ownership",
    "majority_stake",
    "completed_acquisition",
    "announced_acquisition",
    "stated_acquisition",
    "brand_relationship",
    "capital_partner",
    "owned_subsidiary",
    "private_equity_ownership",
    "part_of_group",
    "investment_backing",
    "wholly_owned_subsidiary",
    "commercial_ecosystem_relationship",
    "historical_ownership",
    "merger",
    "product_ownership",
    "product_line_acquisition",
    "asset_purchase",
    "subsidiary",
    "named_affiliate",
    "corporate_rename",
    "brand_and_subsidiary_structure",
}

COMPARISON_CLASSES = {
    "Native",
    "Available through integration",
    "Available through an additional product",
    "Limited or partial support",
    "Explicitly unsupported",
    "Not publicly documented",
    "Not applicable",
}
COMPLETION_STATUSES = {
    "Complete",
    "Complete with sponsor-accepted limitations",
    "Incomplete",
    "Blocked",
    "Deferred with sponsor approval",
}

ID_PATTERNS = {
    "companies.csv": ("company_id", re.compile(r"^CO-\d{4}$")),
    "products.csv": ("product_id", re.compile(r"^PR-\d{4}$")),
    "software_categories.csv": ("category_id", re.compile(r"^CAT-\d{3}$")),
    "domains.csv": ("domain_id", re.compile(r"^DOM-\d{2}$")),
    "modules.csv": ("module_id", re.compile(r"^MOD-\d{3}$")),
    "submodules.csv": ("submodule_id", re.compile(r"^SUB-\d{4}$")),
    "features.csv": ("feature_id", re.compile(r"^FEAT-\d{5}$")),
    "discovered_capabilities.csv": ("discovered_capability_id", re.compile(r"^DCAP-\d{6}$")),
    "capability_normalization.csv": ("normalization_id", re.compile(r"^NORM-\d{6}$")),
    "evidence_claims.csv": ("claim_id", re.compile(r"^CLM-\d{6}$")),
    "commercial_offerings.csv": ("offering_id", re.compile(r"^OFF-\d{4}$")),
    "commercial_package_memberships.csv": ("membership_id", re.compile(r"^PKG-\d{4}$")),
    "product_capability_mappings.csv": ("mapping_id", re.compile(r"^PCM-\d{4}$")),
    "competitor_feature_matrix.csv": ("matrix_row_id", re.compile(r"^MX-\d{6}$")),
    "functional_requirements.csv": ("requirement_id", re.compile(r"^FR-\d{6}$")),
    "nonfunctional_requirements.csv": ("requirement_id", re.compile(r"^NFR-\d{4}$")),
    "workflows.csv": ("workflow_id", re.compile(r"^(WF-\d{5}|XWF-\d{4})$")),
    "use_cases.csv": ("use_case_id", re.compile(r"^UC-\d{5}$")),
    "acceptance_criteria.csv": ("acceptance_criterion_id", re.compile(r"^AC-\d{6}$")),
    "business_rules.csv": ("rule_id", re.compile(r"^BR-\d{5}$")),
    "roles.csv": ("role_id", re.compile(r"^ROLE-\d{3}$")),
    "permissions.csv": ("permission_id", re.compile(r"^PERM-\d{4}$")),
    "role_permission_assignments.csv": ("assignment_id", re.compile(r"^RPA-\d{4}$")),
    "integration_requirements.csv": ("integration_id", re.compile(r"^INT-\d{4}$")),
    "reports.csv": ("report_id", re.compile(r"^RPT-\d{4}$")),
    "kpis.csv": ("kpi_id", re.compile(r"^KPI-\d{4}$")),
    "module_dependencies.csv": ("dependency_id", re.compile(r"^DEP-\d{4}$")),
    "data_ownership.csv": ("entity_id", re.compile(r"^ENT-\d{4}$")),
    "regional_requirements.csv": ("regional_requirement_id", re.compile(r"^REGREQ-\d{4}$")),
    "jurisdiction_register.csv": ("jurisdiction_id", re.compile(r"^JUR-\d{3}$")),
    "regional_applicability.csv": ("applicability_id", re.compile(r"^RAPP-\d{6}$")),
    "localization_requirements.csv": ("localization_id", re.compile(r"^LOC-\d{4}$")),
    "regional_discovery_leads.csv": ("lead_id", re.compile(r"^LEAD-\d{4}$")),
    "claim_regional_requirements.csv": ("relationship_id", re.compile(r"^CLR-\d{6}$")),
    "company_category_mappings.csv": ("mapping_id", re.compile(r"^CCM-\d{6}$")),
    "product_category_mappings.csv": ("mapping_id", re.compile(r"^PCT-\d{6}$")),
    "company_product_relationships.csv": ("relationship_id", re.compile(r"^CPR-\d{6}$")),
    "discovery_seed_reconciliation.csv": ("seed_id", re.compile(r"^SEED-\d{4}$")),
    "ownership_research_leads.csv": ("lead_id", re.compile(r"^OWN-\d{4}$")),
    "corporate_groups.csv": ("group_id", re.compile(r"^CG-\d{4}$")),
    "ownership_relationships.csv": ("relationship_id", re.compile(r"^OWR-\d{6}$")),
    "acquisition_history.csv": ("acquisition_id", re.compile(r"^ACQ-\d{4}$")),
    "product_identity_history.csv": ("identity_id", re.compile(r"^PIH-\d{4}$")),
    "duplicate_retired_records.csv": ("register_id", re.compile(r"^DRR-\d{4}$")),
    "identifier_aliases.csv": ("alias_id", re.compile(r"^ALS-\d{4}$")),
    "standards_requirements.csv": ("standard_requirement_id", re.compile(r"^STDREQ-\d{4}$")),
    "requirements_traceability.csv": ("trace_id", re.compile(r"^TR-\d{6}$")),
    "sources.csv": ("source_id", re.compile(r"^SRC-\d{6}$")),
    "research_gaps.csv": ("gap_id", re.compile(r"^GAP-\d{4}$")),
    "batches.csv": ("batch_id", re.compile(r"^B-\d+(?:\.[A-Z0-9]+)+$")),
    "decisions.csv": ("decision_id", re.compile(r"^DEC-\d{3}$")),
    "saturation_log.csv": ("pass_id", re.compile(r"^PASS-\d{4}$")),
    "coverage_dimensions.csv": ("coverage_row_id", re.compile(r"^COV-\d{4}$")),
    "mandate_coverage.csv": ("mandate_item_id", re.compile(r"^MITEM-\d{4}$")),
    "deliverables.csv": ("deliverable_id", re.compile(r"^DEL-\d{2}$")),
    "customer_segments.csv": ("segment_id", re.compile(r"^SEG-\d{3}$")),
    "operating_models.csv": ("operating_model_id", re.compile(r"^OPM-\d{3}$")),
    "segment_category_relevance.csv": ("relevance_id", re.compile(r"^REL-\d{6}$")),
    "operating_model_comparisons.csv": ("comparison_id", re.compile(r"^OMC-\d{4}$")),
    "phase2_product_assignments.csv": ("assignment_id", re.compile(r"^ASN-\d{6}$")),
    "capability_details.csv": ("detail_id", re.compile(r"^CDT-\d{6}$")),
    "claim_source_evidence.csv": ("evidence_id", re.compile(r"^CSE-\d{6}$")),
    "capability_relationships.csv": ("relationship_id", re.compile(r"^CREL-\d{6}$")),
    "documentation_coverage.csv": ("coverage_unit_id", re.compile(r"^DCV-\d{6}$")),
    "capability_coverage_links.csv": ("link_id", re.compile(r"^CCL-\d{6}$")),
}

SUITABLE_RETRIEVAL = {"retrieved", "retrieved_and_examined"}
RESEARCH_CLASSIFICATIONS = {
    "broad_functional_grouping",
    "independent_capability",
    "supporting_function",
    "configuration_option",
    "business_rule",
    "workflow_step",
    "shared_platform_function",
    "integration_dependent_function",
}
COVERAGE_STATUSES = {
    "Discovered",
    "Retrieved",
    "Reviewed",
    "Capabilities extracted",
    "Reviewed with no new capability",
    "Unavailable",
    "Blocked",
    "Pending",
    "Duplicate",
    "Not applicable",
}
EVIDENCE_NATURES = {
    "documented_procedure",
    "official_capability_description",
    "marketing_claim",
    "inference",
    "unknown",
}
INDEPENDENCE_VALUES = {"yes", "no", "partial", "insufficient evidence"}
WORKFLOW_COMPLETENESS = {
    "operational_sequence_documented",
    "partial_sequence_documented",
    "overview_only",
    "procedure_not_retrieved",
    "source_silent",
}
NATIVE_VALUES = {"native", "externally_integrated", "mixed", "insufficient evidence"}
COMMERCIAL_STANDALONE_VALUES = {
    "separately marketed",
    "not separately marketed",
    "insufficient evidence",
}
REVIEW_SCOPES = {"full_unit", "partial_unit", "not_reviewed", "inaccessible"}
EXTRACTION_SCOPES = {"complete_declared_unit", "selected_sections", "none", "not_applicable"}
OPERATIONAL_VERB = re.compile(
    r"\b(select|open|enter|click|create|assign|check|post|add|review|save|choose|generate|publish|search|update|cancel|transfer|adjust|record|send|enable|disable)\b",
    re.I,
)

RELEVANCE_CLASSES = {
    "Essential",
    "Commonly required",
    "Specialized",
    "Optional",
    "Not applicable",
    "Insufficient evidence",
}

COMPOSITE_UNIQUENESS = {
    "module_dependencies.csv": ("module_id", "depends_on_id", "dependency_type"),
    "role_permission_assignments.csv": ("role_id", "permission_id", "module_id"),
    "commercial_package_memberships.csv": ("offering_id", "member_type", "member_id"),
    "product_capability_mappings.csv": ("product_id", "discovered_capability_id", "feature_id"),
    "competitor_feature_matrix.csv": ("product_id", "discovered_capability_id", "feature_id"),
    "segment_category_relevance.csv": ("entity_type", "entity_id", "category_id"),
    "regional_applicability.csv": ("regional_requirement_id", "jurisdiction_id", "customer_segment_id", "operating_model_id", "category_id"),
    "claim_regional_requirements.csv": ("claim_id", "regional_requirement_id"),
    "company_category_mappings.csv": ("company_id", "category_id"),
    "product_category_mappings.csv": ("product_id", "category_id"),
    "company_product_relationships.csv": ("company_id", "product_id"),
    "capability_details.csv": ("discovered_capability_id",),
    "claim_source_evidence.csv": ("claim_id", "source_id"),
    "capability_relationships.csv": ("from_capability_id", "to_capability_id", "relationship_type"),
}

FOREIGN_KEYS = {
    "software_categories.csv": [
        ("parent_category_id", "software_categories.csv", "category_id", False),
    ],
    "customer_segments.csv": [
        ("parent_segment_id", "customer_segments.csv", "segment_id", False),
    ],
    "segment_category_relevance.csv": [
        ("category_id", "software_categories.csv", "category_id", True),
    ],
    "operating_model_comparisons.csv": [
        ("operating_model_id", "operating_models.csv", "operating_model_id", True),
    ],
    "regional_requirements.csv": [
        ("jurisdiction_id", "jurisdiction_register.csv", "jurisdiction_id", True),
    ],
    "regional_applicability.csv": [
        ("regional_requirement_id", "regional_requirements.csv", "regional_requirement_id", True),
        ("jurisdiction_id", "jurisdiction_register.csv", "jurisdiction_id", True),
        ("category_id", "software_categories.csv", "category_id", False),
        ("customer_segment_id", "customer_segments.csv", "segment_id", False),
        ("operating_model_id", "operating_models.csv", "operating_model_id", False),
    ],
    "claim_regional_requirements.csv": [
        ("claim_id", "evidence_claims.csv", "claim_id", True),
        ("regional_requirement_id", "regional_requirements.csv", "regional_requirement_id", True),
    ],
    "products.csv": [
        ("company_id", "companies.csv", "company_id", True),
        ("category_id", "software_categories.csv", "category_id", True),
    ],
    "company_category_mappings.csv": [
        ("company_id", "companies.csv", "company_id", True),
        ("category_id", "software_categories.csv", "category_id", True),
    ],
    "product_category_mappings.csv": [
        ("product_id", "products.csv", "product_id", True),
        ("category_id", "software_categories.csv", "category_id", True),
    ],
    "company_product_relationships.csv": [
        ("company_id", "companies.csv", "company_id", True),
        ("product_id", "products.csv", "product_id", True),
    ],
    "discovery_seed_reconciliation.csv": [
        ("company_id", "companies.csv", "company_id", False),
        ("product_id", "products.csv", "product_id", False),
    ],
    "ownership_research_leads.csv": [
        ("company_id", "companies.csv", "company_id", False),
        ("product_id", "products.csv", "product_id", False),
    ],
    "corporate_groups.csv": [
        ("canonical_company_id", "companies.csv", "company_id", False),
    ],
    "ownership_relationships.csv": [
        ("company_id", "companies.csv", "company_id", True),
        ("parent_company_id", "companies.csv", "company_id", False),
        ("group_id", "corporate_groups.csv", "group_id", False),
    ],
    "acquisition_history.csv": [
        ("company_id", "companies.csv", "company_id", False),
        ("product_id", "products.csv", "product_id", False),
    ],
    "product_identity_history.csv": [
        ("product_id", "products.csv", "product_id", True),
        ("company_id", "companies.csv", "company_id", True),
    ],
    "identifier_aliases.csv": [
        ("canonical_company_id", "companies.csv", "company_id", False),
        ("canonical_product_id", "products.csv", "product_id", False),
    ],
    "submodules.csv": [("module_id", "modules.csv", "module_id", True)],
    "features.csv": [("submodule_id", "submodules.csv", "submodule_id", True)],
    "modules.csv": [("domain_id", "domains.csv", "domain_id", True)],
    "discovered_capabilities.csv": [
        ("company_id", "companies.csv", "company_id", True),
        ("product_id", "products.csv", "product_id", True),
        ("category_id", "software_categories.csv", "category_id", False),
    ],
    "capability_details.csv": [
        ("discovered_capability_id", "discovered_capabilities.csv", "discovered_capability_id", True),
    ],
    "claim_source_evidence.csv": [
        ("claim_id", "evidence_claims.csv", "claim_id", True),
        ("source_id", "sources.csv", "source_id", True),
    ],
    "capability_relationships.csv": [
        ("from_capability_id", "discovered_capabilities.csv", "discovered_capability_id", True),
        ("to_capability_id", "discovered_capabilities.csv", "discovered_capability_id", True),
    ],
    "documentation_coverage.csv": [
        ("product_id", "products.csv", "product_id", True),
        ("source_id", "sources.csv", "source_id", False),
    ],
    "capability_coverage_links.csv": [
        ("discovered_capability_id", "discovered_capabilities.csv", "discovered_capability_id", True),
        ("claim_id", "evidence_claims.csv", "claim_id", False),
        ("coverage_unit_id", "documentation_coverage.csv", "coverage_unit_id", True),
    ],
    "capability_normalization.csv": [
        ("discovered_capability_id", "discovered_capabilities.csv", "discovered_capability_id", True),
        ("mapped_feature_id", "features.csv", "feature_id", False),
    ],
    "product_capability_mappings.csv": [
        ("product_id", "products.csv", "product_id", True),
        ("discovered_capability_id", "discovered_capabilities.csv", "discovered_capability_id", False),
        ("feature_id", "features.csv", "feature_id", False),
    ],
    "competitor_feature_matrix.csv": [
        ("product_id", "products.csv", "product_id", True),
        ("discovered_capability_id", "discovered_capabilities.csv", "discovered_capability_id", False),
        ("feature_id", "features.csv", "feature_id", False),
    ],
    "role_permission_assignments.csv": [
        ("role_id", "roles.csv", "role_id", True),
        ("permission_id", "permissions.csv", "permission_id", True),
        ("module_id", "modules.csv", "module_id", False),
    ],
    "module_dependencies.csv": [
        ("module_id", "modules.csv", "module_id", True),
        ("depends_on_id", "modules.csv", "module_id", True),
    ],
    "acceptance_criteria.csv": [],
}


def load_schema() -> dict[str, list[str]]:
    return json.loads(SCHEMA.read_text())


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        rows = [{k: (v or "").strip() for k, v in row.items()} for row in reader]
        # drop fully empty rows
        rows = [row for row in rows if any(row.values())]
        return list(reader.fieldnames or []), rows


def split_ids(value: str) -> list[str]:
    if not value:
        return []
    return [part.strip() for part in re.split(r"[,\s]+", value) if part.strip()]


class Validator:
    def __init__(self, data_dir: Path, phase: str = "immediate") -> None:
        self.data_dir = data_dir
        self.phase = phase
        self.schema = load_schema()
        self.errors: list[str] = []
        self.tables: dict[str, list[dict[str, str]]] = {}
        self.headers: dict[str, list[str]] = {}
        self.is_production = data_dir.resolve() == DATA.resolve()

    def fail(self, message: str) -> None:
        self.errors.append(message)

    def load_tables(self) -> None:
        for name in self.schema:
            path = self.data_dir / name
            if not path.exists():
                self.fail(f"missing data file: {name}")
                continue
            header, rows = read_csv(path)
            self.headers[name] = header
            self.tables[name] = rows

    def check_headers_and_row_lengths(self) -> None:
        for name, expected in self.schema.items():
            path = self.data_dir / name
            if not path.exists():
                continue
            with path.open(newline="") as handle:
                reader = csv.reader(handle)
                try:
                    header = next(reader)
                except StopIteration:
                    self.fail(f"empty csv: {name}")
                    continue
            if header != expected:
                self.fail(f"header mismatch in {name}")
            with path.open(newline="") as handle:
                reader = csv.reader(handle)
                next(reader, None)
                for row_number, row in enumerate(reader, start=2):
                    if not row or all(not cell.strip() for cell in row):
                        continue
                    if len(row) != len(expected):
                        self.fail(f"{name}:{row_number} has {len(row)} columns, expected {len(expected)}")

    def check_primary_ids(self) -> None:
        for name, rows in self.tables.items():
            rule = ID_PATTERNS.get(name)
            if not rule:
                continue
            column, pattern = rule
            seen: set[str] = set()
            for index, row in enumerate(rows, start=2):
                value = row.get(column, "")
                if not value:
                    self.fail(f"{name}:{index} missing {column}")
                    continue
                if not pattern.match(value):
                    self.fail(f"{name}:{index} invalid id {value}")
                if value in seen:
                    self.fail(f"{name}:{index} duplicate id {value}")
                seen.add(value)

    def check_composite_uniqueness(self) -> None:
        for name, columns in COMPOSITE_UNIQUENESS.items():
            rows = self.tables.get(name, [])
            seen: set[tuple[str, ...]] = set()
            for index, row in enumerate(rows, start=2):
                key = tuple(row.get(col, "") for col in columns)
                if all(not part for part in key):
                    continue
                if key in seen:
                    self.fail(f"{name}:{index} duplicate composite key {key}")
                seen.add(key)

    def index(self, table: str, column: str) -> set[str]:
        return {row.get(column, "") for row in self.tables.get(table, []) if row.get(column)}

    def check_foreign_keys(self) -> None:
        for name, specs in FOREIGN_KEYS.items():
            rows = self.tables.get(name, [])
            for column, parent_table, parent_column, required in specs:
                parent_ids = self.index(parent_table, parent_column)
                for index, row in enumerate(rows, start=2):
                    value = row.get(column, "")
                    if not value:
                        if required:
                            self.fail(f"{name}:{index} missing required FK {column}")
                        continue
                    # A provided identifier must resolve even when the target registry is still empty.
                    if value not in parent_ids:
                        self.fail(f"{name}:{index} {column}={value} not found in {parent_table}")

    def check_source_refs(self) -> None:
        source_ids = self.index("sources.csv", "source_id")
        for name, rows in self.tables.items():
            if "source_ids" not in (self.headers.get(name) or []):
                continue
            for index, row in enumerate(rows, start=2):
                for source_id in split_ids(row.get("source_ids", "")):
                    if source_id not in source_ids:
                        self.fail(f"{name}:{index} unknown source_id {source_id}")

    def check_verification_statuses(self) -> None:
        for name, rows in self.tables.items():
            if "verification_status" not in (self.headers.get(name) or []):
                continue
            for index, row in enumerate(rows, start=2):
                value = row.get("verification_status", "")
                if value and value not in VERIFICATION_STATUSES:
                    self.fail(f"{name}:{index} unsupported verification_status {value}")

    def check_relevance_entities(self) -> None:
        segment_ids = self.index("customer_segments.csv", "segment_id")
        model_ids = self.index("operating_models.csv", "operating_model_id")
        for index, row in enumerate(self.tables.get("segment_category_relevance.csv", []), start=2):
            entity_type = row.get("entity_type", "")
            entity_id = row.get("entity_id", "")
            relevance = row.get("relevance_class", "")
            if relevance and relevance not in RELEVANCE_CLASSES:
                self.fail(f"segment_category_relevance.csv:{index} unsupported relevance_class {relevance}")
            if entity_type == "customer_segment":
                if entity_id not in segment_ids:
                    self.fail(f"segment_category_relevance.csv:{index} unknown segment {entity_id}")
            elif entity_type == "operating_model":
                if entity_id not in model_ids:
                    self.fail(f"segment_category_relevance.csv:{index} unknown operating model {entity_id}")
            elif entity_type or entity_id:
                self.fail(f"segment_category_relevance.csv:{index} unsupported entity_type {entity_type}")

    def check_applicability_statuses(self) -> None:
        for name in ("regional_requirements.csv", "regional_applicability.csv"):
            field = "applicability" if name == "regional_requirements.csv" else "applicability_status"
            for index, row in enumerate(self.tables.get(name, []), start=2):
                value = row.get(field, "")
                if value and value not in APPLICABILITY_STATUSES:
                    self.fail(f"{name}:{index} unsupported applicability status {value}")

    def check_comparison_classes(self) -> None:
        for name in ("competitor_feature_matrix.csv", "product_capability_mappings.csv"):
            class_field = "classification" if name == "competitor_feature_matrix.csv" else "availability_classification"
            for index, row in enumerate(self.tables.get(name, []), start=2):
                value = row.get(class_field, "")
                if value and value not in COMPARISON_CLASSES:
                    self.fail(f"{name}:{index} unsupported classification {value}")

    def check_company_ownership_cycles(self) -> None:
        parents = {
            row["company_id"]: row.get("parent_company_id", "")
            for row in self.tables.get("companies.csv", [])
            if row.get("company_id")
        }
        company_ids = set(parents)
        for company_id, parent_id in parents.items():
            if parent_id and parent_id not in company_ids:
                self.fail(f"companies.csv parent_company_id {parent_id} not found for {company_id}")
        for start in company_ids:
            seen: set[str] = set()
            current = start
            while current:
                if current in seen:
                    self.fail(f"companies.csv ownership cycle involving {current}")
                    break
                seen.add(current)
                current = parents.get(current, "")

    def check_ownership_reconciliation(self) -> None:
        """B-1.6 ownership, alias, retired-record, and duplicate-identity checks."""
        company_ids = self.index("companies.csv", "company_id")
        product_ids = self.index("products.csv", "product_id")
        products = {row.get("product_id", ""): row for row in self.tables.get("products.csv", [])}
        companies = self.tables.get("companies.csv", [])

        names: dict[str, str] = {}
        for index, row in enumerate(companies, start=2):
            key = (row.get("display_name", "").strip().lower(), row.get("website", "").strip().lower())
            if not key[0]:
                continue
            if key in names:
                self.fail(
                    f"companies.csv:{index} duplicate canonical identity {row.get('display_name')} / {row.get('website')}"
                )
            else:
                names[key] = row.get("company_id", "")

        product_names: dict[tuple[str, str], str] = {}
        for index, row in enumerate(self.tables.get("products.csv", []), start=2):
            if row.get("product_status") == "retired":
                continue
            key = (row.get("company_id", ""), row.get("product_name", "").strip().lower())
            if not key[1]:
                continue
            if key in product_names:
                self.fail(f"products.csv:{index} duplicate current product name {row.get('product_name')}")
            else:
                product_names[key] = row.get("product_id", "")

        parent_links = {
            row.get("company_id", ""): row.get("parent_company_id", "")
            for row in self.tables.get("ownership_relationships.csv", [])
            if row.get("parent_company_id")
            and row.get("relationship_status") not in {"ended", "historical"}
        }
        for start in parent_links:
            seen: set[str] = set()
            current = start
            while current:
                if current in seen:
                    self.fail(f"ownership_relationships.csv ownership cycle involving {current}")
                    break
                seen.add(current)
                current = parent_links.get(current, "")

        for index, row in enumerate(self.tables.get("ownership_relationships.csv", []), start=2):
            rel_type = row.get("relationship_type", "")
            if rel_type and rel_type not in OWNERSHIP_RELATIONSHIP_TYPES:
                self.fail(f"ownership_relationships.csv:{index} unsupported relationship_type {rel_type}")
            if row.get("company_id") and row.get("parent_company_id") and row["company_id"] == row["parent_company_id"]:
                self.fail(f"ownership_relationships.csv:{index} company cannot own itself")
            if row.get("verification_status") in {"VERIFIED", "PARTIALLY VERIFIED"} and not row.get("source_ids"):
                self.fail(f"ownership_relationships.csv:{index} verified relationship requires source_ids")

        retired_ids = set()
        for index, row in enumerate(self.tables.get("duplicate_retired_records.csv", []), start=2):
            retired_id = row.get("retired_or_duplicate_id", "")
            surviving_id = row.get("surviving_id", "")
            record_type = row.get("record_type", "")
            if record_type == "product":
                if retired_id not in product_ids:
                    self.fail(f"duplicate_retired_records.csv:{index} unknown retired product {retired_id}")
                elif products.get(retired_id, {}).get("product_status") != "retired" and row.get("disposition") == "retired":
                    self.fail(f"duplicate_retired_records.csv:{index} {retired_id} is not marked retired")
                if surviving_id and surviving_id not in product_ids:
                    self.fail(f"duplicate_retired_records.csv:{index} unknown surviving product {surviving_id}")
                retired_ids.add(retired_id)
            elif record_type == "company":
                if retired_id not in company_ids:
                    self.fail(f"duplicate_retired_records.csv:{index} unknown retired company {retired_id}")
                if surviving_id and surviving_id not in company_ids:
                    self.fail(f"duplicate_retired_records.csv:{index} unknown surviving company {surviving_id}")

        for index, row in enumerate(self.tables.get("identifier_aliases.csv", []), start=2):
            company_id = row.get("canonical_company_id", "")
            product_id = row.get("canonical_product_id", "")
            if not company_id and not product_id:
                self.fail(f"identifier_aliases.csv:{index} alias requires a canonical company or product")
            if row.get("alias_value") in {company_id, product_id} and row.get("alias_type") != "retired_identifier":
                self.fail(f"identifier_aliases.csv:{index} alias points to itself")

        if self.is_production and self.tables.get("companies.csv"):
            coverage = {
                row.get("coverage_row_id", ""): row
                for row in self.tables.get("coverage_dimensions.csv", [])
            }
            company_cov = coverage.get("COV-0013", {})
            if company_cov and company_cov.get("current_value") != str(len(companies)):
                self.fail("coverage_dimensions.csv COV-0013 does not match companies.csv row count")
            product_cov = coverage.get("COV-0014", {})
            current_products = [
                row for row in self.tables.get("products.csv", []) if row.get("product_status") == "current"
            ]
            if product_cov and product_cov.get("current_value") != str(len(current_products)):
                self.fail("coverage_dimensions.csv COV-0014 does not match current product count")
            unresolved = [
                row for row in companies if row.get("ownership_status") == "ultimate_ownership_unresolved"
            ]
            unresolved_cov = coverage.get("COV-0017", {})
            if unresolved_cov and unresolved_cov.get("current_value") != str(len(unresolved)):
                self.fail("coverage_dimensions.csv COV-0017 does not match unresolved ultimate-ownership count")
            gap_cov = coverage.get("COV-0033", {})
            open_gaps = [row for row in self.tables.get("research_gaps.csv", []) if row.get("status") == "open"]
            if gap_cov and gap_cov.get("current_value") != str(len(open_gaps)):
                self.fail("coverage_dimensions.csv COV-0033 does not match open research-gap count")

        if self.is_production:
            allowed_product_statuses = {"current", "retired", "historical", "transitional"}
            registered_noncurrent = {
                row.get("retired_or_duplicate_id", "")
                for row in self.tables.get("duplicate_retired_records.csv", [])
            }
            for index, row in enumerate(self.tables.get("products.csv", []), start=2):
                status = row.get("product_status", "")
                if status and status not in allowed_product_statuses:
                    self.fail(f"products.csv:{index} unsupported product_status {status}")
                if status in {"retired", "historical", "transitional"} and row.get("product_id") not in registered_noncurrent:
                    self.fail(f"products.csv:{index} non-current product {row.get('product_id')} missing from duplicate_retired_records.csv")

    def source_purpose(self, source_id: str) -> str:
        for row in self.tables.get("sources.csv", []):
            if row.get("source_id") == source_id:
                return row.get("record_purpose", "")
        return ""

    def check_tool_assessment_separation(self) -> None:
        """Tool-assessment sources cannot alone support verified research findings."""
        research_tables = (
            "evidence_claims.csv",
            "standards_requirements.csv",
            "regional_requirements.csv",
            "software_categories.csv",
            "customer_segments.csv",
            "operating_models.csv",
            "segment_category_relevance.csv",
            "operating_model_comparisons.csv",
            "jurisdiction_register.csv",
            "regional_applicability.csv",
            "localization_requirements.csv",
            "regional_discovery_leads.csv",
            "companies.csv",
            "products.csv",
            "company_category_mappings.csv",
            "product_category_mappings.csv",
            "company_product_relationships.csv",
            "discovery_seed_reconciliation.csv",
            "ownership_research_leads.csv",
            "corporate_groups.csv",
            "ownership_relationships.csv",
            "acquisition_history.csv",
            "product_identity_history.csv",
            "discovered_capabilities.csv",
            "product_capability_mappings.csv",
            "competitor_feature_matrix.csv",
            "capability_normalization.csv",
        )
        for name in research_tables:
            for index, row in enumerate(self.tables.get(name, []), start=2):
                status = row.get("verification_status", "")
                if status not in {"VERIFIED", "PARTIALLY VERIFIED"}:
                    continue
                source_ids = split_ids(row.get("source_ids", ""))
                if not source_ids:
                    self.fail(f"{name}:{index} {status} row requires source_ids")
                    continue
                purposes = {self.source_purpose(source_id) for source_id in source_ids}
                if purposes and purposes.issubset({"tool_assessment"}):
                    self.fail(
                        f"{name}:{index} {status} row cannot rely only on tool_assessment sources"
                    )

    def check_evidence_claim_references(self) -> None:
        """Evidence claims and standards rows must cite valid IDs when provided."""
        ref_map = {
            "company_id": ("companies.csv", "company_id"),
            "product_id": ("products.csv", "product_id"),
            "discovered_capability_id": ("discovered_capabilities.csv", "discovered_capability_id"),
            "feature_id": ("features.csv", "feature_id"),
            "requirement_id": ("functional_requirements.csv", "requirement_id"),
            "regional_requirement_id": ("regional_requirements.csv", "regional_requirement_id"),
        }
        for index, row in enumerate(self.tables.get("evidence_claims.csv", []), start=2):
            status = row.get("verification_status", "")
            source_ids = split_ids(row.get("source_ids", ""))
            if status in {"VERIFIED", "PARTIALLY VERIFIED"} and not source_ids:
                self.fail(f"evidence_claims.csv:{index} {status} claim requires source_ids")
            for field, (table, column) in ref_map.items():
                value = row.get(field, "")
                if not value:
                    continue
                parent_ids = self.index(table, column)
                if not parent_ids and table in {
                    "discovered_capabilities.csv",
                    "features.csv",
                    "functional_requirements.csv",
                    "products.csv",
                    "companies.csv",
                }:
                    # Empty parent tables: provided IDs are still invalid.
                    self.fail(f"evidence_claims.csv:{index} {field}={value} not found in {table}")
                    continue
                if value not in parent_ids:
                    self.fail(f"evidence_claims.csv:{index} {field}={value} not found in {table}")
            requirement_id = row.get("requirement_id", "")
            if requirement_id.startswith("REGREQ-"):
                self.fail(
                    f"evidence_claims.csv:{index} requirement_id={requirement_id} is a regional requirement; use claim_regional_requirements.csv"
                )
        if self.is_production:
            linked = {
                row.get("claim_id", "")
                for row in self.tables.get("claim_regional_requirements.csv", [])
            }
            for claim_number in range(38, 48):
                claim_id = f"CLM-{claim_number:06d}"
                if claim_id not in linked:
                    self.fail(f"{claim_id} missing claim_regional_requirements.csv reference")

        for index, row in enumerate(self.tables.get("standards_requirements.csv", []), start=2):
            status = row.get("verification_status", "")
            source_ids = split_ids(row.get("source_ids", ""))
            if status in {"VERIFIED", "PARTIALLY VERIFIED"} and not source_ids:
                self.fail(f"standards_requirements.csv:{index} {status} row requires source_ids")
            if not row.get("standard_name") or not row.get("requirement_summary"):
                if row.get("standard_requirement_id"):
                    self.fail(f"standards_requirements.csv:{index} missing required fields")

    def check_decision_consistency(self) -> None:
        decision_rows = {row["decision_id"]: row for row in self.tables.get("decisions.csv", []) if row.get("decision_id")}
        decision_log = (ROOT / "00_governance" / "DECISION_LOG.md").read_text()
        for decision_id in decision_rows:
            if decision_id not in decision_log:
                self.fail(f"decision {decision_id} missing from DECISION_LOG.md")

    def check_acceptance_criteria_traceability(self) -> None:
        ac_ids = self.index("acceptance_criteria.csv", "acceptance_criterion_id")
        for index, row in enumerate(self.tables.get("requirements_traceability.csv", []), start=2):
            ac = row.get("acceptance_criterion_id", "")
            if ac and ac not in ac_ids:
                self.fail(f"requirements_traceability.csv:{index} unknown acceptance_criterion_id {ac}")

    def check_progress_counts(self) -> None:
        progress = (ROOT / "RESEARCH_PROGRESS.md").read_text()
        # Only enforce zeros vs non-zeros when production research tables are empty.
        if self.tables.get("companies.csv") and "Discovered companies | 0 |" in progress.replace("`", ""):
            # markdown table formatting varies; soft check by exact pattern used in progress file
            if "| Discovered companies | 0 |" in progress and len(self.tables["companies.csv"]) > 0:
                self.fail("progress dashboard shows 0 companies but companies.csv has rows")
        if self.is_production and self.tables.get("companies.csv"):
            expected = {
                "Discovered companies": str(len(self.tables.get("companies.csv", []))),
                "Evidence claims": str(len(self.tables.get("evidence_claims.csv", []))),
                "Open research gaps": str(sum(1 for row in self.tables.get("research_gaps.csv", []) if row.get("status") == "open")),
            }
            expected["Discovered capabilities"] = str(len(self.tables.get("discovered_capabilities.csv", [])))
            research_sources = [
                row for row in self.tables.get("sources.csv", []) if row.get("record_purpose") == "research"
            ]
            expected["Research sources"] = str(len(research_sources))
            expected["Total sources"] = str(len(self.tables.get("sources.csv", [])))
            for label, value in expected.items():
                if f"| {label} | {value} |" not in progress:
                    self.fail(f"progress dashboard {label} does not match canonical count {value}")
        batches = {row.get("batch_id", ""): row for row in self.tables.get("batches.csv", [])}
        batch = batches.get("B-1.7", {})
        if self.is_production and batch.get("status") == "Complete":
            authorization = batch.get("authorization_status", "")
            if "not sponsor-approved" not in authorization and "sponsor-accepted limitations" not in authorization:
                self.fail("B-1.7 completion must not record Phase 1 sponsor approval")
        if self.is_production:
            mandate_rows = self.tables.get("mandate_coverage.csv", [])
            if f"| Mandate coverage rows | {len(mandate_rows)} |" not in progress:
                self.fail(f"progress dashboard Mandate coverage rows does not match canonical count {len(mandate_rows)}")

    def check_matrix_requires_capability_or_feature(self) -> None:
        for index, row in enumerate(self.tables.get("competitor_feature_matrix.csv", []), start=2):
            if not row.get("discovered_capability_id") and not row.get("feature_id"):
                self.fail(f"competitor_feature_matrix.csv:{index} requires discovered_capability_id or feature_id")

    def check_links(self) -> None:
        for path in ROOT.rglob("*.md"):
            if "fixtures" in path.parts:
                continue
            text = path.read_text()
            for target in LINK_RE.findall(text):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                clean = target.split("#", 1)[0]
                if not clean:
                    continue
                resolved = (path.parent / clean).resolve()
                if not resolved.exists():
                    self.fail(f"broken link in {path.relative_to(ROOT)}: {target}")

    def check_required_control_files(self) -> None:
        required = [
            "README.md",
            "RESEARCH_PLAN.md",
            "RESEARCH_PROGRESS.md",
            "MASTER_INDEX.md",
            "RESEARCH_METHODOLOGY.md",
            "CHANGELOG.md",
            "schemas/csv_headers.json",
            "00_governance/DECISION_LOG.md",
            "00_governance/mandates/ORIGINAL_RESEARCH_MANDATE.md",
            "00_governance/mandates/APPROVED_RESEARCH_MANDATE.md",
        ]
        for relative in required:
            if not (ROOT / relative).exists():
                self.fail(f"missing {relative}")

    def check_company_product_discovery(self) -> None:
        """Phase 1 company and product rows need structured references, not notes alone."""
        companies = self.tables.get("companies.csv", [])
        products = self.tables.get("products.csv", [])
        if not companies and not products:
            return
        product_ids = self.index("products.csv", "product_id")
        company_maps = {
            (row.get("company_id", ""), row.get("category_id", ""))
            for row in self.tables.get("company_category_mappings.csv", [])
        }
        product_maps = {
            (row.get("product_id", ""), row.get("category_id", ""))
            for row in self.tables.get("product_category_mappings.csv", [])
        }
        relationships = {
            (row.get("company_id", ""), row.get("product_id", ""))
            for row in self.tables.get("company_product_relationships.csv", [])
        }
        products_by_company: dict[str, set[str]] = {}
        for index, row in enumerate(products, start=2):
            company_id = row.get("company_id", "")
            product_id = row.get("product_id", "")
            category_id = row.get("category_id", "")
            products_by_company.setdefault(company_id, set()).add(product_id)
            if row.get("verification_status") in {"VERIFIED", "PARTIALLY VERIFIED"} and not row.get("source_ids"):
                self.fail(f"products.csv:{index} verified product requires source_ids")
            if (product_id, category_id) not in product_maps:
                self.fail(f"products.csv:{index} primary category {category_id} missing from product_category_mappings.csv")
            if (company_id, product_id) not in relationships:
                self.fail(f"products.csv:{index} missing company_product_relationships.csv row")
            if row.get("product_name", "").lower() in {"edition", "tier", "plan"}:
                self.fail(f"products.csv:{index} edition or tier recorded as a product")
        for index, row in enumerate(companies, start=2):
            company_id = row.get("company_id", "")
            if not row.get("verification_status"):
                self.fail(f"companies.csv:{index} missing verification_status")
            if row.get("verification_status") in {"VERIFIED", "PARTIALLY VERIFIED"} and not row.get("source_ids"):
                self.fail(f"companies.csv:{index} verified company requires source_ids")
            if not row.get("website"):
                self.fail(f"companies.csv:{index} missing official website")
            if not row.get("inclusion_reason"):
                self.fail(f"companies.csv:{index} missing inclusion_reason")
            associated = split_ids(row.get("associated_product_ids", ""))
            if not associated:
                self.fail(f"companies.csv:{index} missing associated_product_ids")
            for product_id in associated:
                if product_id not in product_ids:
                    self.fail(f"companies.csv:{index} associated product {product_id} not found")
                elif product_id not in products_by_company.get(company_id, set()):
                    self.fail(f"companies.csv:{index} associated product {product_id} belongs to another company")
            for category_id in split_ids(row.get("software_category_ids", "")):
                if (company_id, category_id) not in company_maps:
                    self.fail(f"companies.csv:{index} category {category_id} missing from company_category_mappings.csv")
        if self.tables.get("discovery_seed_reconciliation.csv") is not None and companies:
            if len(self.tables.get("discovery_seed_reconciliation.csv", [])) < 110:
                self.fail("discovery_seed_reconciliation.csv does not cover the original mandate seeds")
            company_ids = self.index("companies.csv", "company_id")
            product_ids = self.index("products.csv", "product_id")
            for index, row in enumerate(self.tables.get("discovery_seed_reconciliation.csv", []), start=2):
                disposition = row.get("disposition", "")
                if not disposition:
                    self.fail(f"discovery_seed_reconciliation.csv:{index} missing disposition")
                if row.get("company_id") and row["company_id"] not in company_ids:
                    self.fail(f"discovery_seed_reconciliation.csv:{index} unknown company_id {row['company_id']}")
                if row.get("product_id") and row["product_id"] not in product_ids:
                    self.fail(f"discovery_seed_reconciliation.csv:{index} unknown product_id {row['product_id']}")
                if disposition == "Discovered and included" and (not row.get("company_id") or not row.get("product_id")):
                    self.fail(f"discovery_seed_reconciliation.csv:{index} included seed requires company_id and product_id")

        segment_ids = self.index("customer_segments.csv", "segment_id")
        model_ids = self.index("operating_models.csv", "operating_model_id")
        for index, row in enumerate(self.tables.get("segment_category_relevance.csv", []), start=2):
            entity_type = row.get("entity_type", "")
            entity_id = row.get("entity_id", "")
            if entity_type in {"segment", "customer_segment"} and entity_id and entity_id not in segment_ids:
                self.fail(f"segment_category_relevance.csv:{index} unknown segment {entity_id}")
            if entity_type == "operating_model" and entity_id and entity_id not in model_ids:
                self.fail(f"segment_category_relevance.csv:{index} unknown operating model {entity_id}")

        regional_ids = self.index("regional_requirements.csv", "regional_requirement_id")
        for index, row in enumerate(self.tables.get("claim_regional_requirements.csv", []), start=2):
            requirement_id = row.get("regional_requirement_id", "")
            if requirement_id and requirement_id not in regional_ids:
                self.fail(f"claim_regional_requirements.csv:{index} unknown regional requirement {requirement_id}")

    def check_mandate_coverage_completeness(self) -> None:
        """Original mandatory mandate records and all 33 final deliverables must remain present."""
        if not self.is_production:
            return
        rows = {row.get("mandate_item_id", ""): row for row in self.tables.get("mandate_coverage.csv", [])}
        required_deliverables = [f"MITEM-{index:04d}" for index in range(1, 34)]
        required_requirements = [f"MITEM-{index:04d}" for index in range(101, 127)]
        for item_id in required_deliverables + required_requirements:
            row = rows.get(item_id)
            if not row:
                self.fail(f"mandate_coverage.csv missing original mandate record {item_id}")
                continue
            for field in (
                "item_type",
                "original_section",
                "description",
                "responsible_phase",
                "responsible_batch",
                "canonical_output",
                "completion_criteria_ref",
                "current_status",
            ):
                if not row.get(field):
                    self.fail(f"mandate_coverage.csv {item_id} missing {field}")
        deliverable_ids = self.index("deliverables.csv", "deliverable_id")
        for index in range(1, 34):
            deliverable_id = f"DEL-{index:02d}"
            if deliverable_id not in deliverable_ids:
                self.fail(f"deliverables.csv missing final deliverable {deliverable_id}")
        if len(self.tables.get("deliverables.csv", [])) != 33:
            self.fail("deliverables.csv must contain all 33 final deliverables")

    def check_pre_phase2_competitor_records(self) -> None:
        """VAL-B2 checks for discovered capabilities, claims, and pre-taxonomy mappings."""
        companies = {row.get("company_id", ""): row for row in self.tables.get("companies.csv", [])}
        products = {row.get("product_id", ""): row for row in self.tables.get("products.csv", [])}
        categories = self.index("software_categories.csv", "category_id")
        sources = {row.get("source_id", ""): row for row in self.tables.get("sources.csv", [])}
        relationships = {
            (row.get("company_id", ""), row.get("product_id", ""))
            for row in self.tables.get("company_product_relationships.csv", [])
        }
        claims = self.tables.get("evidence_claims.csv", [])
        claims_by_capability: dict[str, list[dict[str, str]]] = defaultdict(list)
        for claim in claims:
            capability_id = claim.get("discovered_capability_id", "")
            if capability_id:
                claims_by_capability[capability_id].append(claim)

        feature_ids = self.index("features.csv", "feature_id")
        capability_ids = self.index("discovered_capabilities.csv", "discovered_capability_id")
        seen_terms: dict[tuple[str, str], str] = {}

        for index, row in enumerate(self.tables.get("discovered_capabilities.csv", []), start=2):
            capability_id = row.get("discovered_capability_id", "")
            company_id = row.get("company_id", "")
            product_id = row.get("product_id", "")
            category_id = row.get("category_id", "")
            if not row.get("vendor_term"):
                self.fail(f"discovered_capabilities.csv:{index} missing vendor terminology")
            if not row.get("capability_description"):
                self.fail(f"discovered_capabilities.csv:{index} missing capability description")
            if company_id and company_id not in companies:
                self.fail(f"discovered_capabilities.csv:{index} unknown company_id {company_id}")
            if product_id and product_id not in products:
                self.fail(f"discovered_capabilities.csv:{index} unknown product_id {product_id}")
            if category_id and category_id not in categories:
                self.fail(f"discovered_capabilities.csv:{index} unknown category_id {category_id}")
            if not category_id:
                self.fail(f"discovered_capabilities.csv:{index} missing category_id")
            product = products.get(product_id, {})
            if product_id and company_id and product.get("company_id") and product.get("company_id") != company_id:
                self.fail(
                    f"discovered_capabilities.csv:{index} company_id {company_id} does not match product {product_id}"
                )
            if company_id and product_id and (company_id, product_id) not in relationships:
                self.fail(
                    f"discovered_capabilities.csv:{index} missing company-product relationship {company_id}/{product_id}"
                )
            term_key = (product_id, row.get("vendor_term", "").strip().lower())
            if term_key[0] and term_key[1]:
                if term_key in seen_terms:
                    self.fail(
                        f"discovered_capabilities.csv:{index} duplicate capability term {row.get('vendor_term')} for {product_id}"
                    )
                else:
                    seen_terms[term_key] = capability_id
            mapped = split_ids(row.get("mapped_feature_ids", ""))
            for feature_id in mapped:
                if feature_id not in feature_ids:
                    self.fail(
                        f"discovered_capabilities.csv:{index} mapped_feature_ids {feature_id} not found in features.csv"
                    )
            source_ids = split_ids(row.get("source_ids", ""))
            for source_id in source_ids:
                if source_id not in sources:
                    self.fail(f"discovered_capabilities.csv:{index} unknown source_id {source_id}")
            status = row.get("verification_status", "")
            if status in {"VERIFIED", "PARTIALLY VERIFIED"}:
                if not source_ids:
                    self.fail(f"discovered_capabilities.csv:{index} {status} capability requires source_ids")
                supporting = claims_by_capability.get(capability_id, [])
                if not supporting:
                    self.fail(
                        f"discovered_capabilities.csv:{index} {status} capability requires a supporting evidence claim"
                    )
                precise = False
                research_support = False
                tool_only = True
                for claim in supporting:
                    claim_sources = split_ids(claim.get("source_ids", ""))
                    if claim.get("company_id") and claim.get("company_id") != company_id:
                        self.fail(
                            f"discovered_capabilities.csv:{index} supporting claim {claim.get('claim_id')} company mismatch"
                        )
                    if claim.get("product_id") and claim.get("product_id") != product_id:
                        self.fail(
                            f"discovered_capabilities.csv:{index} supporting claim {claim.get('claim_id')} product mismatch"
                        )
                    if claim.get("feature_id") and not feature_ids:
                        self.fail(
                            f"discovered_capabilities.csv:{index} supporting claim {claim.get('claim_id')} assigns a canonical feature ID before taxonomy"
                        )
                    overlap = set(claim_sources) & set(source_ids)
                    purposes = {sources.get(source_id, {}).get("record_purpose", "") for source_id in claim_sources}
                    if claim_sources and not purposes.issubset({"tool_assessment"}):
                        tool_only = False
                    if (
                        overlap
                        and claim.get("verification_status") in {"VERIFIED", "PARTIALLY VERIFIED"}
                        and claim.get("claim_statement")
                        and any(sources.get(source_id, {}).get("record_purpose") == "research" for source_id in overlap)
                    ):
                        precise = True
                        research_support = True
                verified_claim = any(
                    claim.get("verification_status") == "VERIFIED"
                    and set(split_ids(claim.get("source_ids", ""))) & set(source_ids)
                    for claim in supporting
                )
                if status == "VERIFIED" and not verified_claim:
                    self.fail(
                        f"discovered_capabilities.csv:{index} VERIFIED capability requires a VERIFIED supporting claim"
                    )
                if status == "VERIFIED" and not precise:
                    self.fail(
                        f"discovered_capabilities.csv:{index} VERIFIED capability lacks precise supporting evidence"
                    )
                if status == "VERIFIED":
                    unsuitable = [
                        source_id
                        for source_id in source_ids
                        if sources.get(source_id, {}).get("retrieval_result") not in SUITABLE_RETRIEVAL
                    ]
                    if unsuitable:
                        self.fail(
                            f"discovered_capabilities.csv:{index} VERIFIED capability relies on inadequately retrieved source {unsuitable[0]}"
                        )
                if status in {"VERIFIED", "PARTIALLY VERIFIED"} and supporting and tool_only:
                    self.fail(
                        f"discovered_capabilities.csv:{index} {status} capability cannot rely only on tool_assessment sources"
                    )
                if status in {"VERIFIED", "PARTIALLY VERIFIED"} and supporting and not research_support and not precise:
                    self.fail(
                        f"discovered_capabilities.csv:{index} {status} capability source IDs are not tied to a supporting research claim"
                    )

        for index, row in enumerate(claims, start=2):
            capability_id = row.get("discovered_capability_id", "")
            if capability_id and capability_id not in capability_ids:
                self.fail(f"evidence_claims.csv:{index} unknown discovered_capability_id {capability_id}")
            if capability_id and row.get("feature_id") and not feature_ids:
                self.fail(
                    f"evidence_claims.csv:{index} capability claim must not assign canonical feature_id before taxonomy"
                )
            if capability_id and row.get("verification_status") == "VERIFIED":
                evidence_rows = [
                    item
                    for item in self.tables.get("claim_source_evidence.csv", [])
                    if item.get("claim_id") == row.get("claim_id")
                ]
                located = [
                    item
                    for item in evidence_rows
                    if item.get("passage_locator") or item.get("chapter_or_section") or item.get("page_number")
                ]
                if not located:
                    self.fail(
                        f"evidence_claims.csv:{index} VERIFIED capability claim lacks evidence-location information"
                    )
                for item in evidence_rows:
                    source = sources.get(item.get("source_id", ""), {})
                    if source and item.get("exact_url") and item.get("exact_url") != source.get("source_url"):
                        self.fail(
                            f"claim_source_evidence.csv claim {row.get('claim_id')} exact_url does not match source {item.get('source_id')}"
                        )
                    if item.get("retrieval_status") not in SUITABLE_RETRIEVAL:
                        self.fail(
                            f"evidence_claims.csv:{index} VERIFIED claim relies on inadequately retrieved source {item.get('source_id')}"
                        )
                natures = {item.get("evidence_nature") for item in evidence_rows if item.get("evidence_nature")}
                if natures and natures <= {"marketing_claim"}:
                    self.fail(
                        f"evidence_claims.csv:{index} VERIFIED claim cannot rely only on a marketing claim"
                    )

        seen_mappings: set[tuple[str, str]] = set()
        for index, row in enumerate(self.tables.get("product_capability_mappings.csv", []), start=2):
            product_id = row.get("product_id", "")
            capability_id = row.get("discovered_capability_id", "")
            feature_id = row.get("feature_id", "")
            classification = row.get("availability_classification", "")
            if not capability_id and not feature_id:
                self.fail(f"product_capability_mappings.csv:{index} requires discovered_capability_id or feature_id")
            if feature_id and feature_id not in feature_ids:
                self.fail(f"product_capability_mappings.csv:{index} feature_id={feature_id} not found in features.csv")
            if feature_id and not feature_ids:
                self.fail(
                    f"product_capability_mappings.csv:{index} pre-taxonomy mapping cannot reference feature_id {feature_id}"
                )
            if capability_id:
                capability = next(
                    (
                        item
                        for item in self.tables.get("discovered_capabilities.csv", [])
                        if item.get("discovered_capability_id") == capability_id
                    ),
                    None,
                )
                if capability is None:
                    self.fail(f"product_capability_mappings.csv:{index} unknown discovered_capability_id {capability_id}")
                elif capability.get("product_id") != product_id:
                    self.fail(
                        f"product_capability_mappings.csv:{index} capability {capability_id} does not belong to {product_id}"
                    )
                key = (product_id, capability_id)
                if key in seen_mappings:
                    self.fail(f"product_capability_mappings.csv:{index} duplicate product-capability mapping {key}")
                seen_mappings.add(key)
            if not classification:
                self.fail(f"product_capability_mappings.csv:{index} missing availability_classification")
            status = row.get("verification_status", "")
            source_ids = split_ids(row.get("source_ids", ""))
            if capability_id and source_ids:
                capability = next(
                    (
                        item
                        for item in self.tables.get("discovered_capabilities.csv", [])
                        if item.get("discovered_capability_id") == capability_id
                    ),
                    {},
                )
                product = products.get(product_id, {})
                company = companies.get(product.get("company_id", ""), {})
                allowed_names = {
                    company.get("display_name", "").strip().lower(),
                    company.get("legal_name", "").strip().lower(),
                }
                claim_sources = set()
                for claim in claims_by_capability.get(capability_id, []):
                    claim_sources.update(split_ids(claim.get("source_ids", "")))
                for source_id in source_ids:
                    source = sources.get(source_id, {})
                    source_company = source.get("company_name", "").strip().lower()
                    legal = company.get("legal_name", "").strip().lower()
                    name_matches = source_company in allowed_names or (
                        legal and (legal in source_company or source_company in legal)
                    )
                    if source_company and not name_matches:
                        self.fail(
                            f"product_capability_mappings.csv:{index} source {source_id} belongs to an unrelated competitor"
                        )
                    if claim_sources and source_id not in claim_sources and source_id not in split_ids(capability.get("source_ids", "")):
                        self.fail(
                            f"product_capability_mappings.csv:{index} source {source_id} is not consistent with the capability claim sources"
                        )
            if status in {"VERIFIED", "PARTIALLY VERIFIED"}:
                if not source_ids:
                    self.fail(f"product_capability_mappings.csv:{index} {status} mapping requires source_ids")
                purposes = {sources.get(source_id, {}).get("record_purpose", "") for source_id in source_ids}
                if purposes and purposes.issubset({"tool_assessment"}):
                    self.fail(
                        f"product_capability_mappings.csv:{index} {status} mapping cannot rely only on tool_assessment sources"
                    )
                capability = next(
                    (
                        item
                        for item in self.tables.get("discovered_capabilities.csv", [])
                        if item.get("discovered_capability_id") == capability_id
                    ),
                    {},
                )
                if status == "VERIFIED" and capability.get("verification_status") not in {
                    "VERIFIED",
                    "PARTIALLY VERIFIED",
                }:
                    self.fail(
                        f"product_capability_mappings.csv:{index} VERIFIED mapping requires a verified or partially verified capability"
                    )

        for index, row in enumerate(self.tables.get("competitor_feature_matrix.csv", []), start=2):
            feature_id = row.get("feature_id", "")
            if feature_id and feature_id not in feature_ids:
                self.fail(f"competitor_feature_matrix.csv:{index} feature_id={feature_id} not found in features.csv")
            capability_id = row.get("discovered_capability_id", "")
            if capability_id and capability_id not in capability_ids:
                self.fail(f"competitor_feature_matrix.csv:{index} unknown discovered_capability_id {capability_id}")

        for index, row in enumerate(self.tables.get("capability_normalization.csv", []), start=2):
            feature_id = row.get("mapped_feature_id", "")
            if feature_id and feature_id not in feature_ids:
                self.fail(f"capability_normalization.csv:{index} mapped_feature_id={feature_id} not found in features.csv")

        if self.is_production and self.tables.get("phase2_product_assignments.csv") is not None:
            assigned_products = [
                row.get("product_id", "") for row in self.tables.get("phase2_product_assignments.csv", [])
            ]
            product_ids = self.index("products.csv", "product_id")
            if product_ids and set(assigned_products) != product_ids:
                missing = sorted(product_ids - set(assigned_products))
                extra = sorted(set(assigned_products) - product_ids)
                if missing:
                    self.fail(f"phase2_product_assignments.csv missing products: {', '.join(missing[:12])}")
                if extra:
                    self.fail(f"phase2_product_assignments.csv unknown products: {', '.join(extra[:12])}")
            if len(assigned_products) != len(set(assigned_products)):
                self.fail("phase2_product_assignments.csv has more than one assignment for a product")
            batch_ids = self.index("batches.csv", "batch_id")
            company_ids = self.index("companies.csv", "company_id")
            for index, row in enumerate(self.tables.get("phase2_product_assignments.csv", []), start=2):
                if row.get("company_id") not in company_ids:
                    self.fail(f"phase2_product_assignments.csv:{index} unknown company_id {row.get('company_id')}")
                product = products.get(row.get("product_id", ""), {})
                if product and product.get("company_id") != row.get("company_id"):
                    self.fail(
                        f"phase2_product_assignments.csv:{index} company_id does not match product {row.get('product_id')}"
                    )
                if row.get("phase2_batch_id") not in batch_ids:
                    self.fail(
                        f"phase2_product_assignments.csv:{index} unknown phase2_batch_id {row.get('phase2_batch_id')}"
                    )
                if row.get("primary_category_id") not in categories:
                    self.fail(
                        f"phase2_product_assignments.csv:{index} unknown primary_category_id {row.get('primary_category_id')}"
                    )
                for field in (
                    "research_priority",
                    "investigation_depth",
                    "identity_verification_requirements",
                    "evidence_requirements",
                    "research_status",
                    "completion_criteria",
                    "dependencies",
                ):
                    if not row.get(field):
                        self.fail(f"phase2_product_assignments.csv:{index} missing {field}")

    def check_phase2_detail_records(self) -> None:
        """Require auditable detail, relationship, and coverage records once capabilities exist."""
        capabilities = self.tables.get("discovered_capabilities.csv", [])
        if not capabilities:
            return
        details = {
            row.get("discovered_capability_id", ""): row
            for row in self.tables.get("capability_details.csv", [])
        }
        for index, row in enumerate(capabilities, start=2):
            capability_id = row.get("discovered_capability_id", "")
            detail = details.get(capability_id)
            if detail is None:
                self.fail(f"discovered_capabilities.csv:{index} missing capability detail record")
                continue
            classification = detail.get("research_classification", "")
            if classification not in RESEARCH_CLASSIFICATIONS:
                self.fail(f"capability_details.csv {capability_id} unsupported research_classification {classification}")
            if not detail.get("record_status"):
                self.fail(f"capability_details.csv {capability_id} missing record_status")
            if row.get("verification_status") == "VERIFIED" and detail.get("evidence_verification_level") != "VERIFIED":
                self.fail(f"capability_details.csv {capability_id} verification level does not match capability")
            if row.get("mapped_feature_ids") and not self.tables.get("features.csv"):
                self.fail(f"discovered_capabilities.csv:{index} premature canonical feature mapping")
        related = set()
        seen_relationships: set[tuple[str, str, str]] = set()
        capabilities_by_id = {
            row.get("discovered_capability_id", ""): row
            for row in capabilities
        }
        grouping_graph: dict[str, set[str]] = defaultdict(set)
        supersede_graph: dict[str, set[str]] = defaultdict(set)
        for index, row in enumerate(self.tables.get("capability_relationships.csv", []), start=2):
            related.add(row.get("from_capability_id", ""))
            related.add(row.get("to_capability_id", ""))
            rel_type = row.get("relationship_type", "")
            if rel_type not in {
                "grouping_member",
                "split_from",
                "supports",
                "supersedes",
                "comparison",
            }:
                self.fail(f"capability_relationships.csv:{index} unsupported relationship_type")
            key = (
                row.get("from_capability_id", ""),
                row.get("to_capability_id", ""),
                rel_type,
            )
            if key in seen_relationships:
                self.fail(f"capability_relationships.csv:{index} duplicate relationship")
            seen_relationships.add(key)
            source = capabilities_by_id.get(row.get("from_capability_id", ""), {})
            target = capabilities_by_id.get(row.get("to_capability_id", ""), {})
            if rel_type in {"grouping_member", "split_from"}:
                if source and target and source.get("product_id") != target.get("product_id"):
                    self.fail(
                        f"capability_relationships.csv:{index} vendor-specific {rel_type} crosses products"
                    )
                parent = details.get(row.get("to_capability_id", ""), {})
                child = details.get(row.get("from_capability_id", ""), {})
                if parent and parent.get("research_classification") != "broad_functional_grouping":
                    self.fail(
                        f"capability_relationships.csv:{index} {rel_type} direction requires the target to be a broad functional grouping"
                    )
                if child and child.get("research_classification") == "broad_functional_grouping":
                    self.fail(
                        f"capability_relationships.csv:{index} {rel_type} child must not itself be a broad functional grouping"
                    )
                grouping_graph[row.get("from_capability_id", "")].add(row.get("to_capability_id", ""))
            if rel_type == "supersedes":
                supersede_graph[row.get("from_capability_id", "")].add(row.get("to_capability_id", ""))
            if rel_type == "comparison" and source and target and source.get("product_id") == target.get("product_id"):
                self.fail(
                    f"capability_relationships.csv:{index} comparison relationship is reserved for cross-vendor comparison"
                )
        if self._has_cycle(grouping_graph):
            self.fail("capability_relationships.csv circular grouping relationship")
        if self._has_cycle(supersede_graph):
            self.fail("capability_relationships.csv circular supersession relationship")
        evidence_by_capability: dict[str, list[dict[str, str]]] = defaultdict(list)
        claims_by_id = {row.get("claim_id", ""): row for row in self.tables.get("evidence_claims.csv", [])}
        for evidence in self.tables.get("claim_source_evidence.csv", []):
            claim = claims_by_id.get(evidence.get("claim_id", ""), {})
            capability_id = claim.get("discovered_capability_id", "")
            if capability_id:
                evidence_by_capability[capability_id].append(evidence)
        for capability_id, detail in details.items():
            if detail.get("record_status") == "superseded" and capability_id not in related:
                self.fail(f"capability_details.csv {capability_id} superseded without a relationship record")
            independence = detail.get("works_independently", "")
            if independence not in INDEPENDENCE_VALUES:
                self.fail(f"capability_details.csv {capability_id} unsupported works_independently {independence}")
            if detail.get("workflow_completeness", "") not in WORKFLOW_COMPLETENESS:
                self.fail(f"capability_details.csv {capability_id} unsupported workflow_completeness")
            if detail.get("native_or_integrated", "") not in NATIVE_VALUES:
                self.fail(f"capability_details.csv {capability_id} unsupported native_or_integrated")
            if detail.get("commercial_standalone_availability", "") not in COMMERCIAL_STANDALONE_VALUES:
                self.fail(f"capability_details.csv {capability_id} unsupported commercial_standalone_availability")
            external = detail.get("external_system_required", "").strip().lower()
            classification = detail.get("research_classification", "")
            if classification == "integration_dependent_function" and external in {"", "no"}:
                self.fail(
                    f"capability_details.csv {capability_id} integration-dependent function requires an external system"
                )
            if classification == "independent_capability" and external.startswith("yes"):
                self.fail(
                    f"capability_details.csv {capability_id} independent classification conflicts with a required external system"
                )
            if independence == "yes":
                if not detail.get("independence_evidence"):
                    self.fail(f"capability_details.csv {capability_id} affirmative independence lacks evidence")
                if external.startswith("yes"):
                    self.fail(f"capability_details.csv {capability_id} affirmative independence conflicts with an external system")
            locators = []
            for evidence in evidence_by_capability.get(capability_id, []):
                locators.extend(
                    [
                        evidence.get("chapter_or_section", ""),
                        evidence.get("passage_locator", ""),
                    ]
                )
            workflow = detail.get("workflow_steps", "").strip()
            if workflow and any(workflow == locator.strip() for locator in locators if locator.strip()):
                self.fail(f"capability_details.csv {capability_id} workflow_steps is a documentation locator")
            if detail.get("workflow_completeness") == "operational_sequence_documented" and not OPERATIONAL_VERB.search(workflow):
                self.fail(
                    f"capability_details.csv {capability_id} documented workflow lacks an operational sequence"
                )
        if self.is_production:
            present = {row.get("discovered_capability_id", "") for row in capabilities}
            for number in range(1, 161):
                capability_id = f"DCAP-{number:06d}"
                if capability_id not in present:
                    self.fail(f"historical capability identifier {capability_id} is missing")
        for index, row in enumerate(self.tables.get("documentation_coverage.csv", []), start=2):
            status = row.get("coverage_status", "")
            if status not in COVERAGE_STATUSES:
                self.fail(f"documentation_coverage.csv:{index} unsupported coverage_status {status}")
            if status == "Not applicable" and not row.get("disposition_justification"):
                self.fail(f"documentation_coverage.csv:{index} Not applicable requires a justification")
            if row.get("review_scope", "") not in REVIEW_SCOPES:
                self.fail(f"documentation_coverage.csv:{index} unsupported review_scope")
            if row.get("extraction_scope", "") not in EXTRACTION_SCOPES:
                self.fail(f"documentation_coverage.csv:{index} unsupported extraction_scope")
            if row.get("extraction_scope") == "complete_declared_unit" and row.get("pending_subsections"):
                self.fail(
                    f"documentation_coverage.csv:{index} complete extraction cannot retain pending subsections"
                )
            if status == "Capabilities extracted" and row.get("extraction_scope") == "complete_declared_unit" and row.get("review_scope") != "full_unit":
                self.fail(
                    f"documentation_coverage.csv:{index} complete extraction requires full documentation-unit review"
                )
        for index, row in enumerate(self.tables.get("claim_source_evidence.csv", []), start=2):
            nature = row.get("evidence_nature", "")
            if nature and nature not in EVIDENCE_NATURES:
                self.fail(f"claim_source_evidence.csv:{index} unsupported evidence_nature {nature}")

    def _has_cycle(self, graph: dict[str, set[str]]) -> bool:
        visiting: set[str] = set()
        visited: set[str] = set()

        def walk(node: str) -> bool:
            if node in visiting:
                return True
            if node in visited:
                return False
            visiting.add(node)
            for nxt in graph.get(node, set()):
                if walk(nxt):
                    return True
            visiting.remove(node)
            visited.add(node)
            return False

        return any(walk(node) for node in list(graph))

    def run_immediate(self) -> None:
        if self.is_production:
            self.check_required_control_files()
        self.load_tables()
        self.check_headers_and_row_lengths()
        self.check_primary_ids()
        self.check_composite_uniqueness()
        self.check_verification_statuses()
        self.check_relevance_entities()
        self.check_comparison_classes()
        self.check_applicability_statuses()
        self.check_source_refs()
        self.check_foreign_keys()
        self.check_company_ownership_cycles()
        self.check_ownership_reconciliation()
        self.check_tool_assessment_separation()
        self.check_evidence_claim_references()
        if self.is_production:
            self.check_decision_consistency()
        self.check_acceptance_criteria_traceability()
        self.check_matrix_requires_capability_or_feature()
        if self.is_production:
            self.check_links()
            self.check_progress_counts()
            self.check_company_product_discovery()
            self.check_mandate_coverage_completeness()

    def run_pre_phase2(self) -> None:
        # Stronger checks once competitor rows exist; still safe when empty.
        self.run_immediate()
        for index, row in enumerate(self.tables.get("products.csv", []), start=2):
            if row.get("company_id") and row["company_id"] not in self.index("companies.csv", "company_id"):
                self.fail(f"products.csv:{index} company_id not found")
        self.check_pre_phase2_competitor_records()
        self.check_phase2_detail_records()

    def run_taxonomy(self) -> None:
        self.run_pre_phase2()
        if self.tables.get("modules.csv"):
            for index, row in enumerate(self.tables["modules.csv"], start=2):
                if not row.get("domain_id"):
                    self.fail(f"modules.csv:{index} missing domain_id after taxonomy activation")

    def run_specs(self) -> None:
        self.run_taxonomy()
        # Structural mermaid presence is necessary and not sufficient for semantic correctness.
        workflow_dir = ROOT / "05_workflows"
        if any(workflow_dir.rglob("WF-*.md")):
            for path in workflow_dir.rglob("*.md"):
                text = path.read_text()
                if path.name.startswith("WF-") or path.name.startswith("XWF-"):
                    if "```mermaid" not in text:
                        self.fail(f"{path.relative_to(ROOT)} missing mermaid diagram")
        if self.is_production:
            self.check_workflow_semantics()
            self.check_role_assignments()
            self.check_trace_use_case_features()
            self.check_workflow_trace_coverage()
            self.check_use_case_journeys()
            self.check_workflow_coverage_metadata()

    def check_workflow_semantics(self) -> None:
        workflow_dir = ROOT / "05_workflows"
        blank_labels = (
            "Primary and supporting actors:",
            "Actors:",
        )
        for path in workflow_dir.rglob("*.md"):
            if not (path.name.startswith("WF-") or path.name.startswith("XWF-")):
                continue
            text = path.read_text()
            rel = path.relative_to(ROOT)
            if "D{Step}" in text or "subgraph Actor[Step]" in text:
                self.fail(f"{rel} contains a placeholder decision")
            if "Open -> Completed" in text:
                self.fail(f"{rel} uses a generic Open to Completed state")
            if "InProgress --> Completed" in text:
                self.fail(f"{rel} uses a generic in-progress to completed state")
            if "permitted branch" in text and "## Swimlane" in text:
                swim = re.search(r"## Swimlane\n\n```mermaid\n(.*?)```", text, re.S)
                if swim and "permitted branch" in swim.group(1):
                    self.fail(f"{rel} swimlane hides the operational branches")
            if re.search(r"Primary and supporting actors:\s*$", text, re.M):
                self.fail(f"{rel} has blank primary and supporting actors")
            if "D{Step}" in text or "Follow-on rule after a permitted result" in text:
                self.fail(f"{rel} still contains a placeholder or mismatched decision")
            if re.search(r"Store success or failure[\s\S]{0,180}D\{Did the", text):
                self.fail(f"{rel} decides the outcome after the outcome has already been stored")
            if "Succeeded --> Failed" in text:
                self.fail(f"{rel} concatenates success and failure as one state path")
            if "## Swimlane" in text and "subgraph" not in text.split("## Swimlane", 1)[1][:800]:
                self.fail(f"{rel} swimlane does not name a responsible actor or system")
            if "Primary and supporting actors:" not in text and "Actors:" not in text:
                self.fail(f"{rel} does not name actors")
            for label in blank_labels:
                match = re.search(rf"^{re.escape(label)}\s*$", text, re.M)
                if match:
                    self.fail(f"{rel} has blank {label[:-1]}")
            if re.search(r"## Exception flow\s*\n\s*\n## ", text):
                self.fail(f"{rel} has a blank exception flow")
            if re.search(r"## Approval and rejection\s*\n\s*\n## ", text):
                self.fail(f"{rel} has a blank approval section")
            if re.search(r"After the opening step, the system checks:\s*$", text, re.M):
                self.fail(f"{rel} has a blank decision condition")
            diagrams = re.findall(r"```mermaid\n(.*?)```", text, re.S)
            if len(diagrams) < 3:
                self.fail(f"{rel} is missing a flowchart, swimlane, or state diagram")
            joined = "\n".join(diagrams)
            if "flowchart TD" in text and "-->|" not in joined and "-->|" not in text:
                # A decision branch should be visible in the flowchart.
                if "D{" in text and "-->|" not in text:
                    self.fail(f"{rel} decision has no labeled branches")
            for diagram in diagrams:
                if "stateDiagram" not in diagram:
                    continue
                names = re.findall(r"(?:-->|\s)([A-Za-z][A-Za-z0-9]{22,})", diagram)
                for name in names:
                    if re.search(r"[a-z][A-Z].*[a-z][A-Z]", name):
                        self.fail(f"{rel} has a malformed concatenated state {name}")

    def check_role_assignments(self) -> None:
        assigned = {row.get("role_id", "") for row in self.tables.get("role_permission_assignments.csv", [])}
        for index, row in enumerate(self.tables.get("roles.csv", []), start=2):
            role_id = row.get("role_id", "")
            if role_id and role_id not in assigned:
                self.fail(f"roles.csv:{index} {role_id} has no role-permission assignment")

    def check_trace_use_case_features(self) -> None:
        use_cases = {row["use_case_id"]: row for row in self.tables.get("use_cases.csv", [])}
        for index, row in enumerate(self.tables.get("requirements_traceability.csv", []), start=2):
            use_case_id = row.get("use_case_id", "")
            feature_id = row.get("feature_id", "")
            if not use_case_id or not feature_id:
                continue
            use_case = use_cases.get(use_case_id)
            if not use_case:
                self.fail(f"requirements_traceability.csv:{index} unknown use_case_id {use_case_id}")
                continue
            named = set(use_case.get("feature_ids", "").split())
            if feature_id not in named:
                self.fail(
                    f"requirements_traceability.csv:{index} {feature_id} is not named in {use_case_id}"
                )

    def check_workflow_trace_coverage(self) -> None:
        referenced = {
            row.get("workflow_id", "")
            for row in self.tables.get("requirements_traceability.csv", [])
            if row.get("workflow_id")
        }
        workflow_ids = {row.get("workflow_id", "") for row in self.tables.get("workflows.csv", [])}
        for workflow_id in sorted(workflow_ids):
            if workflow_id and workflow_id not in referenced:
                self.fail(f"{workflow_id} has no requirement traceability reference")
        docs = set()
        for path in (ROOT / "05_workflows").rglob("*.md"):
            match = re.match(r"((?:WF|XWF)-\d+)", path.name)
            if match:
                docs.add(match.group(1))
        for workflow_id in sorted(workflow_ids):
            if workflow_id not in docs:
                self.fail(f"{workflow_id} is missing a workflow document")
        catalog = (ROOT / "05_workflows" / "PHASE5_WORKFLOW_CATALOG.md").read_text()
        expected = f"Workflows: {len(workflow_ids)}"
        if expected not in catalog:
            self.fail(f"PHASE5_WORKFLOW_CATALOG.md does not record {expected}")

    def check_use_case_journeys(self) -> None:
        required = (
            "Primary actor:",
            "Trigger:",
            "Normal flow:",
            "Alternative flows:",
            "Exception flows:",
            "Postconditions:",
        )
        for path in (ROOT / "06_use_cases").rglob("UC-*.md"):
            text = path.read_text()
            rel = path.relative_to(ROOT)
            for label in required:
                if label not in text:
                    self.fail(f"{rel} is missing {label[:-1]}")
            if "Follow the related Phase 5 workflow" in text or "The actor starts the named operation" in text:
                self.fail(f"{rel} uses a generic use-case journey")
            if "WF-" not in text and "XWF-" not in text:
                self.fail(f"{rel} does not name a related workflow")

    def check_workflow_coverage_metadata(self) -> None:
        workflows = {row["workflow_id"]: row for row in self.tables.get("workflows.csv", [])}
        catalog = (ROOT / "05_workflows" / "PHASE5_WORKFLOW_CATALOG.md").read_text()
        for workflow_id, row in workflows.items():
            if workflow_id not in catalog:
                self.fail(f"{workflow_id} is missing from PHASE5_WORKFLOW_CATALOG.md")
            if not row.get("workflow_name"):
                self.fail(f"{workflow_id} has a blank workflow name")

    def run(self) -> list[str]:
        if self.phase == "immediate":
            self.run_immediate()
        elif self.phase == "pre_phase2":
            self.run_pre_phase2()
        elif self.phase == "taxonomy":
            self.run_taxonomy()
        elif self.phase == "specs":
            self.run_specs()
        else:
            self.fail(f"unknown phase {self.phase}")
        return self.errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", default="immediate", choices=["immediate", "pre_phase2", "taxonomy", "specs"])
    parser.add_argument("--data-dir", default=str(DATA))
    args = parser.parse_args()
    validator = Validator(Path(args.data_dir), phase=args.phase)
    errors = validator.run()
    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(error)
        return 1
    print(f"VALIDATION PASSED ({args.phase})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
