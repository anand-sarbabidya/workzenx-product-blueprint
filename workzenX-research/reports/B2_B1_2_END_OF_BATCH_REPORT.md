# End-of-batch report: B-2.B1.2

Date: 2026-12-21
Stop point: capability-detail corrections and controlled tranche B-2.B1.2

Phase 1 remains closed. The seven earlier products remain partial investigations. Remaining B-2.B1 products were not started.

Canonical product assignments remain B-2.B1. The controlled tranche identifier is B-2.B1.2.

## Correction gate carried forward

The pre-tranche correction gate remains recorded in:

- [B2_CAPABILITY_DETAIL_RECONCILIATION_REPORT.md](B2_CAPABILITY_DETAIL_RECONCILIATION_REPORT.md)
- [B2_DETAIL_COMPLETENESS_BEFORE_AFTER.md](B2_DETAIL_COMPLETENESS_BEFORE_AFTER.md)
- [B2_DEPENDENCY_AND_INDEPENDENCE_ASSESSMENT.md](B2_DEPENDENCY_AND_INDEPENDENCE_ASSESSMENT.md)
- [B2_CORRECTIVE_VALIDATION_REPORT.md](B2_CORRECTIVE_VALIDATION_REPORT.md)

Historical capability identifiers DCAP-000001 through DCAP-000160 remain present. The correction did not invent undocumented facts, and it did not use documentation locators as workflow steps.

## Tranche records

| Item | Range or count |
| --- | --- |
| New discovered capabilities | DCAP-000161 through DCAP-000200, 40 records |
| New evidence claims | CLM-000375 through CLM-000420, 46 claims |
| New sources | SRC-000430 through SRC-000488, 59 sources |
| New documentation coverage units | DCV-000133 through DCV-000190, 58 units |
| New coverage links | CCL-000161 through CCL-000200 |
| Current totals | 200 capabilities, 420 claims, 475 research sources, 483 total sources |

No canonical feature IDs were assigned. The competitor feature matrix remains empty. No final workzenX use cases were created.

## Verified capability existence, workflow behavior, and documentation coverage

These three results are reported separately.

| Product | Capability existence | Documented workflow behavior | Documentation coverage |
| --- | --- | --- | --- |
| PR-0019 | Six front-office capabilities recorded from official help article text | Five operational or partial sequences recorded. Direct help retrieval required login, so findings are partially verified. | Partial. Direct help unavailable. Remaining articles unexamined. |
| PR-0020 | Four front-office capabilities recorded from protel HMS help | Operational or partial sequences recorded in protel HMS help | Partial. Cloud-specific applicability not established. Other help topics unexamined. |
| PR-0022 | One reservation capability recorded from indexed help text | Overview only. Procedure not retrieved. | Partial. Help host unavailable. |
| PR-0027 | Four FrontDesk capabilities recorded from the official FAQ | Partial sequences verified from the FAQ. Manual bodies not retrieved. | Partial. Single Reservation manual pending. |
| PR-0028 | Two front-office capabilities recorded from official product pages | Overview only. Procedure manuals not public. | Partial. Procedure manual unavailable. |
| PR-0051 | Seven capabilities recorded from Rezlynx and Access Evo help | Operational or partial sequences documented in Rezlynx or Access Evo help, partially verified against PR-0051 because identity is unresolved | Partial. Remaining help unexamined. |
| PR-0054 | Four capabilities verified from official help | Operational sequences verified | Partial. Other help articles unexamined. |
| PR-0061 | One confirmation-document capability recorded from indexed help text | Partial sequence. Reservation creation not retrieved. | Partial. Help host unavailable. |
| PR-0062 | Eight capabilities verified from official help article bodies | Six operational sequences and two partial sequences verified | Partial. Unit-condition update guide pending. Remaining articles unexamined. |
| PR-0065 | Three check-in-related capabilities recorded | Check-in sequence verified. Accompanying guest and key making only partly documented. | Partial. Reservation creation unavailable. Checkout pending. |

Of the 40 new records, 24 have an operational sequence documented, 13 have a partial sequence, and 3 are overview-only. Overview-only records are not treated as fully verified workflows.

## Independence and dependencies

No new record uses `works_independently = yes`. Thirty-three records are `no` because the examined operation depends on existing reservation, room, folio, or configuration data. Seven records are `partial` where an optional external path is documented. Commercial standalone availability is insufficient evidence for every new record.

Hotelogix checkout and Daylight key making are integration-dependent functions. Access Evo is recorded as a shared-platform function. Housekeeping status codes, cleaning schedules, and rate-plan creation are configuration options. The FortuneNext front-office guest journey is a broad functional grouping.

Native PMS operation was not treated as a sellable standalone product. Final workzenX product boundaries were not decided.

## Identity findings

- PR-0019: official pages name eZee Absolute under Yanolja Cloud Solution. Stake percentage remains unstated.
- PR-0020: Planet markets Protel Cloud PMS. Examined help identifies protel HMS. Cloud applicability remains unresolved.
- PR-0022: FLEX PMS is described as desktop or LAN software. FLEX Connect is listed separately as cloud software.
- PR-0028: FortuneNext Front Office and FX Front Office Management are named separately. PR-0028 remains the discovered IDS Next record.
- PR-0051: Access Evo sits alongside Rezlynx. A campaign page markets Guestline Evo PMS. The relationship remains unresolved.
- PR-0065: Daylight PMS is titled as formerly Shiji Enterprise Platform.

Unresolved identity is not treated as a completed product boundary. Unresolved ownership is not independence.

## Validation

Immediate validation, pre_phase2 validation, and fixture tests were executed after the tranche records and dashboard updates. Results are recorded in [RESEARCH_PROGRESS.md](../RESEARCH_PROGRESS.md).

## Outstanding limitations

- No investigated product has complete documentation coverage.
- Yanolja help required login. FLEX and RoomRaccoon help hosts did not resolve.
- IDS Next procedure manuals were not public.
- Hotelogix manual bodies were not retrieved.
- Daylight reservation creation and checkout procedures were not retrieved.
- GAP-0024 records these access and identity limitations. Earlier gaps remain open.
- Inaccessible documentation was not treated as evidence that a capability is absent.
- Structural validation does not replace manual evidence review.

## Authorization boundary

The targeted corrections and B-2.B1.2 are complete. Remaining B-2.B1 products, subsequent Phase 2 batches, canonical taxonomy, final workzenX module specifications, architecture, and software implementation were not started.
