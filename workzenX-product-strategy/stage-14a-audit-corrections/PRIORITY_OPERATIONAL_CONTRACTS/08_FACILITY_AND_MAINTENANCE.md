# Facility and maintenance contracts

Date: 2026-12-24
Status: Developer-level specification for review. Not implementation.
Shared rules: `00_SHARED_RULES.md`.

Facility maintenance is MOD-027. Hotel service requests are MOD-026 and are not used as the facility request record. Hotel feature identifiers are not used for this journey.

The canonical MOD-027 feature list does not include a feature named create facility service request. The original requirements ORG-0195 through ORG-0205 do require that request, triage, and work-order path. Those behaviors are specified as `S14A-CAP-006`, `S14A-CAP-007`, and `S14A-CAP-008`. They do not add catalog features.

SLA calculation remains undefined. PX-LIM-006.

Preventive-maintenance features remain future catalog coverage and are not given developer contracts here.

## S14A-CAP-006 Create a facility service request

- Classification: Developer contract for review
- Operation class: State-changing command
- Catalog note: Original requirement, no canonical feature identifier. Owning module MOD-027.

1. Business objective: Let an employee report a facility issue at a site location.
2. Actor: Employee.
3. Permission and scope: `facility.request.create`, OWN.
4. Entry point: Facility request, triage, and work order. Proposed operation `POST /facility/requests`.
5. Inputs: category, title maximum 220, description, site, location, optional asset, priority, optional attachments, optional preferred contact.
6. Preconditions: MOD-027 active. Location belongs to the site. Site is in the caller's scope.
7. Business rules: Category is an active category such as electrical, plumbing, HVAC, cleaning, or general. Preferred contact avoids unnecessary personal information. Asset, when supplied, must be at a compatible site or location. Asset implementation remains deferred; an unknown asset is refused rather than invented. Creating a request does not create a work order.
8. Validation: Location outside the site 422. Title longer than 220 returns 422. Missing description 422.
9. Success: Request submitted.
10. State change: None to submitted.
11. Records: Facility service request owned by MOD-027.
12. Cross-module effects: Supervisor triage queue can read the request.
13. Notification and audit: Request audited. Supervisor notified.
14. API: `POST /facility/requests`.
15. Failure: No request stored.
16. Recovery: Correct fields and retry.
17. Acceptance: A request whose location does not belong to the site is refused.
18. Sources: ORG-0195 through ORG-0204; facility field specification. Stage 14 cited ORG-0197 and ORG-0202 to the task screen; that citation is corrected here.
19. Unresolved: PX-LIM-006. Asset register remains deferred.
20. Dependencies: FEAT-00231, FEAT-00220 for MOD-027.

## S14A-CAP-007 Triage a facility service request

- Classification: Specified with open limitation
- Operation class: State-changing command
- Catalog note: Original requirement path. Owning module MOD-027.

1. Business objective: Approve, reject, or convert a submitted facility request.
2. Actor: Facility supervisor.
3. Permission and scope: `facility.request.manage`.
4. Entry point: Triage. Proposed operation `POST /facility/requests/{id}/triage`.
5. Inputs: request, category, priority, optional SLA policy reference, team, decision APPROVE, REJECT, or CONVERT, reason required for rejection.
6. Preconditions: Request submitted.
7. Business rules: Rejection requires a reason. Convert creates a work order through FEAT-00120. SLA policy may be referenced. The SLA calculation is not defined and is not computed. PX-LIM-006.
8. Validation: Rejection without reason 422. Unknown decision 422.
9. Success: Request triaged, rejected, or converted.
10. State change: Submitted to triaged, rejected, or converted.
11. Records: Request owned by MOD-027. Work order created only on convert.
12. Cross-module effects: Convert creates a work order owned by MOD-027.
13. Notification and audit: Triage audited. Requester notified on rejection.
14. API: `POST /facility/requests/{id}/triage`.
15. Failure: Request remains submitted.
16. Recovery: Retry triage.
17. Acceptance: Rejecting a request without a reason is refused. Triage does not display a calculated SLA due time while PX-LIM-006 is open.
18. Sources: Facility field specification; PX-LIM-006.
19. Unresolved: PX-LIM-006.
20. Dependencies: S14A-CAP-006.

## FEAT-00120 Create, start, and complete a work order

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-027

