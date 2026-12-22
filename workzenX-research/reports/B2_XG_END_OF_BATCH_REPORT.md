# End-of-batch report: B-2.XG

Date: 2026-12-22
Stop point: provisional Phase 3 taxonomy ready for sponsor review

Phase 1 remains closed. The original mandate is unchanged. The multi-business stakeholder addendum is preserved. B-2.XD remains accepted with its reported limitations. Historical identifiers were not reused or retired.

Canonical assignments for previously registered products are unchanged. New products PR-0250 and PR-0251 received new assignments because every product must have one assignment. The tranche identifier is B-2.XG.

## Authorization result

The sponsor accepted B-2.XD and authorized targeted domain and workflow gap research, then a provisional taxonomy if the readiness gate passed.

This tranche did not redesign methodology and did not start another general planning cycle.

## What was investigated

Priority A received detailed functional or operational examination where official help was public:

- CAT-006: RoomPriceGenie base price and price upload. IDeaS remained overview-only.
- CAT-010: SevenRooms dining reservation sequence from an official training PDF, partially verified. Revinate group hierarchy remained overview-only. Current SevenRooms help required login.
- CAT-017: ALICE ticket creation and Quore work-order create, start, and complete.
- CAT-028: Apaleo Pay folio payment methods from the developer guide. This is an API sequence, not a hotelier click path.
- CAT-030: Sage Intacct Planning budget wizard. FairPlanner remained overview-only.
- CAT-033: ProfitSword accounting-actuals import.
- CAT-036: Oracle Hospitality Integration Platform API call sequence.
- CAT-038: HubSpot pipeline creation inside one account.
- CAT-045: Sage Expense Management report submission. The help host is fylehq.com. A separate examined article states that Fyle became Sage Expense Management.
- CAT-046: MaintainX work-order creation.

Priority B received differentiated capability examination, mostly from official product pages. Operator procedures were retrieved only where a public procedure was available, including Tripleseat event creation from a 2022 help article and OPERA Cloud Loyalty configuration topics without the step procedures.

Priority C received representative category-level examination. CAT-022 had no registered product. foreUP and Club Caddie were registered after their official homepages were examined. CAT-056 remains registered. The OASIS page returned HTTP 403 and no capability was recorded from it.

No category was removed.

## Records added

| Item | Range or count |
| --- | --- |
| New companies | CO-0146 and CO-0147 |
| New products | PR-0250 and PR-0251 |
| New discovered capabilities | DCAP-000251 through DCAP-000291 |
| New evidence claims | CLM-000477 through CLM-000517 |
| New sources | SRC-000543 through SRC-000587 |
| New gap | GAP-0026 |
| Current companies | 147 |
| Current products | 250 |
| Discovered capabilities | 291 |
| Evidence claims | 517 |
| Research sources | 574 |
| Total sources | 582 |
| Open gaps | 26 |

Overview-only records are partially verified. They are not verified workflows. Dated Tripleseat and SevenRooms material remains partially verified. Commercial standalone availability remains insufficient evidence. Native operation was not treated as functional independence.

## Multi-business findings retained as open decisions

Examined evidence distinguishes some competitor models:

- HubSpot documents multiple pipelines inside one account. That is not a tenant switch.
- Revinate states group-level aggregation with property access controls.
- Sage Intacct Planning describes location dimensions and access to subsidiaries.
- Club Caddie describes multi-course operation inside one system, with each property still operating independently.
- Process Street documents workflow version control inside an organization. Earlier Process Street evidence already distinguished organization switching from workflow runs.
- Deputy, Zoho People, Dynamics 365, Odoo, and Okta findings from earlier tranches remain in force.

None of these findings decides MBD-001 through MBD-010. Switching businesses, organizations, or accounts is not treated as proof that one tenant operates multiple business types with independent workflows.

## Readiness gate

The gate is recorded in [B2_XG_PHASE2_READINESS_GATE.md](B2_XG_PHASE2_READINESS_GATE.md). Provisional Phase 3 drafting proceeded after the research conditions were met. Immediate validation, pre-Phase 2 validation, and fixture tests passed. Remaining competitor research is not complete.

## Provisional Phase 3

The draft taxonomy is in [03_product_taxonomy](../03_product_taxonomy/README.md). Canonical taxonomy tables remain empty. Provisional identifiers use the P3 prefix and are not approved DOM, MOD, SUB, or FEAT identifiers.

## Stop

The execution stops at sponsor review. It does not finalize the taxonomy, write full functional specifications, create final workflows or use cases, select a database architecture, or begin implementation.
