# Problem-to-solution and customer value matrix

Date: 2026-12-23
Status: Provisional. Not an approved requirement, screen, or implementation.
Solutions are written only for problems that still need a workzenX response after [05_VALIDATED_BUSINESS_PROBLEM_REGISTER.md](05_VALIDATED_BUSINESS_PROBLEM_REGISTER.md).
No target values are set. No customer measurement was collected.

## HM-SOL-001 Separate room states stay visible

| Field | Record |
| --- | --- |
| Problem | HM-PRB-002 |
| Customer segment | Independent hotels, hotel groups, housekeeping and front desk teams |
| Operating conditions | The property sells rooms and also tracks cleanliness and restrictions |
| Root cause | Sellable availability, occupancy, cleanliness, and restriction answer different questions |
| Business consequence | A dirty room can be sold, a restricted room can be occupied, or a sellable out-of-service room can be offered for arrival |
| Existing competitor solutions | Cloudbeds keeps Dirty rooms bookable unless blocked. OPERA distinguishes Out of Service, still sellable, from Out of Order, removed from inventory. HR-SRC-004, HR-SRC-011 |
| Verified limitations or unmet needs | The distinction is documented. The opportunity is to keep the states separate in one operating view. This is not a claim that competitors lack the states. |
| Proposed workzenX response | Store and show sellable availability, occupancy, housekeeping condition, and restriction separately. A dirty status does not by itself remove inventory. A restriction states whether the room can still be sold. |
| Affected modules and submodules | MOD-002; SUB-0002, SUB-0004. MOD-006 reads condition. MOD-003 and MOD-004 consume availability and assignment. |
| Operational workflow changes | Reservation, assignment, and check-in read the relevant state instead of one combined room flag. |
| Expected customer value | Fewer arrivals assigned from a misunderstood room state. |
| Proposed measurement method | HM-MEAS-001. Count arrivals assigned to a room whose restriction or readiness rule was not satisfied. |
| Evidence confidence | High |
| Outstanding assumptions | Whether stakeholders want OPERA-style sellable Out of Service, Cloudbeds-style unsellable Out of Service, or a property setting for both. |

## HM-SOL-002 Arrival readiness follows the property rule

| Field | Record |
| --- | --- |
| Problem | HM-PRB-001 |
| Customer segment | Hotels that check guests into assigned rooms |
| Operating conditions | Housekeeping is active, or the property requires a ready room before check-in |
| Root cause | The assigned room may still be occupied, dirty, or uninspected at arrival |
| Business consequence | The guest waits, or check-in finishes before the room is ready |
| Existing competitor solutions | Cloudbeds checklist can require or warn on room readiness. OPERA can queue the arrival or prompt continuation. HR-SRC-003, HR-SRC-013 |
| Verified limitations or unmet needs | Cloudbeds checklist does not apply to API or bulk check-in. OPERA documents both a continue prompt and a finish-after-ready instruction. Continuation is a documented path, not proof of a missing control. |
| Proposed workzenX response | When MOD-006 is active, show the assigned room’s readiness on the arrival. If the property rule requires a ready room, keep check-in incomplete until the room is ready or an authorized continuation is recorded. If housekeeping is inactive, check-in still requires reservation and room context. |
| Affected modules and submodules | MOD-004 SUB-0008; MOD-002; MOD-006 SUB-0012 and SUB-0013 when active |
| Operational workflow changes | Arrival review, queue or wait, room reassignment, recorded continuation |
| Expected customer value | Front desk can see why an arrival is blocked, and a bypass remains explainable. |
| Proposed measurement method | HM-MEAS-002. Share of check-ins completed while the required readiness rule was unmet and no continuation was recorded. |
| Evidence confidence | High for the problem and market controls. Medium for the proposed required decision. |
| Outstanding assumptions | Whether stakeholders accept a recorded continuation, or require a hard block. Bulk and API check-in policy. |