1. Business objective: Create a work order, start work, and submit completion with a resolution.
2. Actor: Supervisor creates. Technician starts and completes.
3. Permission and scope: `facility.work_order.assign` for create from triage. `facility.work_order.execute` for start and complete.
4. Entry point: Work order. Proposed operations `POST /facility/work-orders`, `POST /facility/work-orders/{id}/actions/start`, and `POST /facility/work-orders/{id}/actions/complete`.
5. Inputs: source request, planned start, planned end, completion resolution.
6. Preconditions: Request converted or supervisor creates the work order. Planned end not before planned start. Resolution required on completion.
7. Business rules: Completion without verification does not close a work order that requires verification. Hold requires a hold reason. Hotel request identifiers are not used.
8. Validation: Missing resolution 422. Planned end before planned start 422.
9. Success: Work order created, started, or submitted complete.
10. State change: Created to assigned or open. Assigned to in progress. In progress to completed pending verification when verification is required.
11. Records: Work order owned by MOD-027.
12. Cross-module effects: Verification reads the completed work order. S14A-CAP-008.
13. Notification and audit: State change audited.
14. API: Work order create, start, and complete operations.
15. Failure: Prior work-order state remains.
16. Recovery: Supply the missing resolution and retry completion.
17. Acceptance: Completion without a resolution is refused. Completion does not close a work order that still requires verification.
18. Sources: Priority journey facility request, work order, and verification; WF related to work-order execution.
19. Unresolved: PX-LIM-006.
20. Dependencies: S14A-CAP-007, FEAT-00332.

## FEAT-00332 Assign a work order to a technician

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-027

1. Business objective: Assign an active available technician or team to a work order.
2. Actor: Facility supervisor.
3. Permission and scope: `facility.work_order.assign`.
4. Entry point: Work order assignment. Proposed operation `POST /facility/work-orders/{id}/assignment`.
5. Inputs: work order, employee or team, planned start, planned end.
6. Preconditions: Technician active and available. Planned end not before planned start.
7. Business rules: Assignment does not start the work. A technician in another business is refused. Stage 14 cited the technician field to the create-user screen; the field belongs to work-order assignment.
8. Validation: Inactive technician 422. Invalid planned times 422.
9. Success: Work order assigned.
10. State change: Open to assigned.
11. Records: Work-order assignment owned by MOD-027.
12. Cross-module effects: Technician sees the work order in own or assigned scope.
13. Notification and audit: Assignment audited and technician notified.
14. API: `POST /facility/work-orders/{id}/assignment`.
15. Failure: Prior assignment remains.
16. Recovery: Assign another available technician.
17. Acceptance: Assigning an inactive technician is refused.
18. Sources: ORG-0340 and ORG-0341; `facility.work_order.assign`.
19. Unresolved: None for assignment.
20. Dependencies: FEAT-00120.

## FEAT-00333 Record work-order labor and parts

- Classification: Specified with open limitation
- Operation class: State-changing command
- Module: MOD-027

1. Business objective: Record labor time and parts used on a work order.
2. Actor: Technician.
3. Permission and scope: `facility.work_order.execute`, ASSIGNED.
4. Entry point: Work order execution. Proposed operation `POST /facility/work-orders/{id}/parts` and labor entry.
5. Inputs: work order, labor duration, part, quantity.
6. Preconditions: Work order in progress. Quantity greater than zero.
7. Business rules: Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. When inventory is active, the issue uses FEAT-00344 and fails if on-hand quantity is insufficient.
8. Validation: Quantity not greater than zero 422. Insufficient stock 409 when inventory is active.
9. Success: Labor or parts recorded.
10. State change: Work order remains in progress.
11. Records: Labor and parts owned by MOD-027. Stock issue owned by MOD-042 when inventory is active.
12. Cross-module effects: Inventory decreases only when MOD-042 accepts the issue.
13. Notification and audit: Parts and labor audited.
14. API: Parts and labor operations.
15. Failure: Work order unchanged. Stock unchanged.
16. Recovery: Correct quantity and retry.
17. Acceptance: Recording parts while inventory is inactive does not change a stock balance.
18. Sources: Facility execution fields; DEP-0059.
19. Unresolved: Asset parts linkage remains deferred with the asset module.
20. Dependencies: FEAT-00120, FEAT-00344 when inventory is active.

## S14A-CAP-008 Verify a completed work order

- Classification: Developer contract for review
- Operation class: State-changing command
- Catalog note: Verification is required by the original facility workflow and the priority journey. It is not a separate canonical feature name.

1. Business objective: Verify a completed work order, or return it to rework.
2. Actor: Facility supervisor or verifier.
3. Permission and scope: `facility.work_order.verify`. Verification does not grant execution.
4. Entry point: Work order verification. Proposed operation `POST /facility/work-orders/{id}/verification`.
5. Inputs: work order, result PASS or REWORK, notes required for rework.
6. Preconditions: Work order completed and verification required.
7. Business rules: Verification before completion is refused. Closure before required verification is refused. Verification does not release a hotel room. Rework returns the work order to the technician.
8. Validation: Rework without notes 422. Verification of an incomplete work order 409.
9. Success: Verification passed, or work order returned to rework.
10. State change: Completed to verification passed, or completed to rework.
11. Records: Verification owned by MOD-027.
12. Cross-module effects: Room restriction is cleared only by the room restore command, not by verification alone. FEAT-00334.
13. Notification and audit: Verification audited.
14. API: `POST /facility/work-orders/{id}/verification`.
15. Failure: Work order remains completed pending verification.
16. Recovery: Retry verification.
17. Acceptance: Verification before completion is refused. Verification does not release room 204.
18. Sources: Priority journey facility acceptance; original verification permission.
19. Unresolved: None for the verification rule.
20. Dependencies: FEAT-00120.

