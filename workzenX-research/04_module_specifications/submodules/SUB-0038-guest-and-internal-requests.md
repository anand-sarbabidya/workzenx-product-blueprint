# SUB-0038 Guest and internal requests

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-026 Hotel service requests

## Feature inventory

- FEAT-00048 Track hotel service jobs (VERIFIED). FR-000150: The system shall allow an authorized user to track hotel service jobs.
- FEAT-00069 Record a guest request, complaint, or incident (VERIFIED). FR-000155: The system shall allow an authorized user to record a guest request, complaint, or incident.
- FEAT-00136 Raise a staff safety alert (PARTIALLY VERIFIED). FR-000169: The system shall allow an authorized user to raise a staff safety alert.
- FEAT-00182 Create and manage a hotel request ticket (VERIFIED). FR-000184: The system shall allow an authorized user to create and manage a hotel request ticket.
- FEAT-00188 Manage hotel service orders (VERIFIED). FR-000185: The system shall allow an authorized user to manage hotel service orders.
- FEAT-00323 Classify a hotel service request (PROPOSED). FR-000260: The system shall classify a hotel service request by category.
- FEAT-00324 Assign a hotel service request (PROPOSED). FR-000261: The system shall assign a hotel service request to a department or person.
- FEAT-00325 Set request priority and deadline (PROPOSED). FR-000262: The system shall store priority and deadline on a hotel service request.
- FEAT-00326 Escalate an overdue service request (PROPOSED). FR-000263: The system shall escalate a hotel service request that passes its deadline.
- FEAT-00327 Transfer a request between departments (PROPOSED). FR-000264: The system shall transfer a hotel service request from one department to another.
- FEAT-00328 Complete a hotel service request (PROPOSED). FR-000265: The system shall allow an authorized user to complete a hotel service request.
- FEAT-00329 Record guest feedback on a request (PROPOSED). FR-000266: The system shall record guest feedback on a completed hotel service request.
- FEAT-00330 Refer a service request to maintenance (PROPOSED). FR-000267: The system shall refer a hotel service request to maintenance when the request is a maintenance issue.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000150 (VERIFIED): The system shall allow an authorized user to track hotel service jobs.
- FR-000155 (VERIFIED): The system shall allow an authorized user to record a guest request, complaint, or incident.
- FR-000169 (PARTIALLY VERIFIED): The system shall allow an authorized user to raise a staff safety alert.
- FR-000184 (VERIFIED): The system shall allow an authorized user to create and manage a hotel request ticket.
- FR-000185 (VERIFIED): The system shall allow an authorized user to manage hotel service orders.
- FR-000260 (PROPOSED): The system shall classify a hotel service request by category.
- FR-000261 (PROPOSED): The system shall assign a hotel service request to a department or person.
- FR-000262 (PROPOSED): The system shall store priority and deadline on a hotel service request.
- FR-000263 (PROPOSED): The system shall escalate a hotel service request that passes its deadline.
- FR-000264 (PROPOSED): The system shall transfer a hotel service request from one department to another.
- FR-000265 (PROPOSED): The system shall allow an authorized user to complete a hotel service request.
- FR-000266 (PROPOSED): The system shall record guest feedback on a completed hotel service request.
- FR-000267 (PROPOSED): The system shall refer a hotel service request to maintenance when the request is a maintenance issue.

## Operational behavior