## HM-SOL-003 Checkout and external completion do not release the room

| Field | Record |
| --- | --- |
| Problem | HM-PRB-003 and HM-PRB-004 |
| Customer segment | Hotels using housekeeping, including those using an external housekeeping tool |
| Operating conditions | A guest checks out or moves, or a specialist tool marks work complete |
| Root cause | Vacating a room creates cleaning work. An external completion may not update the room condition |
| Business consequence | The next guest can be offered a room that is still dirty or uninspected |
| Existing competitor solutions | Cloudbeds marks the room Dirty. Inspected is optional. Whistle completion does not update Cloudbeds condition. HR-SRC-004, HR-SRC-005 |
| Verified limitations or unmet needs | The Whistle limitation is documented for Cloudbeds. It is not a general vendor gap. |
| Proposed workzenX response | Checkout or move sets the vacated room to the property’s unclean condition. Release for the next arrival requires the configured clean or inspected state on the room record owned by MOD-002 or MOD-006. An external completion is accepted only when that room condition is updated. |
| Affected modules and submodules | MOD-004, MOD-006, MOD-002. MOD-054 only if an external tool is connected. |
| Operational workflow changes | Checkout creates or updates the cleaning need. Failed inspection returns the room to corrective cleaning. |
| Expected customer value | Room release follows a verified ready state. |
| Proposed measurement method | HM-MEAS-003. Rooms released to arrival without the required clean or inspected state. |
| Evidence confidence | High |
| Outstanding assumptions | Minimum housekeeping operation when MOD-006 is active without a mobile app. |

## HM-SOL-004 Restriction return checks remaining commitments

| Field | Record |
| --- | --- |
| Problem | HM-PRB-005 |
| Customer segment | Hotels that take rooms out of service or out of order |
| Operating conditions | A room is restricted for maintenance or another operational reason |
| Root cause | Removing one restriction does not clear other reservations, holds, or unfinished work |
| Business consequence | The room is offered while it is still committed or not restored |
| Existing competitor solutions | Cloudbeds troubleshooting after unblock. OPERA Out of Order return at end of day with a return status. HR-SRC-007, HR-SRC-010 |
| Verified limitations or unmet needs | Automatic return is documented OPERA behavior, with a return status. It is not treated here as a proven unmet need. |
| Proposed workzenX response | Ending a restriction records the return condition and rechecks reservations, holds, and other blocks before the room is treated as available. If MOD-027 is active, the maintenance work order remains the repair record. |
| Affected modules and submodules | MOD-002 SUB-0004; MOD-027 SUB-0040 when active; DEP-0053 and DEP-0060 |
| Operational workflow changes | Restrict, repair or clear, restore, recheck availability |
| Expected customer value | A restored room is available only when no remaining commitment blocks it. |
| Proposed measurement method | HM-MEAS-004. Restorations that left a remaining reservation, hold, or open restriction. |
| Evidence confidence | High for the recheck. Medium for any rule that would forbid scheduled return. |
| Outstanding assumptions | Whether stakeholders want sellable versus unsellable restriction types. |

## HM-SOL-005 Business-date close stays open while required lodging items remain

| Field | Record |
| --- | --- |
| Problem | HM-PRB-006 |
| Customer segment | Hotels that close a business date |
| Operating conditions | Front desk and, when active, folio are in use |
| Root cause | Departures, room moves, or unsettled folios can remain open at close |
| Business consequence | The next business date starts with unresolved stays or balances |
| Existing competitor solutions | OPERA end of day stops for those items. Cloudbeds night audit cannot be stopped once started, and reports need posted activity. HR-SRC-006, HR-SRC-012 |
| Verified limitations or unmet needs | Cloudbeds close blockers were not described in the opened article. No absence is claimed. |
| Proposed workzenX response | When MOD-004 night audit is active, do not mark the business date closed while a due-out, scheduled move, or required folio settlement remains unresolved. If folio is inactive, close uses the stay records that are active. |
| Affected modules and submodules | MOD-004 SUB-0009; MOD-005 when active; DEP-0047, DEP-0048 |
| Operational workflow changes | Close checklist, resolve or extend, then advance the business date |
| Expected customer value | The closed day does not hide unresolved departures. |
| Proposed measurement method | HM-MEAS-005. Business dates closed with an unresolved required item. |
| Evidence confidence | High for the OPERA control. Medium for making it a workzenX close rule. |
| Outstanding assumptions | Which open-folio and deposit cases stakeholders want as hard stops. |