## FEAT-00019 Create a maintenance request from housekeeping

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-027

1. Business objective: Create a maintenance request from a housekeeping finding.
2. Actor: Housekeeping staff records the finding. Maintenance receives the request when MOD-027 is active.
3. Permission and scope: Finding uses housekeeping execute permission. Request ownership is MOD-027.
4. Entry point: Housekeeping finding handoff. Proposed operation `POST /maintenance/requests`.
5. Inputs: room, description, source assignment.
6. Preconditions: Finding recorded. MOD-027 active for request creation.
7. Business rules: The maintenance request is not a hotel service request. If MOD-027 is inactive, FEAT-00320 keeps the finding visible and does not invent a maintenance request.
8. Validation: Missing description 422.
9. Success: Maintenance request submitted.
10. State change: Request submitted.
11. Records: Maintenance request owned by MOD-027. Source finding remains owned by MOD-006.
12. Cross-module effects: Facility or maintenance triage can open the request.
13. Notification and audit: Request audited.
14. API: `POST /maintenance/requests`.
15. Failure: No maintenance request stored. Housekeeping finding remains.
16. Recovery: Retry request creation.
17. Acceptance: A housekeeping finding does not create a MOD-026 hotel request.
18. Sources: FEAT-00320; HM-JRN-006.
19. Unresolved: None for the handoff.
20. Dependencies: FEAT-00320, MOD-027 activation.

## FEAT-00334 Restrict a room from a maintenance work order

- Classification: Developer contract for review
- Operation class: State-changing command
- Module: MOD-027

1. Business objective: Request a room restriction from a maintenance work order, with the restriction owned by room management.
2. Actor: Maintenance coordinator or technician with restriction authority.
3. Permission and scope: Work-order execute or maintenance restriction authority, plus room restriction acceptance by MOD-002.
4. Entry point: Work order restriction. Proposed operation `POST /facility/work-orders/{id}/room-restriction`.
5. Inputs: work order, room, reason.
6. Preconditions: Work order open. Room exists.
7. Business rules: MOD-027 requests the restriction. MOD-002 owns the room restriction. FEAT-00270. Completing the work order does not restore the room. Restoration is a separate room command after the work is verified.
8. Validation: Missing reason 422.
9. Success: Room restriction active.
10. State change: Room restricted. Work order state unchanged by the restriction itself.
11. Records: Restriction owned by MOD-002. Work-order link owned by MOD-027.
12. Cross-module effects: Availability excludes the restricted room under the provisional out-of-service rule.
13. Notification and audit: Restriction audited.
14. API: `POST /facility/work-orders/{id}/room-restriction`.
15. Failure: Room remains unrestricted if the room command fails.
16. Recovery: Retry the restriction.
17. Acceptance: Work-order verification does not release the room.
18. Sources: HM-JRN-006; FEAT-00270.
19. Unresolved: HRS-DEC-002 for sellability after restriction.
20. Dependencies: FEAT-00120, FEAT-00270.

## FEAT-00051 Prioritize maintenance by room occupancy

- Classification: Developer contract for review
- Operation class: Configuration and triage rule. Not a room state change.
- Module: MOD-027

1. Business objective: Let triage raise maintenance priority when the affected room is occupied or due for arrival.
2. Actor: Facility supervisor.
3. Permission and scope: `facility.request.manage`.
4. Entry point: Triage priority.
5. Inputs: request, room occupancy, arrival due flag.
6. Preconditions: Request references a room. MOD-002 can supply occupancy.
7. Business rules: Occupancy may raise priority. It does not change room occupancy. If room management is inactive, priority uses the requester's requested priority and does not invent occupancy.
8. Validation: Unknown room 422.
9. Success: Priority updated with the occupancy reason recorded.
10. State change: Request priority may change. Room state unchanged.
11. Records: Priority decision owned by MOD-027.
12. Cross-module effects: Read of room occupancy from MOD-002.
13. Notification and audit: Priority change audited.
14. API: Part of triage.
15. Failure: Prior priority remains.
16. Recovery: Retry triage.
17. Acceptance: Raising maintenance priority does not check a guest out.
18. Sources: MOD-027 feature inventory.
19. Unresolved: None for the priority rule.
20. Dependencies: S14A-CAP-007, FEAT-00008 when room management is active.

## Onboarding reference

User invitation remains specified in the shared foundation as FEAT-00218. Configurable SaaS onboarding is the seventh journey and uses those foundation contracts in sequence: catalog publication, tenant onboarding, entitlement, business creation, template or empty start, readiness, module activation, invitation, and first operational command. The onboarding sequence is recorded in `09_CONFIGURABLE_SAAS_ONBOARDING.md`.