Service coordinator records guest and internal requests, complaints, incidents, and safety alerts, then classifies, assigns, prioritizes, escalates, transfers, completes, records feedback, and refers maintenance issues. Hotel requests stay distinct from generic tasks.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00155 (confirmed_constraint): A hotel service job belongs to one property and is distinct from a generic task record.
- BR-00160 (confirmed_constraint): A guest request, complaint, or incident is stored against the property and, when known, the stay.
- BR-00174 (confirmed_constraint): A safety alert is visible to the authorized responders for the property and is audited.
- BR-00189 (confirmed_constraint): A hotel request ticket keeps its own hotel request identity even when a common task or workflow service is used for assignment.
- BR-00190 (confirmed_constraint): A service order records the requested service, property, and completion state.
- BR-00265 (configurable_policy): Request categories are property configuration and distinguish guest requests from internal requests.
- BR-00266 (confirmed_constraint): Assignment of a hotel request may use common task assignment, but the hotel request remains owned by hotel service requests.
- BR-00267 (configurable_policy): Priority and deadline values are property configuration. SLA targets are not approved fixed times.
- BR-00268 (configurable_policy): Escalation timing follows the stored deadline. No sponsor-approved SLA duration is fixed by this draft.
- BR-00269 (confirmed_constraint): A department transfer records the previous and new department and keeps the request identity.
- BR-00270 (confirmed_constraint): Completion records the outcome on the hotel request. A linked task completion does not replace that record.
- BR-00271 (configurable_policy): Feedback may be recorded after completion. Whether feedback is required is property policy.
- BR-00272 (confirmed_constraint): A maintenance referral keeps the hotel request open until the referral outcome is recorded. Full maintenance management is optional.

## Acceptance criteria

- AC-000160: FR-000150 / FEAT-00048: Coordinator tracks service job S-10 for Harbor room 204. The job remains a hotel service request. A generic task in another business is not shown as this job. This is a draft acceptance criterion, not an executed software test.
- AC-000165: FR-000155 / FEAT-00069: Desk agent records a complaint from the guest in room 204. The complaint is stored for Harbor. A complaint cannot be stored against a stay in another property. This is a draft acceptance criterion, not an executed software test.
- AC-000179: FR-000169 / FEAT-00136: Attendant raises a safety alert at Harbor. Authorized Harbor responders see the alert. A Quay user does not see it. The alert remains open until an authorized close. This is a draft acceptance criterion, not an executed software test.
- AC-000194: FR-000184 / FEAT-00182: Coordinator creates ticket TCK-10 for extra towels in room 204. The ticket can be assigned. Completing a linked generic task does not by itself close the hotel ticket unless the hotel request completion is recorded. This is a draft acceptance criterion, not an executed software test.
- AC-000195: FR-000185 / FEAT-00188: Agent creates a service order for luggage assistance at Harbor. The order moves to completed only when completion is recorded. An order for Quay is outside the Harbor agent's scope. This is a draft acceptance criterion, not an executed software test.
- AC-000270: FR-000260 / FEAT-00323: Coordinator classifies ticket TCK-10 as guest amenity. The category is stored. An internal request uses an internal category. This is a draft acceptance criterion, not an executed software test.
- AC-000271: FR-000261 / FEAT-00324: Coordinator assigns TCK-10 to housekeeping. The hotel ticket shows housekeeping as assignee. The generic task service does not become the owner of the hotel request. This is a draft acceptance criterion, not an executed software test.
- AC-000272: FR-000262 / FEAT-00325: Coordinator sets TCK-10 to high priority with an illustrative deadline. The deadline is stored as an example, not an approved SLA. This is a draft acceptance criterion, not an executed software test.
- AC-000273: FR-000263 / FEAT-00326: TCK-10 passes its illustrative deadline. The system escalates it to the supervisor. The request remains open. This is a draft acceptance criterion, not an executed software test.
- AC-000274: FR-000264 / FEAT-00327: Coordinator transfers TCK-10 from front desk to engineering. The ticket remains TCK-10 and shows engineering. This is a draft acceptance criterion, not an executed software test.
- AC-000275: FR-000265 / FEAT-00328: Assignee completes TCK-10 with outcome delivered. The hotel request becomes completed. This is a draft acceptance criterion, not an executed software test.
- AC-000276: FR-000266 / FEAT-00329: Guest feedback is recorded on completed TCK-10. The feedback is stored. The request remains completed. This is a draft acceptance criterion, not an executed software test.
- AC-000277: FR-000267 / FEAT-00330: Coordinator refers TCK-10 to maintenance. The request shows referred. It is not completed until the referral outcome is recorded. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Hotel service requests depend on property context. They may reuse task and workflow services without transferring ownership of the hotel request.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.