## HM-SOL-006 Channel change remains pending until the external update is recorded

| Field | Record |
| --- | --- |
| Problem | HM-PRB-008 |
| Customer segment | Hotels selling through connected channels |
| Operating conditions | MOD-007 or an external channel connection is active |
| Root cause | Some channel changes must also be made outside the property system |
| Business consequence | The property record and the channel can disagree |
| Existing competitor solutions | Cloudbeds tells staff to update the OTA extranet when the channel requires it. HR-SRC-002, HR-SRC-007 |
| Verified limitations or unmet needs | Documented for Cloudbeds channel handling. Not a claim that every channel needs a manual extranet update. |
| Proposed workzenX response | A local reservation or closeout change stays marked pending external update until the channel result is recorded. Direct booking availability is not closed merely because one channel is closed. |
| Affected modules and submodules | MOD-003; MOD-007 when active; MOD-054 |
| Operational workflow changes | Local change, pending channel update, confirmed or failed external result |
| Expected customer value | Staff can see which channel changes are unfinished. |
| Proposed measurement method | HM-MEAS-006. Channel changes still pending at the next arrival review. |
| Evidence confidence | Medium |
| Outstanding assumptions | Which channels workzenX will connect. No live channel integration in this tranche. |

## HM-SOL-007 Hotel room charge waits for an eligible in-house guest

| Field | Record |
| --- | --- |
| Problem | HM-PRB-010 |
| Customer segment | Hotels with an integrated restaurant |
| Operating conditions | Hotel stay and restaurant POS are both active for the connected businesses |
| Root cause | A restaurant check can be charged only to an eligible in-house stay |
| Business consequence | A charge can miss the folio, or post to a guest who must not be charged |
| Existing competitor solutions | Simphony guest lookup, No Post display, and room-charge tender. Assignment alone does not charge. HR-SRC-021, HR-SRC-022 |
| Verified limitations or unmet needs | Market-standard control. The workzenX response is to preserve the same handoff when both sides are active. |
| Proposed workzenX response | Room charge is available only when the stay is in house and posting is allowed. Assigning the guest does not settle the check. A blocked or failed post leaves the restaurant check unsettled. |
| Affected modules and submodules | MOD-018, MOD-005, MOD-004. MOD-017 when restaurant operations are active. |
| Operational workflow changes | Lookup, eligibility check, tender, folio post, exception if posting fails |
| Expected customer value | Restaurant revenue reaches the correct folio, and a blocked guest is not charged. |
| Proposed measurement method | HM-MEAS-007. Room-charge attempts refused for No Post or non-in-house stays, and checks left unsettled after a failed post. |
| Evidence confidence | High |
| Outstanding assumptions | Whether the hotel and restaurant are one business or two businesses in one tenant. MBD decisions remain open. |

## RM-SOL-001 Order, kitchen, stock, and payment exception stay aligned

