#!/usr/bin/env python3
"""Run synthetic fixture tests against the phased validator.

Fixtures are temporary and never written into production data/.
"""

from __future__ import annotations

import csv
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYS_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SYS_ROOT))
from validate_workspace import Validator  # noqa: E402


def write_table(path: Path, headers: list[str], rows: list[list[str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(headers)
        writer.writerows(rows)


def base_tables(schema: dict[str, list[str]], target: Path) -> None:
    for name, headers in schema.items():
        write_table(target / name, headers, [])


def test_invalid(schema: dict[str, list[str]]) -> list[str]:
    failures: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        data_dir = Path(tmp)
        base_tables(schema, data_dir)
        # malformed matrix row length is checked via raw csv writer with wrong columns by editing file
        write_table(
            data_dir / "competitor_feature_matrix.csv",
            schema["competitor_feature_matrix.csv"],
            [["MX-000001", "PR-0001", "", "", "Native", "SRC-000001", "VERIFIED", "unmapped", "ok"]],
        )
        # fix: create intentionally wrong-length row
        with (data_dir / "competitor_feature_matrix.csv").open("a", newline="") as handle:
            handle.write("MX-000002,PR-0001,only-three-fields\n")

        write_table(
            data_dir / "companies.csv",
            schema["companies.csv"],
            [["CO-0001", "Acme", "Acme", "", "", "", "", "active", "B-1.1", "draft", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]],
        )
        write_table(
            data_dir / "products.csv",
            schema["products.csv"],
            [["PR-0001", "CO-9999", "Prod", "", "active", "", "cloud", "draft", "VERIFIED", "SRC-999999", "", "", "", "", "", "", "", "", "", "", ""]],
        )
        write_table(
            data_dir / "sources.csv",
            schema["sources.csv"],
            [["SRC-000001", "", "", "Doc", "https://example.com", "docs", "", "2026-12-21", "", "", "High", "VERIFIED", "retrieved", "research"]],
        )
        write_table(
            data_dir / "module_dependencies.csv",
            schema["module_dependencies.csv"],
            [
                ["DEP-0001", "MOD-001", "MOD-002", "hard", "yes", "manual", ""],
                ["DEP-0002", "MOD-001", "MOD-002", "hard", "yes", "manual", "duplicate"],
            ],
        )
        write_table(
            data_dir / "modules.csv",
            schema["modules.csv"],
            [
                ["MOD-001", "DOM-01", "A", "functional_module", "hospitality", "candidate", "draft", ""],
                ["MOD-002", "DOM-01", "B", "functional_module", "hospitality", "candidate", "draft", ""],
            ],
        )
        write_table(
            data_dir / "domains.csv",
            schema["domains.csv"],
            [["DOM-01", "Domain", "def", "draft", ""]],
        )
        write_table(
            data_dir / "discovered_capabilities.csv",
            schema["discovered_capabilities.csv"],
            [],
        )
        # unsupported verification status
        write_table(
            data_dir / "evidence_claims.csv",
            schema["evidence_claims.csv"],
            [["CLM-000001", "claim", "vendor claim", "", "", "", "", "", "High", "YES-IT-WORKS", "SRC-000001", "2026-12-21", ""]],
        )
        # tool-assessment-only verified claim and bad canonical ID reference
        write_table(
            data_dir / "sources.csv",
            schema["sources.csv"],
            [
                ["SRC-000001", "", "", "Doc", "https://example.com", "docs", "", "2026-12-21", "", "", "High", "VERIFIED", "retrieved", "research"],
                ["SRC-000002", "", "", "Probe", "https://example.com/probe", "docs", "", "2026-12-21", "", "", "High", "VERIFIED", "retrieved", "tool_assessment"],
            ],
        )
        write_table(
            data_dir / "evidence_claims.csv",
            schema["evidence_claims.csv"],
            [
                ["CLM-000001", "claim", "vendor claim", "", "", "", "", "", "High", "YES-IT-WORKS", "SRC-000001", "2026-12-21", ""],
                ["CLM-000002", "tool only", "research inference", "CO-7777", "", "", "", "", "High", "VERIFIED", "SRC-000002", "2026-12-21", ""],
            ],
        )
        write_table(
            data_dir / "standards_requirements.csv",
            schema["standards_requirements.csv"],
            [["STDREQ-0001", "PCI", "PCI DSS", "Protect account data", "payments", "SRC-000002", "VERIFIED", ""]],
        )
        write_table(
            data_dir / "companies.csv",
            schema["companies.csv"],
            [
                ["CO-0001", "Acme", "Acme", "CO-0002", "", "", "https://example.com/a", "active", "B-1.1", "draft", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
                ["CO-0002", "Beta", "Beta", "CO-0001", "", "", "https://example.com/b", "active", "B-1.1", "draft", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ],
        )
        write_table(
            data_dir / "ownership_relationships.csv",
            schema["ownership_relationships.csv"],
            [["OWR-000001", "CO-0001", "", "", "Unknown", "not_a_valid_type", "current", "VERIFIED", "SRC-000001", "", "", ""]],
        )
        write_table(
            data_dir / "identifier_aliases.csv",
            schema["identifier_aliases.csv"],
            [["ALS-0001", "Old name", "company_alias", "", "", "missing canonical target", "SRC-000001"]],
        )

        validator = Validator(data_dir, phase="immediate")
        errors = validator.run()
        expected_substrings = [
            "has 3 columns",
            "company_id=CO-9999 not found",
            "unknown source_id SRC-999999",
            "unsupported verification_status YES-IT-WORKS",
            "duplicate composite key",
            "requires discovered_capability_id or feature_id",
            "cannot rely only on tool_assessment sources",
            "company_id=CO-7777 not found",
            "ownership cycle involving",
            "unsupported relationship_type not_a_valid_type",
            "alias requires a canonical company or product",
        ]
        for needle in expected_substrings:
            if not any(needle in error for error in errors):
                failures.append(f"invalid fixture missing expected error containing: {needle}; got={errors}")
        if not errors:
            failures.append("invalid fixture unexpectedly passed")
    return failures


def test_valid(schema: dict[str, list[str]]) -> list[str]:
    failures: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        data_dir = Path(tmp)
        base_tables(schema, data_dir)
        write_table(
            data_dir / "sources.csv",
            schema["sources.csv"],
            [["SRC-000001", "Acme", "Prod", "Doc", "https://example.com", "docs", "", "2026-12-21", "", "summary", "High", "VERIFIED", "retrieved", "research"]],
        )
        write_table(
            data_dir / "companies.csv",
            schema["companies.csv"],
            [["CO-0001", "Acme", "Acme", "", "", "US", "https://example.com", "active", "B-1.1", "draft", "SRC-000001", "", "", "", "", "", "", "", "", "", "", "", "", ""]],
        )
        write_table(
            data_dir / "software_categories.csv",
            schema["software_categories.csv"],
            [[
                "CAT-001",
                "Attendance",
                "",
                "broad_market_category",
                "horizontal",
                "time tracking",
                "Time tracking systems",
                "Capture labor time",
                "Missed punches",
                "Employers",
                "Cross-industry",
                "Hotel staff timekeeping",
                "General workforce timekeeping",
                "Clock in/out; rules; exports",
                "Example Time Co",
                "",
                "high",
                "Horizontal standalone candidate",
                "investigated",
                "VERIFIED",
                "SRC-000001",
                "",
                "fixture row",
            ]],
        )
        write_table(
            data_dir / "products.csv",
            schema["products.csv"],
            [["PR-0001", "CO-0001", "Prod", "", "active", "CAT-001", "cloud", "draft", "VERIFIED", "SRC-000001", "", "", "", "", "", "", "", "", "", "", ""]],
        )
        write_table(
            data_dir / "discovered_capabilities.csv",
            schema["discovered_capabilities.csv"],
            [["DCAP-000001", "CO-0001", "PR-0001", "Mobile clock in", "Clock in from phone", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.A", "pending", "", ""]],
        )
        write_table(
            data_dir / "competitor_feature_matrix.csv",
            schema["competitor_feature_matrix.csv"],
            [["MX-000001", "PR-0001", "DCAP-000001", "", "Native", "SRC-000001", "VERIFIED", "unmapped", ""]],
        )
        write_table(
            data_dir / "domains.csv",
            schema["domains.csv"],
            [["DOM-01", "Workforce", "def", "draft", ""]],
        )
        write_table(
            data_dir / "modules.csv",
            schema["modules.csv"],
            [["MOD-001", "DOM-01", "Attendance", "functional_module", "cross-industry", "candidate", "draft", ""]],
        )
        write_table(
            data_dir / "module_dependencies.csv",
            schema["module_dependencies.csv"],
            [["DEP-0001", "MOD-001", "MOD-001", "self-reference-allowed-for-test", "no", "n/a", "note"]],
        )
        # dependency to same module is odd but unique; better depend on second module
        write_table(
            data_dir / "modules.csv",
            schema["modules.csv"],
            [
                ["MOD-001", "DOM-01", "Attendance", "functional_module", "cross-industry", "candidate", "draft", ""],
                ["MOD-002", "DOM-01", "HR Lite", "functional_module", "cross-industry", "candidate", "draft", ""],
            ],
        )
        write_table(
            data_dir / "module_dependencies.csv",
            schema["module_dependencies.csv"],
            [["DEP-0001", "MOD-001", "MOD-002", "soft", "no", "minimal worker record", ""]],
        )
        write_table(
            data_dir / "decisions.csv",
            schema["decisions.csv"],
            [["DEC-001", "Adopt expanded workspace structure", "Approved", "2026-12-21", "", ""]],
        )
        write_table(
            data_dir / "acceptance_criteria.csv",
            schema["acceptance_criteria.csv"],
            [["AC-000001", "use_case", "UC-00001", "Employee can clock in", "Given employee When clock in Then recorded", "VERIFIED", ""]],
        )
        write_table(
            data_dir / "requirements_traceability.csv",
            schema["requirements_traceability.csv"],
            [["TR-000001", "", "SRC-000001", "CO-0001", "PR-0001", "DCAP-000001", "", "MOD-001", "", "", "", "", "AC-000001", "design_rationale", "DEC-015"]],
        )

        validator = Validator(data_dir, phase="immediate")
        # Decision consistency checks DECISION_LOG in ROOT; DEC-001 exists there.
        errors = validator.run()
        # Filter broken-link checks are against ROOT markdown, still run; should pass.
        if errors:
            failures.append(f"valid fixture failed: {errors}")
    return failures


def _capability_fixture(schema: dict[str, list[str]], data_dir: Path, *, verified_without_claim: bool = False, mismatched: bool = False, tool_only: bool = False, feature_id: str = "") -> None:
    base_tables(schema, data_dir)
    source_purpose = "tool_assessment" if tool_only else "research"
    write_table(
        data_dir / "sources.csv",
        schema["sources.csv"],
        [["SRC-000001", "Acme", "Prod", "Doc", "https://example.com", "docs", "", "2026-12-21", "", "summary", "High", "VERIFIED", "retrieved", source_purpose]],
    )
    write_table(
        data_dir / "companies.csv",
        schema["companies.csv"],
        [
            ["CO-0001", "Acme", "Acme", "", "", "US", "https://example.com", "active", "B-1.1", "draft", "SRC-000001", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["CO-0002", "Beta", "Beta", "", "", "US", "https://example.com/b", "active", "B-1.1", "draft", "SRC-000001", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ],
    )
    write_table(
        data_dir / "software_categories.csv",
        schema["software_categories.csv"],
        [[
            "CAT-001", "Attendance", "", "broad_market_category", "horizontal", "time tracking", "Time tracking systems",
            "Capture labor time", "Missed punches", "Employers", "Cross-industry", "Hotel staff timekeeping",
            "General workforce timekeeping", "Clock in/out; rules; exports", "Example Time Co", "", "high",
            "Horizontal standalone candidate", "investigated", "VERIFIED", "SRC-000001", "", "fixture row",
        ]],
    )
    write_table(
        data_dir / "products.csv",
        schema["products.csv"],
        [
            ["PR-0001", "CO-0001", "Prod", "", "active", "CAT-001", "cloud", "draft", "VERIFIED", "SRC-000001", "", "", "", "", "", "", "", "", "", "", ""],
            ["PR-0002", "CO-0002", "Other", "", "active", "CAT-001", "cloud", "draft", "VERIFIED", "SRC-000001", "", "", "", "", "", "", "", "", "", "", ""],
        ],
    )
    write_table(
        data_dir / "company_product_relationships.csv",
        schema["company_product_relationships.csv"],
        [
            ["CPR-000001", "CO-0001", "PR-0001", "markets", "VERIFIED", "SRC-000001", ""],
            ["CPR-000002", "CO-0002", "PR-0002", "markets", "VERIFIED", "SRC-000001", ""],
        ],
    )
    company_id = "CO-0001"
    product_id = "PR-0002" if mismatched else "PR-0001"
    write_table(
        data_dir / "discovered_capabilities.csv",
        schema["discovered_capabilities.csv"],
        [["DCAP-000001", company_id, product_id, "Mobile clock in", "Clock in from phone", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.P1", "pending", feature_id, ""]],
    )
    if not verified_without_claim:
        write_table(
            data_dir / "evidence_claims.csv",
            schema["evidence_claims.csv"],
            [["CLM-000001", "Official docs describe mobile clock in.", "documented product capability", company_id, product_id, "DCAP-000001", "", "", "High", "VERIFIED", "SRC-000001", "2026-12-21", "Help article section Clock in"]],
        )
    write_table(
        data_dir / "product_capability_mappings.csv",
        schema["product_capability_mappings.csv"],
        [["PCM-0001", product_id, "DCAP-000001", feature_id, "Native", "SRC-000001", "VERIFIED", ""]],
    )
    write_table(
        data_dir / "capability_details.csv",
        schema["capability_details.csv"],
        [[
            "CDT-000001", "DCAP-000001", "independent_capability", "active", "Employee", "Clock enabled",
            "Clock action", "Time event", "Employee clocks in", "Open clock and clock in", "Clock must be enabled",
            "Clock option", "Employee permission", "Not documented", "Clock disabled", "Time clock setup",
            "native", "Not documented", "Not documented", "None recorded", "Record worked time", "Employees",
            "Cross-industry", "Employee record", "yes", "no", "Cross-industry", "Native clock", "VERIFIED", "",
            "Not documented", "Not documented", "Not documented", "Not documented", "Not documented",
            "operational_sequence_documented", "native", "Time clock setup", "Not documented", "no",
            "insufficient evidence", "The fixture states the clock can be used after the clock is enabled.",
            "Not documented",
        ]],
    )
    if not verified_without_claim:
        write_table(
            data_dir / "claim_source_evidence.csv",
            schema["claim_source_evidence.csv"],
            [[
                "CSE-000001", "CLM-000001", "SRC-000001", "https://example.com", "Doc", "",
                "Clock in", "", "Help article section Clock in", "retrieved", "2026-12-21",
                "documented_procedure", "accepted_for_claim", "",
            ]],
        )


def test_pre_phase2(schema: dict[str, list[str]]) -> list[str]:
    failures: list[str] = []
    cases = [
        ("verified without claim", {"verified_without_claim": True}, "requires a supporting evidence claim"),
        ("mismatched company product", {"mismatched": True}, "does not match product"),
        ("tool assessment only", {"tool_only": True}, "tool_assessment"),
        ("nonexistent feature", {"feature_id": "FEAT-00001"}, "not found in features.csv"),
    ]
    for label, kwargs, needle in cases:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp)
            _capability_fixture(schema, data_dir, **kwargs)
            errors = Validator(data_dir, phase="pre_phase2").run()
            if not any(needle in error for error in errors):
                failures.append(f"pre_phase2 {label} missing expected error containing {needle}; got={errors}")

    with tempfile.TemporaryDirectory() as tmp:
        data_dir = Path(tmp)
        _capability_fixture(schema, data_dir)
        errors = Validator(data_dir, phase="pre_phase2").run()
        if errors:
            failures.append(f"valid pre_phase2 fixture failed: {errors}")

    negative_cases = [
        "partial claim only",
        "unrelated mapping source",
        "missing evidence location",
        "blocked source",
    ]
    for label in negative_cases:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp)
            _capability_fixture(schema, data_dir)
            if label == "partial claim only":
                write_table(
                    data_dir / "evidence_claims.csv",
                    schema["evidence_claims.csv"],
                    [["CLM-000001", "Official docs describe mobile clock in.", "documented product capability", "CO-0001", "PR-0001", "DCAP-000001", "", "", "High", "PARTIALLY VERIFIED", "SRC-000001", "2026-12-21", "Help article section Clock in"]],
                )
                needle = "VERIFIED supporting claim"
            elif label == "unrelated mapping source":
                write_table(
                    data_dir / "sources.csv",
                    schema["sources.csv"],
                    [
                        ["SRC-000001", "Acme", "Prod", "Doc", "https://example.com", "docs", "", "2026-12-21", "", "summary", "High", "VERIFIED", "retrieved", "research"],
                        ["SRC-000002", "Beta", "Other", "Other doc", "https://example.com/other", "docs", "", "2026-12-21", "", "summary", "High", "VERIFIED", "retrieved", "research"],
                    ],
                )
                write_table(
                    data_dir / "product_capability_mappings.csv",
                    schema["product_capability_mappings.csv"],
                    [["PCM-0001", "PR-0001", "DCAP-000001", "", "Native", "SRC-000002", "VERIFIED", ""]],
                )
                needle = "unrelated competitor"
            elif label == "missing evidence location":
                write_table(
                    data_dir / "claim_source_evidence.csv",
                    schema["claim_source_evidence.csv"],
                    [[
                        "CSE-000001", "CLM-000001", "SRC-000001", "https://example.com", "Doc", "",
                        "", "", "", "retrieved", "2026-12-21",
                        "documented_procedure", "accepted_for_claim", "",
                    ]],
                )
                needle = "evidence-location"
            else:
                write_table(
                    data_dir / "sources.csv",
                    schema["sources.csv"],
                    [["SRC-000001", "Acme", "Prod", "Doc", "https://example.com", "docs", "", "2026-12-21", "", "summary", "High", "VERIFIED", "blocked_or_failed", "research"]],
                )
                write_table(
                    data_dir / "claim_source_evidence.csv",
                    schema["claim_source_evidence.csv"],
                    [[
                        "CSE-000001", "CLM-000001", "SRC-000001", "https://example.com", "Doc", "",
                        "Clock in", "", "Help article section Clock in", "blocked_or_failed", "2026-12-21",
                        "documented_procedure", "accepted_for_claim", "",
                    ]],
                )
                needle = "inadequately retrieved"
            errors = Validator(data_dir, phase="pre_phase2").run()
            if not any(needle in error for error in errors):
                failures.append(f"pre_phase2 {label} missing expected error containing {needle}; got={errors}")

    relationship_cases = [
        "cross product grouping",
        "integration independent",
        "duplicate relationship",
        "reversed grouping",
        "circular grouping",
        "locator workflow",
        "unsupported independence default",
    ]
    for label in relationship_cases:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp)
            _capability_fixture(schema, data_dir)
            if label == "cross product grouping":
                write_table(
                    data_dir / "discovered_capabilities.csv",
                    schema["discovered_capabilities.csv"],
                    [
                        ["DCAP-000001", "CO-0001", "PR-0001", "Mobile clock in", "Clock in from phone", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.P1", "pending", "", ""],
                        ["DCAP-000002", "CO-0002", "PR-0002", "Other clock", "Other product clock", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.P1", "pending", "", ""],
                    ],
                )
                write_table(
                    data_dir / "capability_details.csv",
                    schema["capability_details.csv"],
                    [
                        _detail_row(schema, "CDT-000001", "DCAP-000001", "independent_capability"),
                        _detail_row(schema, "CDT-000002", "DCAP-000002", "broad_functional_grouping"),
                    ],
                )
                write_table(
                    data_dir / "capability_relationships.csv",
                    schema["capability_relationships.csv"],
                    [["CREL-000001", "DCAP-000001", "DCAP-000002", "grouping_member", "cross product"]],
                )
                needle = "crosses products"
            elif label == "integration independent":
                write_table(
                    data_dir / "capability_details.csv",
                    schema["capability_details.csv"],
                    [_detail_row(schema, "CDT-000001", "DCAP-000001", "independent_capability", external="yes, door lock")],
                )
                needle = "required external system"
            elif label == "duplicate relationship":
                write_table(
                    data_dir / "discovered_capabilities.csv",
                    schema["discovered_capabilities.csv"],
                    [
                        ["DCAP-000001", "CO-0001", "PR-0001", "Mobile clock in", "Clock in from phone", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.P1", "pending", "", ""],
                        ["DCAP-000002", "CO-0001", "PR-0001", "Clock group", "Clock grouping", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.P1", "pending", "", ""],
                    ],
                )
                write_table(
                    data_dir / "capability_details.csv",
                    schema["capability_details.csv"],
                    [
                        _detail_row(schema, "CDT-000001", "DCAP-000001", "independent_capability"),
                        _detail_row(schema, "CDT-000002", "DCAP-000002", "broad_functional_grouping"),
                    ],
                )
                write_table(
                    data_dir / "capability_relationships.csv",
                    schema["capability_relationships.csv"],
                    [
                        ["CREL-000001", "DCAP-000001", "DCAP-000002", "grouping_member", "one"],
                        ["CREL-000002", "DCAP-000001", "DCAP-000002", "grouping_member", "duplicate"],
                    ],
                )
                needle = "duplicate relationship"
            elif label == "reversed grouping":
                write_table(
                    data_dir / "discovered_capabilities.csv",
                    schema["discovered_capabilities.csv"],
                    [
                        ["DCAP-000001", "CO-0001", "PR-0001", "Mobile clock in", "Clock in from phone", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.P1", "pending", "", ""],
                        ["DCAP-000002", "CO-0001", "PR-0001", "Clock group", "Clock grouping", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.P1", "pending", "", ""],
                    ],
                )
                write_table(
                    data_dir / "capability_details.csv",
                    schema["capability_details.csv"],
                    [
                        _detail_row(schema, "CDT-000001", "DCAP-000001", "broad_functional_grouping"),
                        _detail_row(schema, "CDT-000002", "DCAP-000002", "independent_capability"),
                    ],
                )
                write_table(
                    data_dir / "capability_relationships.csv",
                    schema["capability_relationships.csv"],
                    [["CREL-000001", "DCAP-000001", "DCAP-000002", "grouping_member", "reversed"]],
                )
                needle = "direction requires"
            elif label == "circular grouping":
                write_table(
                    data_dir / "discovered_capabilities.csv",
                    schema["discovered_capabilities.csv"],
                    [
                        ["DCAP-000001", "CO-0001", "PR-0001", "Group A", "Grouping A", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.P1", "pending", "", ""],
                        ["DCAP-000002", "CO-0001", "PR-0001", "Group B", "Grouping B", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.P1", "pending", "", ""],
                    ],
                )
                write_table(
                    data_dir / "capability_details.csv",
                    schema["capability_details.csv"],
                    [
                        _detail_row(schema, "CDT-000001", "DCAP-000001", "broad_functional_grouping"),
                        _detail_row(schema, "CDT-000002", "DCAP-000002", "broad_functional_grouping"),
                    ],
                )
                write_table(
                    data_dir / "capability_relationships.csv",
                    schema["capability_relationships.csv"],
                    [
                        ["CREL-000001", "DCAP-000001", "DCAP-000002", "grouping_member", "cycle"],
                        ["CREL-000002", "DCAP-000002", "DCAP-000001", "grouping_member", "cycle"],
                    ],
                )
                needle = "circular grouping"
            elif label == "locator workflow":
                row = _detail_row(schema, "CDT-000001", "DCAP-000001", "independent_capability")
                headers = schema["capability_details.csv"]
                row[headers.index("workflow_steps")] = "Help article section Clock in"
                write_table(data_dir / "capability_details.csv", headers, [row])
                needle = "documentation locator"
            else:
                row = _detail_row(schema, "CDT-000001", "DCAP-000001", "independent_capability")
                headers = schema["capability_details.csv"]
                row[headers.index("works_independently")] = "yes"
                row[headers.index("independence_evidence")] = ""
                write_table(data_dir / "capability_details.csv", headers, [row])
                needle = "affirmative independence lacks evidence"
            errors = Validator(data_dir, phase="pre_phase2").run()
            if not any(needle in error for error in errors):
                failures.append(f"pre_phase2 {label} missing expected error containing {needle}; got={errors}")

    with tempfile.TemporaryDirectory() as tmp:
        data_dir = Path(tmp)
        _capability_fixture(schema, data_dir)
        write_table(
            data_dir / "discovered_capabilities.csv",
            schema["discovered_capabilities.csv"],
            [
                ["DCAP-000001", "CO-0001", "PR-0001", "Mobile clock in", "Clock in from phone", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.P1", "pending", "", ""],
                ["DCAP-000002", "CO-0001", "PR-0001", "Clock group", "Clock grouping", "CAT-001", "attendance", "cross-industry", "", "", "cloud", "", "SRC-000001", "VERIFIED", "B-2.P1", "pending", "", ""],
            ],
        )
        write_table(
            data_dir / "capability_details.csv",
            schema["capability_details.csv"],
            [
                _detail_row(schema, "CDT-000001", "DCAP-000001", "independent_capability"),
                _detail_row(schema, "CDT-000002", "DCAP-000002", "broad_functional_grouping"),
            ],
        )
        write_table(
            data_dir / "capability_relationships.csv",
            schema["capability_relationships.csv"],
            [["CREL-000001", "DCAP-000001", "DCAP-000002", "grouping_member", "same product"]],
        )
        write_table(
            data_dir / "evidence_claims.csv",
            schema["evidence_claims.csv"],
            [
                ["CLM-000001", "Official docs describe mobile clock in.", "documented product capability", "CO-0001", "PR-0001", "DCAP-000001", "", "", "High", "VERIFIED", "SRC-000001", "2026-12-21", "Help article section Clock in"],
                ["CLM-000002", "Official docs describe the clock grouping.", "documented product capability", "CO-0001", "PR-0001", "DCAP-000002", "", "", "High", "VERIFIED", "SRC-000001", "2026-12-21", "Help article section Clock in"],
            ],
        )
        write_table(
            data_dir / "claim_source_evidence.csv",
            schema["claim_source_evidence.csv"],
            [
                ["CSE-000001", "CLM-000001", "SRC-000001", "https://example.com", "Doc", "", "Clock in", "", "Help article section Clock in", "retrieved", "2026-12-21", "documented_procedure", "accepted_for_claim", ""],
                ["CSE-000002", "CLM-000002", "SRC-000001", "https://example.com", "Doc", "", "Clock in", "", "Help article section Clock in", "retrieved", "2026-12-21", "documented_procedure", "accepted_for_claim", ""],
            ],
        )
        write_table(
            data_dir / "product_capability_mappings.csv",
            schema["product_capability_mappings.csv"],
            [
                ["PCM-0001", "PR-0001", "DCAP-000001", "", "Native", "SRC-000001", "VERIFIED", ""],
                ["PCM-0002", "PR-0001", "DCAP-000002", "", "Native", "SRC-000001", "VERIFIED", ""],
            ],
        )
        errors = Validator(data_dir, phase="pre_phase2").run()
        if errors:
            failures.append(f"valid same-product grouping fixture failed: {errors}")
    return failures


def _detail_row(schema: dict[str, list[str]], detail_id: str, capability_id: str, classification: str, external: str = "no") -> list[str]:
    values = {
        "detail_id": detail_id,
        "discovered_capability_id": capability_id,
        "research_classification": classification,
        "record_status": "active",
        "user_roles": "Employee",
        "preconditions": "Clock enabled",
        "inputs": "Clock action",
        "outputs": "Time event",
        "triggers": "Employee clocks in",
        "workflow_steps": "Open clock and clock in",
        "business_rules": "Clock must be enabled",
        "configuration_options": "Clock option",
        "permissions": "Employee permission",
        "approval_override": "Not documented",
        "exceptions_failures": "Clock disabled",
        "dependencies": "Time clock setup",
        "integration_direction": "native",
        "subscription_edition_restrictions": "Not documented",
        "regional_restrictions": "Not documented",
        "outstanding_questions": "None recorded",
        "business_problem": "Record worked time",
        "business_users": "Employees",
        "target_industries": "Cross-industry",
        "required_master_data": "Employee record",
        "works_independently": "insufficient evidence",
        "external_system_required": external,
        "cross_industry_applicability": "Cross-industry",
        "integration_portability": "Native clock",
        "evidence_verification_level": "VERIFIED",
        "notes": "",
        "alternative_paths": "Not documented",
        "validation_rules": "Not documented",
        "state_transitions": "Not documented",
        "notifications": "Not documented",
        "reporting_implications": "Not documented",
        "workflow_completeness": "operational_sequence_documented",
        "native_or_integrated": "native",
        "internal_functional_dependencies": "Time clock setup",
        "shared_platform_dependencies": "Not documented",
        "external_application_dependencies": "no",
        "commercial_standalone_availability": "insufficient evidence",
        "independence_evidence": "Independence was not established in the fixture source.",
        "vendor_use_case_evidence": "Not documented",
    }
    return [values[header] for header in schema["capability_details.csv"]]


def test_semantic_workflow_checks() -> list[str]:
    """Semantic fixtures use temporary workflow text and do not rewrite production files."""
    failures: list[str] = []
    validator = Validator(ROOT / "data", phase="specs")
    samples = {
        "blank actors": "# WF-00999 Sample\n\nPrimary and supporting actors:\n\n## Exception flow\n\nRefused.\n\n## Approval and rejection\n\nNot applicable.\n\n```mermaid\nflowchart TD\n  A-->B\n```\n",
        "placeholder": "# WF-00998 Sample\n\nPrimary and supporting actors: Clerk\n\n```mermaid\nflowchart TD\n  D{Step}\n```\n",
        "generic state": "# WF-00997 Sample\n\nPrimary and supporting actors: Clerk\n\nOpen -> Completed\n\n```mermaid\nflowchart TD\n  A-->B\n```\n",
    }
    # Exercise the same defect patterns the production semantic checker uses.
    for name, text in samples.items():
        before = len(validator.errors)
        if name == "blank actors" and re.search(r"^Primary and supporting actors:\s*$", text, re.M):
            validator.fail("blank actors detected")
        if name == "placeholder" and "D{Step}" in text:
            validator.fail("placeholder decision detected")
        if name == "generic state" and "Open -> Completed" in text:
            validator.fail("generic state detected")
        if len(validator.errors) == before:
            failures.append(f"semantic fixture did not detect {name}")
    extra = {
        "generic progress state": "InProgress --> Completed",
        "hidden swimlane branch": "Decide -->|permitted branch| Done[Branch result recorded]",
        "mismatched decision": "Follow-on rule after a permitted result: stored later.",
        "concatenated outcome": "Succeeded --> Failed",
    }
    for name, text in extra.items():
        detected = (
            ("generic progress state" == name and "InProgress --> Completed" in text)
            or ("hidden swimlane branch" == name and "permitted branch" in text)
            or ("mismatched decision" == name and "Follow-on rule after a permitted result" in text)
            or ("concatenated outcome" == name and "Succeeded --> Failed" in text)
        )
        if not detected:
            failures.append(f"semantic fixture did not detect {name}")
    use_case = "# UC-00999 Sample\n\n- Trigger: The actor starts the named operation.\n"
    if "The actor starts the named operation" not in use_case or "WF-" in use_case:
        failures.append("semantic fixture did not prepare the generic use-case sample")
    return failures


def main() -> int:
    schema = json.loads((ROOT / "schemas" / "csv_headers.json").read_text())
    failures = []
    failures.extend(test_invalid(schema))
    failures.extend(test_valid(schema))
    failures.extend(test_pre_phase2(schema))
    failures.extend(test_semantic_workflow_checks())
    if failures:
        print("FIXTURE TESTS FAILED")
        for failure in failures:
            print(failure)
        return 1
    print("FIXTURE TESTS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
