# Research limitations and unresolved stakeholder decisions

Date: 2026-12-23
Status: Open items for stakeholder review. This tranche does not close them.

## Evidence limitations

| ID | Limitation | Effect on the findings |
| --- | --- | --- |
| HRS-LIM-001 | Current Mews help pages did not return article text. | Mews findings stay at the 2026-12-21 historical rendered-help level. |
| HRS-LIM-002 | Flexkeeping procedure help was not opened. | Housekeeping-specialist claims remain marketing only. |
| HRS-LIM-003 | SevenRooms seating is taken from an official training manual whose date was not confirmed. Current help procedures were not opened. | RM-JRN-001 is partial. |
| HRS-LIM-004 | OpenTable restaurant seating procedure was not established. | OpenTable stays on the reserve list. |
| HRS-LIM-005 | Cloudbeds multi-property administration was not examined. | Multi-property findings rely on property context and the OPERA end-of-day procedure. |
| HRS-LIM-006 | Cloudbeds night-audit article did not describe close blockers. | No claim is made that Cloudbeds lacks those blockers. |
| HRS-LIM-007 | OPERA reservation, folio settlement, and guest messaging procedures were not re-examined in this pass. | OPERA findings are limited to queue, housekeeping, out of order, and end of day. |
| HRS-LIM-008 | Toast recipe, purchasing, and reservation procedures were not examined. | Toast findings are limited to send, hold, void, refund, and kitchen refund effect. |
| HRS-LIM-009 | Sales-to-recipe depletion procedure was not opened. | No recipe-consumption requirement is proposed. |
| HRS-LIM-010 | MarketMan purchasing and recipe pages are marketing. | Only the waste procedure is used. |
| HRS-LIM-011 | Restaurant equipment maintenance was not examined. | Restaurant maintenance restoration is a boundary note only. |
| HRS-LIM-012 | Delivery dispatch and courier handoff were not examined. | Takeaway findings are limited to void channel differences and Square recall status. |
| HRS-LIM-013 | Review comments and Capterra reviews are individual experiences. | They remain on the watch list. |
| HRS-LIM-014 | Jurisdiction rules for lodging tax, tipping, deposits, and food handling were not researched. | No compliance claim is made. GAP-0003 payment-card text remains unretrieved. |
| HRS-LIM-015 | Workforce competitors were not re-examined. | Workforce conclusions remain the accepted Stage 4 findings. |

## Unresolved stakeholder decisions

| ID | Decision | Why it is open | Related finding |
| --- | --- | --- | --- |
| HRS-DEC-001 | Must a required not-ready room hard-block check-in, or may an authorized user record a continuation? | OPERA documents a continue prompt. Cloudbeds allows a warn bypass and excludes API and bulk check-in from the checklist. | HM-SOL-002, HRS-DIFF-003 |
| HRS-DEC-002 | Is Out of Service sellable, unsellable, or a property setting? | OPERA Out of Service can remain sellable. Cloudbeds Out of Service removes sellable availability. | HM-SOL-001 |
| HRS-DEC-003 | Is inspection required before room release? | Inspected is optional in both Cloudbeds and OPERA. | HM-JRN-004 |
| HRS-DEC-004 | Which open folios, deposits, and due-outs must hard-stop business-date close? | OPERA documents several stops. Stakeholder close policy is not set. | HM-SOL-005 |
| HRS-DEC-005 | May restaurant close of day be overridden? | Square documents an owner-passcode override. | RM-SOL-002 |
| HRS-DEC-006 | When does stock reduce: hold, send, or serve? | Toast documents reduction on hold. Other products were not compared on this point. | RM-SOL-001 |
| HRS-DEC-007 | Does POS or inventory own the first waste entry? | MarketMan warns against double entry. | RM-SOL-003 |
| HRS-DEC-008 | May a hotel business charge a folio for a restaurant that is a separate business in the same tenant? | Cross-business handoff is not decided. | Configuration 9, HRS-DIFF-011 |
| HRS-DEC-009 | Is module activation per tenant, per business, or per property? | MBD-009 remains open. | Configuration 10 |
| HRS-DEC-010 | Does housekeeping use MOD-023 tasks or its own assignment record? | DEP-0052 and DEP-0054 allow either boundary. | HM-JRN-009 |
| HRS-DEC-011 | Should restaurant management later be named as a solution bundle? | The baseline has MOD-001 for hotels and no equivalent restaurant bundle. This tranche does not add one. | Provisional restaurant hierarchy |
| HRS-DEC-012 | Stage 4 decisions remain open, including minimum employee record and leave override. | This tranche reused those findings and did not reopen them. | X-SOL-001 |

## Out of scope and not started

- Canonical taxonomy changes.
- Deployed portal changes.
- Technical architecture, database design, and production implementation.
- Pricing and commercial packaging.
- Interactive HTML prototype.
- Project Management, Task Management, Configurable Workflow Management, and other enterprise research.