| Field | Record |
| --- | --- |
| Problem | RM-PRB-001 and RM-PRB-002 |
| Customer segment | Full-service, quick-service, takeaway, and hotel restaurants |
| Operating conditions | POS is active. Inventory is active only when stock tracking is used. |
| Root cause | Hold, send, void, and refund change different records at different times |
| Business consequence | Stock can be wrong, the kitchen can remake a refunded item, or a guest can remain charged |
| Existing competitor solutions | Toast Hold depletion and void restoration; void versus refund timing; refund does not fire a new kitchen ticket. HR-SRC-015, HR-SRC-016, HR-SRC-018 |
| Verified limitations or unmet needs | Market-standard controls with documented timing. Not a missing-function claim. |
| Proposed workzenX response | Record whether an item is unsent, held, sent, voided, or refunded. If inventory is active, apply the configured consumption timing and restore stock on the matching void. A payment exception uses void or refund according to capture and business day. A refund does not create a new kitchen ticket. |
| Affected modules and submodules | MOD-018 SUB-0026; MOD-017 SUB-0025 and SUB-0086 when restaurant operations or recipes are active; MOD-042 SUB-0084 when inventory is active; MOD-039 when payment management is active |
| Operational workflow changes | Order, hold or send, kitchen complete, pay, void or refund, stock restore |
| Expected customer value | A cancelled or refunded item does not leave stock, kitchen, and payment in disagreement. |
| Proposed measurement method | RM-MEAS-001. Voids or refunds whose stock or payment result was not recorded. |
| Evidence confidence | High for Toast timing. Medium for using the same timing as a workzenX default. |
| Outstanding assumptions | Default consumption point if stakeholders have not chosen hold, send, or serve. |

## RM-SOL-002 Close of day shows excluded checks and recorded overrides

| Field | Record |
| --- | --- |
| Problem | RM-PRB-003 |
| Customer segment | Restaurants that close a day on POS |
| Operating conditions | MOD-018 is active |
| Root cause | Open checks, tips, cash, or clock-out can remain unfinished, and an override can still produce a report |
| Business consequence | The day looks closed while sales or cash remain unresolved |
| Existing competitor solutions | Square can require close tasks, exclude open checks, allow an owner override, and refuse the report offline. HR-SRC-019 |
| Verified limitations or unmet needs | Documented Square override and exclusion. Not generalized to other POS products. |
| Proposed workzenX response | The close record lists open checks excluded from the totals and any override, with actor and reason. An offline state does not mark the day closed. Clock-out is required only if the business configured it and attendance is active. |
| Affected modules and submodules | MOD-018; MOD-031 only if the business uses attendance and configured clock-out; MOD-056 |
| Operational workflow changes | Close checklist, optional override, report, reopen unfinished checks |
| Expected customer value | Managers can see what the close left unresolved. |
| Proposed measurement method | RM-MEAS-002. Close records that excluded open checks or used an override. |
| Evidence confidence | High for the Square limitation. Medium for the proposed visible override. |
| Outstanding assumptions | Whether an override is allowed at all. |

## RM-SOL-003 Waste is recorded once

| Field | Record |
| --- | --- |
| Problem | RM-PRB-004 |
| Customer segment | Restaurants tracking inventory |
| Operating conditions | MOD-042 is active, and restaurant operations or POS may also be active |
| Root cause | Waste can be entered in more than one place |
| Business consequence | On-hand quantity and variance are understated or overstated |
| Existing competitor solutions | MarketMan waste event and double-entry warning. Restaurant365 waste log with approval. HR-SRC-024, HR-SRC-026 |
| Verified limitations or unmet needs | Market-standard control. The documented risk is duplicate entry. |
| Proposed workzenX response | One waste record reduces stock once. If POS already recorded the same waste, inventory does not record it again. Approval can be required when the business configures it. |
| Affected modules and submodules | MOD-042 SUB-0084; MOD-017 SUB-0086 when restaurant waste is used; MOD-018 when POS waste is used |
| Operational workflow changes | Record waste, optional approval, stock reduction, variance review |
| Expected customer value | Waste explains variance without a second depletion. |
| Proposed measurement method | RM-MEAS-003. Duplicate waste records for the same item, quantity, and time window. |
| Evidence confidence | High |
| Outstanding assumptions | Whether POS or inventory owns the first waste entry. |

