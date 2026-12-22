# SUB-0013 Housekeeping inspection and exceptions

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-006 Housekeeping management

## Feature inventory

- FEAT-00018 Use housekeeping checklists and inspections (VERIFIED). FR-000137: The system shall allow an authorized user to use housekeeping checklists and inspections.
- FEAT-00067 Record housekeeping discrepancies and room conditions (VERIFIED). FR-000154: The system shall allow an authorized user to record housekeeping discrepancies and room conditions.
- FEAT-00078 Record housekeeping exceptions (VERIFIED). FR-000159: The system shall allow an authorized user to record a housekeeping exception.
- FEAT-00319 Return a failed inspection to cleaning rework (PROPOSED). FR-000256: The system shall return a failed room inspection to cleaning rework.
- FEAT-00320 Escalate a housekeeping finding to maintenance (PROPOSED). FR-000257: The system shall allow a housekeeping finding to be escalated to maintenance.
- FEAT-00321 Record linen and laundry as unresolved scope (PROPOSED). FR-000258: The system shall record linen and laundry handling as proposed or unresolved scope where evidence is insufficient.
- FEAT-00322 Record a housekeeping lost-and-found item (PROPOSED). FR-000259: The system shall allow housekeeping to record a lost-and-found item found in a room.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000137 (VERIFIED): The system shall allow an authorized user to use housekeeping checklists and inspections.
- FR-000154 (VERIFIED): The system shall allow an authorized user to record housekeeping discrepancies and room conditions.
- FR-000159 (VERIFIED): The system shall allow an authorized user to record a housekeeping exception.
- FR-000256 (PROPOSED): The system shall return a failed room inspection to cleaning rework.
- FR-000257 (PROPOSED): The system shall allow a housekeeping finding to be escalated to maintenance.
- FR-000258 (PROPOSED): The system shall record linen and laundry handling as proposed or unresolved scope where evidence is insufficient.
- FR-000259 (PROPOSED): The system shall allow housekeeping to record a lost-and-found item found in a room.

## Operational behavior

Inspector records checklists, failed inspections, rework, discrepancies, exceptions, maintenance escalation, and lost-and-found items. Linen and laundry remain unresolved under FSEED-020.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00142 (confirmed_constraint): An inspection records pass or fail against the room and the cleaning task.
- BR-00159 (confirmed_constraint): A discrepancy records the expected room condition and the observed condition.
- BR-00164 (confirmed_constraint): A housekeeping exception remains open until an authorized user resolves it.
- BR-00261 (confirmed_constraint): A failed inspection creates rework and keeps the room unreleased.
- BR-00262 (confirmed_constraint): A maintenance escalation does not itself complete the cleaning task. Maintenance module purchase is optional when a local restriction record can be stored.
- BR-00263 (unresolved_decision): Linen and laundry management remains unresolved under mandate seed FSEED-020. This draft does not treat missing evidence as exclusion and does not invent a linen procedure.
- BR-00264 (confirmed_constraint): A housekeeping lost-and-found record identifies the room and property. Hotel service requests may later track guest collection.

## Acceptance criteria

- AC-000147: FR-000137 / FEAT-00018: Inspector completes the Harbor checklist for room 204 and records a pass. The inspection is stored. A fail is stored separately and does not release the room. This is a draft acceptance criterion, not an executed software test.
- AC-000164: FR-000154 / FEAT-00067: Attendant finds Harbor room 204 occupied although the front office shows vacant. The discrepancy is stored for supervisor review. The room is not released while the discrepancy is open. This is a draft acceptance criterion, not an executed software test.
- AC-000169: FR-000159 / FEAT-00078: Supervisor records an exception because room 204 could not be cleaned. The task stays incomplete. Resolution is recorded later with the actor and time. This is a draft acceptance criterion, not an executed software test.
- AC-000266: FR-000256 / FEAT-00319: Inspector fails room 204. A rework task is created and the room stays dirty or rework. The room is not released. This is a draft acceptance criterion, not an executed software test.
- AC-000267: FR-000257 / FEAT-00320: Attendant escalates a broken lamp in room 210. A maintenance referral is stored and the room can be restricted. Full maintenance management is not required to record the referral. This is a draft acceptance criterion, not an executed software test.
- AC-000268: FR-000258 / FEAT-00321: Supervisor records that Harbor linen handling is unresolved. No linen workflow is treated as approved operation. This is a draft acceptance criterion, not an executed software test.
- AC-000269: FR-000259 / FEAT-00322: Attendant records a found item in Harbor room 204. The item is stored against the room. Collection can be tracked by hotel service requests when that module is active. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Housekeeping can operate standalone with minimum room, person, and task records. PMS synchronization is optional.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.

## Entity states

An inspection is pending, passed, or failed. A failed inspection opens rework. A maintenance finding may create a restriction. The inspection state is separate from the cleaning-task state and from the maintenance work-order state.