## RM-SOL-004 Channel status remains separate from kitchen completion

| Field | Record |
| --- | --- |
| Problem | RM-PRB-005 |
| Customer segment | Takeaway and delivery restaurants |
| Operating conditions | A third-party order channel is connected |
| Root cause | Kitchen completion can update a channel status that a later recall does not reverse |
| Business consequence | The channel can show Ready while the kitchen has recalled the ticket |
| Existing competitor solutions | Square documents this recall limit when automatic order update is enabled. HR-SRC-020 |
| Verified limitations or unmet needs | Documented for that Square setting. Not a general delivery-platform finding. |
| Proposed workzenX response | Kitchen completion and channel status are separate records. A recall marks the channel status as needing correction until the channel result is recorded. |
| Affected modules and submodules | MOD-018; MOD-017 when restaurant operations are active; MOD-054 |
| Operational workflow changes | Complete, channel update, recall, pending channel correction |
| Expected customer value | Staff can see a channel status that no longer matches the kitchen. |
| Proposed measurement method | RM-MEAS-004. Recalled tickets whose channel status remained Ready. |
| Evidence confidence | Medium |
| Outstanding assumptions | Which delivery channels will be connected. |

## X-SOL-001 Workforce decisions run only for the active business modules

| Field | Record |
| --- | --- |
| Problem | RM-PRB-009 |
| Customer segment | Hotels and restaurants that also use leave or scheduling |
| Operating conditions | The accepted Stage 4 workforce configuration for that business |
| Root cause | Industry operations create shift demand, but they do not replace leave and schedule rules |
| Business consequence | A hotel or restaurant could be forced into workforce modules, or could ignore an approved leave overlap |
| Existing competitor solutions | Stage 4 remains the workforce evidence. Square can require clock-out at restaurant close. HR-SRC-019 |
| Verified limitations or unmet needs | No new workforce limitation is claimed. |
| Proposed workzenX response | Reuse Stage 4. If leave and scheduling are both active for that business, keep the leave-to-shift decision. If attendance is inactive, restaurant close does not require clock-out. Attendance-only customers still do not need hotel or restaurant modules. |
| Affected modules and submodules | MOD-031, MOD-032, MOD-033, as already assessed in Stage 4 |
| Operational workflow changes | None beyond the accepted workforce handoffs, invoked only when those modules are active |
| Expected customer value | Industry activation does not reopen or weaken the workforce boundary. |
| Proposed measurement method | Reuse WFM-MEAS-003 and WFM-MEAS-008. |
| Evidence confidence | As accepted in Stage 4 |
| Outstanding assumptions | Stage 4 open decisions, including leave override and minimum employee record. |

## Measurement notes

| ID | Measure | Baseline needed later |
| --- | --- | --- |
| HM-MEAS-001 | Arrivals assigned against an unmet restriction or readiness rule | Property room-state extract |
| HM-MEAS-002 | Check-ins completed against a required readiness rule without a recorded continuation | Arrival and check-in log |
| HM-MEAS-003 | Rooms released without the required ready state | Housekeeping and arrival log |
| HM-MEAS-004 | Restorations that ignored a remaining commitment | Restriction and reservation log |
| HM-MEAS-005 | Business dates closed with an unresolved required item | Night-audit log |
| HM-MEAS-006 | Channel changes still pending | Channel exchange log |
| HM-MEAS-007 | Room-charge refusals and failed posts | POS and folio log |
| RM-MEAS-001 | Payment exceptions without the matching stock or payment result | POS and inventory log |
| RM-MEAS-002 | Close records with excluded checks or overrides | Close-of-day log |
| RM-MEAS-003 | Duplicate waste records | Inventory waste log |
| RM-MEAS-004 | Recalled tickets with a stale channel status | Kitchen and channel log |

No numeric targets are proposed.
