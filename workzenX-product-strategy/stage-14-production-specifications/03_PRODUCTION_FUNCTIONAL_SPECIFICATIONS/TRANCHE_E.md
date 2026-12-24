# Tranche E production functional specifications

Date: 2026-12-24
Status: Functional specification for review. Not implementation approval. Not production-ready.
Existing drafts are reused by reference. This tranche adds operating rules, refusals, permissions, and acceptance.

## MOD-007 Channel management

Domain: R3D-02. Tranche: E. Catalog coverage: documentation-only.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-007-*.md.

### 1. Business purpose
Publish channel inventory, rates, and restrictions, and record a failed publication without marking it successful.

### 2. Target customers and industries
Hotel distribution staff.

### 3. Module boundaries
Owns channel product maps and publication attempts. Reservation intake stays in MOD-003.

### 4. Owned data and operational records
Channel product map, publication. States: pending, published, failed.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Distribution administrator publishes.

### 6. Submodules and features
- SUB-0014 Channel inventory publication (documentation-only)
  - FEAT-00088 [documentation-only; Specified with open limitation]: Publish channel rates, availability, and restrictions
    Operating rule: FEAT-00088 Publish channel rates, availability, and restrictions. Actor authority: channel.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> published or failed. Failed -> pending on retry. Success: The Channel management record reaches the next allowed state for this action and the change is audited. Refusal: A failed publication stays failed until retry succeeds. A product must be mapped before publication. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00170 [documentation-only; Specified with open limitation]: Set channel sell limits
    Operating rule: FEAT-00170 Set channel sell limits. Actor authority: channel.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> published or failed. Failed -> pending on retry. Success: The Channel management record reaches the next allowed state for this action and the change is audited. Refusal: A failed publication stays failed until retry succeeds. A product must be mapped before publication. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00171 [documentation-only; Specified with open limitation]: Bulk-update channel inventory
    Operating rule: FEAT-00171 Bulk-update channel inventory. Actor authority: channel.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> published or failed. Failed -> pending on retry. Success: The Channel management record reaches the next allowed state for this action and the change is audited. Refusal: A failed publication stays failed until retry succeeds. A product must be mapped before publication. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00172 [documentation-only; Specified with open limitation]: Distribute a multi-property rate plan
    Operating rule: FEAT-00172 Distribute a multi-property rate plan. Actor authority: channel.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> published or failed. Failed -> pending on retry. Success: The Channel management record reaches the next allowed state for this action and the change is audited. Refusal: A failed publication stays failed until retry succeeds. A product must be mapped before publication. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00379 [documentation-only; Specified with open limitation]: Record a failed channel publication
    Operating rule: FEAT-00379 Record a failed channel publication. Actor authority: channel.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> published or failed. Failed -> pending on retry. Success: A new owning record is created in its initial state for: Record a failed channel publication. Refusal: A failed publication stays failed until retry succeeds. A product must be mapped before publication. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00380 [documentation-only; Specified with open limitation]: Map a channel product
    Operating rule: FEAT-00380 Map a channel product. Actor authority: channel.publish plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> published or failed. Failed -> pending on retry. Success: The Channel management record reaches the next allowed state for this action and the change is audited. Refusal: A failed publication stays failed until retry succeeds. A product must be mapped before publication. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional integration gateway, room availability, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0073: MOD-054 is optional. Fallback: Store the publication as pending external send.

### 10. Standalone operation
Channel management is optional for a hotel stay.
Minimum master data: the records named in section 4. Required shared services: Optional integration gateway, room availability, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: pending -> published or failed. Failed -> pending on retry.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Channel product map, sell limits.

### 12. Business-specific policies
Publication can remain pending external send when the integration gateway is absent. DEP-0073.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-007.md.

### 14. Rules and validation
A failed publication stays failed until retry succeeds. A product must be mapped before publication.
The client may validate. The server revalidates.

### 15. Statuses and transitions
pending -> published or failed. Failed -> pending on retry.

### 16. Permissions
Primary permission used by this specification: `channel.publish`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Failed publications.

### 19. Failure and recovery
Failure does not change the local availability record to published.

### 20. Audit requirements
Map, publish, failure, retry.

### 21. Acceptance criteria
A failed publication is not shown as published.

### 22. Implementation limitations
Documentation-only. No live channel is connected.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-008 Direct booking

Domain: R3D-02. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-008-*.md.

### 1. Business purpose
Accept a direct booking request and keep it pending until reservation intake succeeds.

### 2. Target customers and industries
Future direct-booking customers.

### 3. Module boundaries
Owns the booking request and website publication reference. The reservation belongs to MOD-003.

### 4. Owned data and operational records
Booking request. States: requested, accepted, rejected.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Guest submits. Reservation staff accepts into a reservation when MOD-003 is active.

### 6. Submodules and features
- SUB-0015 Booking engine (research backlog)
  - FEAT-00107 [research backlog; Deferred]: Create a direct-booking widget
    Operating rule: FEAT-00107 Create a direct-booking widget. Actor authority: booking.request plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested -> accepted or rejected. Success: Minimum contract only: A new owning record is created in its initial state for: Create a direct-booking widget. Implementation of this catalog coverage class remains deferred. Refusal: A booking request is not confirmed solely because the form was submitted. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00138 [research backlog; Deferred]: Publish a hospitality website
    Operating rule: FEAT-00138 Publish a hospitality website. Actor authority: booking.request plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested -> accepted or rejected. Success: Minimum contract only: The Direct booking record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A booking request is not confirmed solely because the form was submitted. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00381 [research backlog; Deferred]: Search direct-booking availability
    Operating rule: FEAT-00381 Search direct-booking availability. Actor authority: booking.request plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested -> accepted or rejected. Success: Minimum contract only: The Direct booking record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A booking request is not confirmed solely because the form was submitted. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00382 [research backlog; Deferred]: Submit a direct booking request
    Operating rule: FEAT-00382 Submit a direct booking request. Actor authority: booking.request plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested -> accepted or rejected. Success: Minimum contract only: The Direct booking record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A booking request is not confirmed solely because the form was submitted. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional reservation module, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0074: MOD-003 is optional. Fallback: Keep the direct booking request pending.

### 10. Standalone operation
Direct booking can record a request. Confirmation requires reservation intake.
Minimum master data: the records named in section 4. Required shared services: Optional reservation module, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: requested -> accepted or rejected.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Widget and website publication are deferred design.

### 12. Business-specific policies
The request stays pending if reservation management is absent. DEP-0074.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-008.md.

### 14. Rules and validation
A booking request is not confirmed solely because the form was submitted.
The client may validate. The server revalidates.

### 15. Statuses and transitions
requested -> accepted or rejected.

### 16. Permissions
Primary permission used by this specification: `booking.request`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Pending booking requests.

### 19. Failure and recovery
A failed handoff leaves the request pending.

### 20. Audit requirements
Submit, accept, reject.

### 21. Acceptance criteria
Submitting the form does not confirm a reservation.

### 22. Implementation limitations
Research backlog. Minimum contract recorded. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-009 Central reservations

Domain: R3D-02. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-009-*.md.

### 1. Business purpose
Create, modify, cancel, and hand off a central reservation.

### 2. Target customers and industries
Future central reservation offices.

### 3. Module boundaries
Owns the central reservation until handoff to a property.

### 4. Owned data and operational records
Central reservation. States: open, handed-off, cancelled.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Central agent.

### 6. Submodules and features
- SUB-0016 Central reservation intake (research backlog)
  - FEAT-00106 [research backlog; Deferred]: Create a central reservation
    Operating rule: FEAT-00106 Create a central reservation. Actor authority: crs.reserve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> handed-off or cancelled. Success: Minimum contract only: A new owning record is created in its initial state for: Create a central reservation. Implementation of this catalog coverage class remains deferred. Refusal: Handoff without a destination property is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00174 [research backlog; Deferred]: Guide a call-center reservation
    Operating rule: FEAT-00174 Guide a call-center reservation. Actor authority: crs.reserve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> handed-off or cancelled. Success: Minimum contract only: The Central reservations record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Handoff without a destination property is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00383 [research backlog; Deferred]: Modify a central reservation
    Operating rule: FEAT-00383 Modify a central reservation. Actor authority: crs.reserve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> handed-off or cancelled. Success: Minimum contract only: The Central reservations record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Handoff without a destination property is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00384 [research backlog; Deferred]: Cancel a central reservation
    Operating rule: FEAT-00384 Cancel a central reservation. Actor authority: crs.reserve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> handed-off or cancelled. Success: Minimum contract only: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Cancel a central reservation. Implementation of this catalog coverage class remains deferred. Refusal: Handoff without a destination property is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00385 [research backlog; Deferred]: Hand off a central reservation
    Operating rule: FEAT-00385 Hand off a central reservation. Actor authority: crs.reserve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> handed-off or cancelled. Success: Minimum contract only: The Central reservations record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Handoff without a destination property is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional property reservation module, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0075: MOD-003 is optional. Fallback: Keep the reservation at the central office.

### 10. Standalone operation
Central reservations can be held without property reservation management.
Minimum master data: the records named in section 4. Required shared services: Optional property reservation module, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: open -> handed-off or cancelled.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Destination property.

### 12. Business-specific policies
The reservation stays at the central office until handoff. DEP-0075.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-009.md.

### 14. Rules and validation
Handoff without a destination property is refused.
The client may validate. The server revalidates.

### 15. Statuses and transitions
open -> handed-off or cancelled.

### 16. Permissions
Primary permission used by this specification: `crs.reserve`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open central reservations.

### 19. Failure and recovery
A failed handoff leaves the reservation open at the central office.

### 20. Audit requirements
Create, modify, cancel, handoff.

### 21. Acceptance criteria
Handoff without a destination is refused.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-010 Revenue management

Domain: R3D-02. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-010-*.md.

### 1. Business purpose
Prepare, approve, and release a price set.

### 2. Target customers and industries
Future revenue managers.

### 3. Module boundaries
Owns price sets. Channel publication is optional.

### 4. Owned data and operational records
Price set. States: draft, approved, released.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Revenue manager drafts. Approver approves. Release is a separate action.

### 6. Submodules and features
- SUB-0017 Price controls and upload (research backlog)
  - FEAT-00108 [research backlog; Deferred]: Set a base price and upload prices
    Operating rule: FEAT-00108 Set a base price and upload prices. Actor authority: revenue.price plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> approved -> released. Success: Minimum contract only: The Revenue management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Release before approval is refused. Approval and release stay separate. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00386 [research backlog; Deferred]: Approve a price set
    Operating rule: FEAT-00386 Approve a price set. Actor authority: revenue.price plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> approved -> released. Success: Minimum contract only: The decision is recorded. Execution authority is not granted by the approval alone. Action: Approve a price set. Implementation of this catalog coverage class remains deferred. Refusal: Release before approval is refused. Approval and release stay separate. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00387 [research backlog; Deferred]: Release approved prices
    Operating rule: FEAT-00387 Release approved prices. Actor authority: revenue.price plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> approved -> released. Success: Minimum contract only: The Revenue management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Release before approval is refused. Approval and release stay separate. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional channel management, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0076: MOD-007 is optional. Fallback: Store released prices without channel publication.

### 10. Standalone operation
Prices can be released locally.
Minimum master data: the records named in section 4. Required shared services: Optional channel management, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: draft -> approved -> released.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Base price and uploaded prices.

### 12. Business-specific policies
Released prices can be stored without channel publication. DEP-0076.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-010.md.

### 14. Rules and validation
Release before approval is refused. Approval and release stay separate.
The client may validate. The server revalidates.

### 15. Statuses and transitions
draft -> approved -> released.

### 16. Permissions
Primary permission used by this specification: `revenue.price`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Released price sets.

### 19. Failure and recovery
A refused release leaves prices unreleased.

### 20. Audit requirements
Upload, approve, release.

### 21. Acceptance criteria
Release before approval is refused.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-011 Hotel content management

Domain: R3D-02. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-011-*.md.

### 1. Business purpose
Save a content version and attach a media reference.

### 2. Target customers and industries
Future hotel content administrators.

### 3. Module boundaries
Owns content versions and media references.

### 4. Owned data and operational records
Content version, media reference. States: draft, published.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Content administrator.

### 6. Submodules and features
- SUB-0018 Content and media (research backlog)
  - FEAT-00126 [research backlog; Deferred]: Manage and distribute hotel content
    Operating rule: FEAT-00126 Manage and distribute hotel content. Actor authority: content.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. Success: Minimum contract only: The Hotel content management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Publishing an empty content version is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00388 [research backlog; Deferred]: Save a content version
    Operating rule: FEAT-00388 Save a content version. Actor authority: content.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. Success: Minimum contract only: The Hotel content management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Publishing an empty content version is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00389 [research backlog; Deferred]: Attach a media reference
    Operating rule: FEAT-00389 Attach a media reference. Actor authority: content.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. Success: Minimum contract only: The Hotel content management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Publishing an empty content version is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0077: MOD-008 is optional. Fallback: Keep published content in content management.

### 10. Standalone operation
Content management does not require direct booking.
Minimum master data: the records named in section 4. Required shared services: Audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: draft -> published.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Content fields.

### 12. Business-specific policies
Published content can remain in content management if direct booking is absent. DEP-0077.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-011.md.

### 14. Rules and validation
Publishing an empty content version is refused.
The client may validate. The server revalidates.

### 15. Statuses and transitions
draft -> published.

### 16. Permissions
Primary permission used by this specification: `content.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Published content versions.

### 19. Failure and recovery
A refused publish leaves the draft.

### 20. Audit requirements
Save, attach media, publish.

### 21. Acceptance criteria
An empty version cannot be published.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-012 Market intelligence and rate parity

Domain: R3D-02. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-012-*.md.

### 1. Business purpose
Record a market observation and close a parity review.

### 2. Target customers and industries
Future revenue analysts.

### 3. Module boundaries
Owns observations and parity reviews. Own-rate comparison needs released prices.

### 4. Owned data and operational records
Observation, parity review. States: open, closed.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Analyst records and closes a review.

### 6. Submodules and features
- SUB-0019 Market comparison and parity (research backlog)
  - FEAT-00127 [research backlog; Deferred]: Review market rates and parity violations
    Operating rule: FEAT-00127 Review market rates and parity violations. Actor authority: market.review plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> closed. Success: Minimum contract only: The Market intelligence and rate parity record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Closing a review without a recorded observation is refused. Metasearch bidding is not specified as an approved operating rule. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00139 [research backlog; Deferred]: Bid and match metasearch prices
    Operating rule: FEAT-00139 Bid and match metasearch prices. Actor authority: market.review plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> closed. Success: Minimum contract only: The Market intelligence and rate parity record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Closing a review without a recorded observation is refused. Metasearch bidding is not specified as an approved operating rule. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00390 [research backlog; Deferred]: Record a market rate observation
    Operating rule: FEAT-00390 Record a market rate observation. Actor authority: market.review plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> closed. Success: Minimum contract only: A new owning record is created in its initial state for: Record a market rate observation. Implementation of this catalog coverage class remains deferred. Refusal: Closing a review without a recorded observation is refused. Metasearch bidding is not specified as an approved operating rule. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00391 [research backlog; Deferred]: Close a parity difference review
    Operating rule: FEAT-00391 Close a parity difference review. Actor authority: market.review plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> closed. Success: Minimum contract only: The Market intelligence and rate parity record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Closing a review without a recorded observation is refused. Metasearch bidding is not specified as an approved operating rule. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional revenue prices, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0078: MOD-010 is optional. Fallback: Record the observation and mark own-rate comparison unavailable.

### 10. Standalone operation
An observation can be recorded without own-rate comparison.
Minimum master data: the records named in section 4. Required shared services: Optional revenue prices, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: open -> closed.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Comparison source.

### 12. Business-specific policies
Own-rate comparison is unavailable when revenue prices are absent. DEP-0078.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-012.md.

### 14. Rules and validation
Closing a review without a recorded observation is refused. Metasearch bidding is not specified as an approved operating rule.
The client may validate. The server revalidates.

### 15. Statuses and transitions
open -> closed.

### 16. Permissions
Primary permission used by this specification: `market.review`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open parity reviews.

### 19. Failure and recovery
A refused close leaves the review open.

### 20. Audit requirements
Observation, close.

### 21. Acceptance criteria
A review with no observation cannot be closed.

### 22. Implementation limitations
Research backlog. Metasearch bidding remains unspecified beyond the catalog name.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-015 Guest communication and concierge

Domain: R3D-03. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-015-*.md.

### 1. Business purpose
Send a guest message or schedule a wake-up call and record delivery or cancellation.

### 2. Target customers and industries
Future guest-service teams.

### 3. Module boundaries
Owns guest communications, wake-up calls, and itinerary references.

### 4. Owned data and operational records
Message, wake-up call. States: scheduled, delivered, cancelled, failed.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Concierge or guest-service staff.

### 6. Submodules and features
- SUB-0023 Guest messages and concierge (research backlog)
  - FEAT-00065 [research backlog; Deferred]: Send a guest message or set a wake-up call
    Operating rule: FEAT-00065 Send a guest message or set a wake-up call. Actor authority: guest.message plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by scheduled -> delivered, cancelled, or failed. Success: Minimum contract only: The Guest communication and concierge record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A cancelled wake-up call is not delivered. Delivery status is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00128 [research backlog; Deferred]: Sell ancillary offers and guide a call-center booking
    Operating rule: FEAT-00128 Sell ancillary offers and guide a call-center booking. Actor authority: guest.message plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by scheduled -> delivered, cancelled, or failed. Success: Minimum contract only: The Guest communication and concierge record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A cancelled wake-up call is not delivered. Delivery status is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00131 [research backlog; Deferred]: Build a shared guest itinerary
    Operating rule: FEAT-00131 Build a shared guest itinerary. Actor authority: guest.message plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by scheduled -> delivered, cancelled, or failed. Success: Minimum contract only: The Guest communication and concierge record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A cancelled wake-up call is not delivered. Delivery status is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00158 [research backlog; Deferred]: Schedule a wake-up call
    Operating rule: FEAT-00158 Schedule a wake-up call. Actor authority: guest.message plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by scheduled -> delivered, cancelled, or failed. Success: Minimum contract only: The Guest communication and concierge record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A cancelled wake-up call is not delivered. Delivery status is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00398 [research backlog; Deferred]: Record message delivery status
    Operating rule: FEAT-00398 Record message delivery status. Actor authority: guest.message plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by scheduled -> delivered, cancelled, or failed. Success: Minimum contract only: A new owning record is created in its initial state for: Record message delivery status. Implementation of this catalog coverage class remains deferred. Refusal: A cancelled wake-up call is not delivered. Delivery status is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00399 [research backlog; Deferred]: Cancel a wake-up call
    Operating rule: FEAT-00399 Cancel a wake-up call. Actor authority: guest.message plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by scheduled -> delivered, cancelled, or failed. Success: Minimum contract only: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Cancel a wake-up call. Implementation of this catalog coverage class remains deferred. Refusal: A cancelled wake-up call is not delivered. Delivery status is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional reservation contact, notifications, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0081: MOD-003 is optional. Fallback: Use the guest contact stored on the communication.

### 10. Standalone operation
Communication can store its own guest contact.
Minimum master data: the records named in section 4. Required shared services: Optional reservation contact, notifications, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: scheduled -> delivered, cancelled, or failed.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Message channel.

### 12. Business-specific policies
The guest contact stored on the communication is used if reservations are absent. DEP-0081.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-015.md.

### 14. Rules and validation
A cancelled wake-up call is not delivered. Delivery status is recorded.
The client may validate. The server revalidates.

### 15. Statuses and transitions
scheduled -> delivered, cancelled, or failed.

### 16. Permissions
Primary permission used by this specification: `guest.message`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Failed messages and scheduled wake-up calls.

### 19. Failure and recovery
A failed delivery stays failed and can be retried.

### 20. Audit requirements
Send, delivery, cancel.

### 21. Acceptance criteria
A cancelled wake-up call is not delivered.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-016 Reputation and guest feedback

Domain: R3D-03. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-016-*.md.

### 1. Business purpose
Collect feedback, respond, escalate a complaint, and close a reviewed item.

### 2. Target customers and industries
Future guest-experience teams.

### 3. Module boundaries
Owns feedback records. CRM profile link is optional.

### 4. Owned data and operational records
Feedback item. States: received, responded, escalated, closed.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Guest-experience staff.

### 6. Submodules and features
- SUB-0024 Reviews and feedback (research backlog)
  - FEAT-00129 [research backlog; Deferred]: Collect reviews and guest feedback
    Operating rule: FEAT-00129 Collect reviews and guest feedback. Actor authority: feedback.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by received -> responded or escalated -> closed. Success: Minimum contract only: The Reputation and guest feedback record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Closure before review is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00400 [research backlog; Deferred]: Respond to guest feedback
    Operating rule: FEAT-00400 Respond to guest feedback. Actor authority: feedback.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by received -> responded or escalated -> closed. Success: Minimum contract only: The Reputation and guest feedback record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Closure before review is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00401 [research backlog; Deferred]: Escalate a guest complaint
    Operating rule: FEAT-00401 Escalate a guest complaint. Actor authority: feedback.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by received -> responded or escalated -> closed. Success: Minimum contract only: The Reputation and guest feedback record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Closure before review is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00402 [research backlog; Deferred]: Close reviewed feedback
    Operating rule: FEAT-00402 Close reviewed feedback. Actor authority: feedback.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by received -> responded or escalated -> closed. Success: Minimum contract only: The Reputation and guest feedback record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Closure before review is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional CRM, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0082: MOD-013 is optional. Fallback: Store feedback without a CRM profile link.

### 10. Standalone operation
Feedback does not require CRM.
Minimum master data: the records named in section 4. Required shared services: Optional CRM, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: received -> responded or escalated -> closed.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Feedback source.

### 12. Business-specific policies
Feedback can be stored without a CRM profile link. DEP-0082.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-016.md.

### 14. Rules and validation
Closure before review is refused.
The client may validate. The server revalidates.

### 15. Statuses and transitions
received -> responded or escalated -> closed.

### 16. Permissions
Primary permission used by this specification: `feedback.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open complaints.

### 19. Failure and recovery
A refused close leaves the item open.

### 20. Audit requirements
Receive, respond, escalate, close.

### 21. Acceptance criteria
An unreviewed item cannot be closed.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-020 Spa and wellness

Domain: R3D-04. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-020-*.md.

### 1. Business purpose
Schedule, assign, complete, or cancel a spa appointment.

### 2. Target customers and industries
Future spa operations.

### 3. Module boundaries
Owns spa appointments and therapist assignment.

### 4. Owned data and operational records
Appointment. States: scheduled, completed, cancelled.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Spa scheduler and therapist.

### 6. Submodules and features
- SUB-0028 Spa schedule (research backlog)
  - FEAT-00132 [research backlog; Deferred]: Schedule spa services
    Operating rule: FEAT-00132 Schedule spa services. Actor authority: spa.schedule plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by scheduled -> completed or cancelled. Success: Minimum contract only: The Spa and wellness record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Completing a cancelled appointment is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00418 [research backlog; Deferred]: Assign a spa therapist
    Operating rule: FEAT-00418 Assign a spa therapist. Actor authority: spa.schedule plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by scheduled -> completed or cancelled. Success: Minimum contract only: The Spa and wellness record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Completing a cancelled appointment is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00419 [research backlog; Deferred]: Complete a spa appointment
    Operating rule: FEAT-00419 Complete a spa appointment. Actor authority: spa.schedule plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by scheduled -> completed or cancelled. Success: Minimum contract only: The Spa and wellness record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Completing a cancelled appointment is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00420 [research backlog; Deferred]: Cancel a spa appointment
    Operating rule: FEAT-00420 Cancel a spa appointment. Actor authority: spa.schedule plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by scheduled -> completed or cancelled. Success: Minimum contract only: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Cancel a spa appointment. Implementation of this catalog coverage class remains deferred. Refusal: Completing a cancelled appointment is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional CRM name, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0086: MOD-013 is optional. Fallback: Store the guest name on the appointment.

### 10. Standalone operation
Spa scheduling can store a local guest name.
Minimum master data: the records named in section 4. Required shared services: Optional CRM name, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: scheduled -> completed or cancelled.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Service and time.

### 12. Business-specific policies
The guest name can be stored on the appointment if CRM is absent. DEP-0086.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-020.md.

### 14. Rules and validation
Completing a cancelled appointment is refused.
The client may validate. The server revalidates.

### 15. Statuses and transitions
scheduled -> completed or cancelled.

### 16. Permissions
Primary permission used by this specification: `spa.schedule`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Scheduled appointments.

### 19. Failure and recovery
A refused completion leaves the appointment scheduled.

### 20. Audit requirements
Schedule, assign, complete, cancel.

### 21. Acceptance criteria
A cancelled appointment cannot be completed.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-021 Golf and recreation

Domain: R3D-04. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-021-*.md.

### 1. Business purpose
Book, check in, or cancel a tee time.

### 2. Target customers and industries
Future golf operations.

### 3. Module boundaries
Owns tee times. Membership check is optional.

### 4. Owned data and operational records
Tee time. States: booked, checked-in, cancelled.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Golf starter or booking staff.

### 6. Submodules and features
- SUB-0029 Tee sheet and multi-course operations (research backlog)
  - FEAT-00141 [research backlog; Deferred]: Operate a golf tee sheet and multi-course operation
    Operating rule: FEAT-00141 Operate a golf tee sheet and multi-course operation. Actor authority: golf.tee plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by booked -> checked-in or cancelled. Success: Minimum contract only: The Golf and recreation record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Check-in of a cancelled tee time is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00421 [research backlog; Deferred]: Book a tee time
    Operating rule: FEAT-00421 Book a tee time. Actor authority: golf.tee plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by booked -> checked-in or cancelled. Success: Minimum contract only: A new owning record is created in its initial state for: Book a tee time. Implementation of this catalog coverage class remains deferred. Refusal: Check-in of a cancelled tee time is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00422 [research backlog; Deferred]: Check in a tee time
    Operating rule: FEAT-00422 Check in a tee time. Actor authority: golf.tee plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by booked -> checked-in or cancelled. Success: Minimum contract only: The Golf and recreation record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Check-in of a cancelled tee time is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00423 [research backlog; Deferred]: Cancel a tee time
    Operating rule: FEAT-00423 Cancel a tee time. Actor authority: golf.tee plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by booked -> checked-in or cancelled. Success: Minimum contract only: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Cancel a tee time. Implementation of this catalog coverage class remains deferred. Refusal: Check-in of a cancelled tee time is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional membership, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0087: MOD-043 is optional. Fallback: Book the tee time without a membership check.

### 10. Standalone operation
Golf booking does not require membership.
Minimum master data: the records named in section 4. Required shared services: Optional membership, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: booked -> checked-in or cancelled.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Course and tee time.

### 12. Business-specific policies
A tee time can be booked without a membership check. DEP-0087.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-021.md.

### 14. Rules and validation
Check-in of a cancelled tee time is refused.
The client may validate. The server revalidates.

### 15. Statuses and transitions
booked -> checked-in or cancelled.

### 16. Permissions
Primary permission used by this specification: `golf.tee`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Tee sheet by day.

### 19. Failure and recovery
A refused check-in leaves the tee time booked.

### 20. Audit requirements
Book, check in, cancel.

### 21. Acceptance criteria
A cancelled tee time cannot be checked in.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-022 Sales and event management

Domain: R3D-04. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-022-*.md.

### 1. Business purpose
Hold space, confirm an event, and record contract and catering references.

### 2. Target customers and industries
Future sales and events teams. This is not the original internal meeting requirement.

### 3. Module boundaries
Owns event bookings and group opportunities. Internal meetings have no canonical module. AR-DEC-005.

### 4. Owned data and operational records
Event, opportunity. States: hold, confirmed, cancelled.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Event sales user.

### 6. Submodules and features
- SUB-0030 Event booking (research backlog)
  - FEAT-00133 [research backlog; Deferred]: Create an event
    Operating rule: FEAT-00133 Create an event. Actor authority: event.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by hold -> confirmed or cancelled. Success: Minimum contract only: A new owning record is created in its initial state for: Create an event. Implementation of this catalog coverage class remains deferred. Refusal: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00424 [research backlog; Deferred]: Hold function space for an event
    Operating rule: FEAT-00424 Hold function space for an event. Actor authority: event.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by hold -> confirmed or cancelled. Success: Minimum contract only: The Sales and event management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00425 [research backlog; Deferred]: Confirm an event
    Operating rule: FEAT-00425 Confirm an event. Actor authority: event.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by hold -> confirmed or cancelled. Success: Minimum contract only: The Sales and event management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00426 [research backlog; Deferred]: Record an intended event contract reference
    Operating rule: FEAT-00426 Record an intended event contract reference. Actor authority: event.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by hold -> confirmed or cancelled. Success: Minimum contract only: A new owning record is created in its initial state for: Record an intended event contract reference. Implementation of this catalog coverage class remains deferred. Refusal: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00427 [research backlog; Deferred]: Record an intended catering request
    Operating rule: FEAT-00427 Record an intended catering request. Actor authority: event.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by hold -> confirmed or cancelled. Success: Minimum contract only: A new owning record is created in its initial state for: Record an intended catering request. Implementation of this catalog coverage class remains deferred. Refusal: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0031 Group opportunity intelligence (research backlog)
  - FEAT-00140 [research backlog; Deferred]: Identify group meeting opportunities
    Operating rule: FEAT-00140 Identify group meeting opportunities. Actor authority: event.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by hold -> confirmed or cancelled. Success: Minimum contract only: The Sales and event management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00428 [research backlog; Deferred]: Convert a group opportunity to an event
    Operating rule: FEAT-00428 Convert a group opportunity to an event. Actor authority: event.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by hold -> confirmed or cancelled. Success: Minimum contract only: The Sales and event management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional CRM contact, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0088: MOD-013 is optional. Fallback: Store the event contact on the event.

### 10. Standalone operation
An event can store its own contact.
Minimum master data: the records named in section 4. Required shared services: Optional CRM contact, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: hold -> confirmed or cancelled.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Space and date.

### 12. Business-specific policies
The event contact can be stored on the event if CRM is absent. DEP-0088.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-022.md.

### 14. Rules and validation
Confirmation without a date and space is refused. FEAT-00140 is a group sales opportunity, not an internal meeting.
The client may validate. The server revalidates.

### 15. Statuses and transitions
hold -> confirmed or cancelled.

### 16. Permissions
Primary permission used by this specification: `event.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Holds and confirmed events.

### 19. Failure and recovery
A refused confirmation leaves the hold.

### 20. Audit requirements
Hold, confirm, cancel, convert opportunity.

### 21. Acceptance criteria
An event without a date cannot be confirmed.

### 22. Implementation limitations
Research backlog. Internal meetings remain unowned.
Open decisions: AR-DEC-005
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-043 Membership and club management

Domain: R3D-09. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-043-*.md.

### 1. Business purpose
Enroll, renew, suspend, and check membership access.

### 2. Target customers and industries
Future club operations.

### 3. Module boundaries
Owns membership records. Payment reference is optional.

### 4. Owned data and operational records
Membership. States: active, suspended, expired.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Membership administrator.

### 6. Submodules and features
- SUB-0065 Membership operations (research backlog)
  - FEAT-00134 [research backlog; Deferred]: Manage club membership operations
    Operating rule: FEAT-00134 Manage club membership operations. Actor authority: membership.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> suspended or expired. Renew returns an eligible membership to active. Success: Minimum contract only: The Membership and club management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A suspended membership fails an access check. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00432 [research backlog; Deferred]: Renew a membership
    Operating rule: FEAT-00432 Renew a membership. Actor authority: membership.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> suspended or expired. Renew returns an eligible membership to active. Success: Minimum contract only: The Membership and club management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A suspended membership fails an access check. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00433 [research backlog; Deferred]: Suspend a membership
    Operating rule: FEAT-00433 Suspend a membership. Actor authority: membership.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> suspended or expired. Renew returns an eligible membership to active. Success: Minimum contract only: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Suspend a membership. Implementation of this catalog coverage class remains deferred. Refusal: A suspended membership fails an access check. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00434 [research backlog; Deferred]: Check membership access
    Operating rule: FEAT-00434 Check membership access. Actor authority: membership.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> suspended or expired. Renew returns an eligible membership to active. Success: Minimum contract only: The Membership and club management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A suspended membership fails an access check. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional payment, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0090: MOD-039 is optional. Fallback: Record membership without a payment reference.

### 10. Standalone operation
Membership does not require payment management.
Minimum master data: the records named in section 4. Required shared services: Optional payment, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: active -> suspended or expired. Renew returns an eligible membership to active.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Membership term.

### 12. Business-specific policies
Membership can be recorded without a payment reference. DEP-0090.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-043.md.

### 14. Rules and validation
A suspended membership fails an access check.
The client may validate. The server revalidates.

### 15. Statuses and transitions
active -> suspended or expired. Renew returns an eligible membership to active.

### 16. Permissions
Primary permission used by this specification: `membership.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Active and suspended memberships.

### 19. Failure and recovery
A failed access check does not change membership status.

### 20. Audit requirements
Enroll, renew, suspend, access check.

### 21. Acceptance criteria
A suspended membership fails access.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-044 Parking and valet

Domain: R3D-09. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-044-*.md.

### 1. Business purpose
Record parking entry, exit, and payment on the ticket.

### 2. Target customers and industries
Future parking operations.

### 3. Module boundaries
Owns parking tickets. Payment management is optional.

### 4. Owned data and operational records
Parking ticket. States: open, paid, exited.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Parking attendant.

### 6. Submodules and features
- SUB-0066 Parking access (research backlog)
  - FEAT-00142 [research backlog; Deferred]: Control parking access and payment
    Operating rule: FEAT-00142 Control parking access and payment. Actor authority: parking.operate plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> paid -> exited, or open -> exited when payment is recorded on exit policy later. Success: Minimum contract only: The Parking and valet record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Exit before entry is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00435 [research backlog; Deferred]: Record parking entry
    Operating rule: FEAT-00435 Record parking entry. Actor authority: parking.operate plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> paid -> exited, or open -> exited when payment is recorded on exit policy later. Success: Minimum contract only: A new owning record is created in its initial state for: Record parking entry. Implementation of this catalog coverage class remains deferred. Refusal: Exit before entry is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00436 [research backlog; Deferred]: Record parking exit
    Operating rule: FEAT-00436 Record parking exit. Actor authority: parking.operate plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> paid -> exited, or open -> exited when payment is recorded on exit policy later. Success: Minimum contract only: A new owning record is created in its initial state for: Record parking exit. Implementation of this catalog coverage class remains deferred. Refusal: Exit before entry is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00437 [research backlog; Deferred]: Record parking payment
    Operating rule: FEAT-00437 Record parking payment. Actor authority: parking.operate plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> paid -> exited, or open -> exited when payment is recorded on exit policy later. Success: Minimum contract only: A new owning record is created in its initial state for: Record parking payment. Implementation of this catalog coverage class remains deferred. Refusal: Exit before entry is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional payment, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0091: MOD-039 is optional. Fallback: Record parking payment on the ticket.

### 10. Standalone operation
Parking can record payment on the ticket.
Minimum master data: the records named in section 4. Required shared services: Optional payment, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: open -> paid -> exited, or open -> exited when payment is recorded on exit policy later.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Ticket identity.

### 12. Business-specific policies
Parking payment can be recorded on the ticket if payment management is absent. DEP-0091.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-044.md.

### 14. Rules and validation
Exit before entry is refused.
The client may validate. The server revalidates.

### 15. Statuses and transitions
open -> paid -> exited, or open -> exited when payment is recorded on exit policy later.

### 16. Permissions
Primary permission used by this specification: `parking.operate`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open tickets.

### 19. Failure and recovery
A refused exit leaves the ticket open.

### 20. Audit requirements
Entry, payment, exit.

### 21. Acceptance criteria
Exit without entry is refused.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-045 Guest technology and access

Domain: R3D-09. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-045-*.md.

### 1. Business purpose
Issue or revoke a guest or staff access credential and end a Wi-Fi grant.

### 2. Target customers and industries
Future guest technology operations.

### 3. Module boundaries
Owns credentials and Wi-Fi grants. Room master data is optional.

### 4. Owned data and operational records
Credential, Wi-Fi grant. States: issued, revoked, ended.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Access administrator.

### 6. Submodules and features
- SUB-0067 Digital keys and access (research backlog)
  - FEAT-00068 [research backlog; Deferred]: Encode or issue a room key
    Operating rule: FEAT-00068 Encode or issue a room key. Actor authority: access.credential plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by issued -> revoked. Wi-Fi grant active -> ended. Success: Minimum contract only: The Guest technology and access record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A revoked credential fails the next access check. Ending a Wi-Fi grant stops later access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00130 [research backlog; Deferred]: Manage guest and staff access
    Operating rule: FEAT-00130 Manage guest and staff access. Actor authority: access.credential plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by issued -> revoked. Wi-Fi grant active -> ended. Success: Minimum contract only: The Guest technology and access record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A revoked credential fails the next access check. Ending a Wi-Fi grant stops later access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00438 [research backlog; Deferred]: Revoke an access credential
    Operating rule: FEAT-00438 Revoke an access credential. Actor authority: access.credential plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by issued -> revoked. Wi-Fi grant active -> ended. Success: Minimum contract only: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Revoke an access credential. Implementation of this catalog coverage class remains deferred. Refusal: A revoked credential fails the next access check. Ending a Wi-Fi grant stops later access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0068 Guest Wi-Fi and in-room media (research backlog)
  - FEAT-00145 [research backlog; Deferred]: Present in-room media and manage guest Wi-Fi
    Operating rule: FEAT-00145 Present in-room media and manage guest Wi-Fi. Actor authority: access.credential plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by issued -> revoked. Wi-Fi grant active -> ended. Success: Minimum contract only: The Guest technology and access record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A revoked credential fails the next access check. Ending a Wi-Fi grant stops later access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00169 [research backlog; Deferred]: Manage guest Wi-Fi access
    Operating rule: FEAT-00169 Manage guest Wi-Fi access. Actor authority: access.credential plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by issued -> revoked. Wi-Fi grant active -> ended. Success: Minimum contract only: The Guest technology and access record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A revoked credential fails the next access check. Ending a Wi-Fi grant stops later access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00439 [research backlog; Deferred]: End a guest Wi-Fi grant
    Operating rule: FEAT-00439 End a guest Wi-Fi grant. Actor authority: access.credential plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by issued -> revoked. Wi-Fi grant active -> ended. Success: Minimum contract only: The Guest technology and access record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A revoked credential fails the next access check. Ending a Wi-Fi grant stops later access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional room reference, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0092: MOD-002 is optional. Fallback: Use a local room or door reference.

### 10. Standalone operation
Access can use a local room or door reference.
Minimum master data: the records named in section 4. Required shared services: Optional room reference, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: issued -> revoked. Wi-Fi grant active -> ended.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Credential type.

### 12. Business-specific policies
A local room or door reference is used if room management is absent. DEP-0092.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-045.md.

### 14. Rules and validation
A revoked credential fails the next access check. Ending a Wi-Fi grant stops later access.
The client may validate. The server revalidates.

### 15. Statuses and transitions
issued -> revoked. Wi-Fi grant active -> ended.

### 16. Permissions
Primary permission used by this specification: `access.credential`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Issued and revoked credentials.

### 19. Failure and recovery
A failed issue creates no active credential.

### 20. Audit requirements
Issue, revoke, Wi-Fi end.

### 21. Acceptance criteria
A revoked credential fails the next check.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-046 Sustainability and energy

Domain: R3D-09. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-046-*.md.

### 1. Business purpose
Record an energy override and correct a sustainability reading with the original value retained.

### 2. Target customers and industries
Future sustainability operations.

### 3. Module boundaries
Owns energy overrides and sustainability readings.

### 4. Owned data and operational records
Override, reading. Reading states: recorded, corrected.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Engineering or sustainability recorder.

### 6. Submodules and features
- SUB-0069 Energy control (research backlog)
  - FEAT-00143 [research backlog; Deferred]: Control guestroom energy use
    Operating rule: FEAT-00143 Control guestroom energy use. Actor authority: sustainability.record plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by recorded -> corrected, with prior value retained. Success: Minimum contract only: The Sustainability and energy record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A correction that deletes the original reading is refused. The original value remains. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00440 [research backlog; Deferred]: Record an energy-control override
    Operating rule: FEAT-00440 Record an energy-control override. Actor authority: sustainability.record plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by recorded -> corrected, with prior value retained. Success: Minimum contract only: A new owning record is created in its initial state for: Record an energy-control override. Implementation of this catalog coverage class remains deferred. Refusal: A correction that deletes the original reading is refused. The original value remains. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0070 Sustainability records (research backlog)
  - FEAT-00144 [research backlog; Deferred]: Collect hotel sustainability data
    Operating rule: FEAT-00144 Collect hotel sustainability data. Actor authority: sustainability.record plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by recorded -> corrected, with prior value retained. Success: Minimum contract only: The Sustainability and energy record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A correction that deletes the original reading is refused. The original value remains. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00441 [research backlog; Deferred]: Correct a sustainability reading
    Operating rule: FEAT-00441 Correct a sustainability reading. Actor authority: sustainability.record plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by recorded -> corrected, with prior value retained. Success: Minimum contract only: The Sustainability and energy record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A correction that deletes the original reading is refused. The original value remains. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional room or meter reference, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0093: MOD-002 is optional. Fallback: Use a local room or meter reference.

### 10. Standalone operation
Readings can use a local meter reference.
Minimum master data: the records named in section 4. Required shared services: Optional room or meter reference, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: recorded -> corrected, with prior value retained.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Meter identity.

### 12. Business-specific policies
A local room or meter reference is used if room management is absent. DEP-0093.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-046.md.

### 14. Rules and validation
A correction that deletes the original reading is refused. The original value remains.
The client may validate. The server revalidates.

### 15. Statuses and transitions
recorded -> corrected, with prior value retained.

### 16. Permissions
Primary permission used by this specification: `sustainability.record`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Recorded readings and corrections.

### 19. Failure and recovery
A refused correction leaves the original reading unchanged.

### 20. Audit requirements
Override, reading, correction with before and after.

### 21. Acceptance criteria
A correction keeps the original reading.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-047 Casino hospitality integration

Domain: R3D-09. Tranche: E. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-047-*.md.

### 1. Business purpose
Match a casino guest to a hospitality guest and record a failed match.

### 2. Target customers and industries
Future casino hospitality integrations.

### 3. Module boundaries
Owns match attempts. CRM is optional.

### 4. Owned data and operational records
Match attempt. States: matched, failed.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Integration operator.

### 6. Submodules and features
- SUB-0071 Casino and hotel data exchange (research backlog)
  - FEAT-00151 [research backlog; Deferred]: Exchange casino and hotel guest data
    Operating rule: FEAT-00151 Exchange casino and hotel guest data. Actor authority: casino.match plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by attempt -> matched or failed. Success: Minimum contract only: The Casino hospitality integration record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A failed match does not create a silent combined profile. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00442 [research backlog; Deferred]: Match a casino guest to a hospitality guest
    Operating rule: FEAT-00442 Match a casino guest to a hospitality guest. Actor authority: casino.match plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by attempt -> matched or failed. Success: Minimum contract only: The Casino hospitality integration record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A failed match does not create a silent combined profile. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00443 [research backlog; Deferred]: Record a failed casino guest match
    Operating rule: FEAT-00443 Record a failed casino guest match. Actor authority: casino.match plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by attempt -> matched or failed. Success: Minimum contract only: A new owning record is created in its initial state for: Record a failed casino guest match. Implementation of this catalog coverage class remains deferred. Refusal: A failed match does not create a silent combined profile. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional CRM, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0094: MOD-013 is optional. Fallback: Match against a local hospitality guest reference.

### 10. Standalone operation
Matching can use a local hospitality guest reference.
Minimum master data: the records named in section 4. Required shared services: Optional CRM, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: attempt -> matched or failed.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Match keys.

### 12. Business-specific policies
Matching may use a local hospitality guest reference if CRM is absent. DEP-0094.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-047.md.

### 14. Rules and validation
A failed match does not create a silent combined profile.
The client may validate. The server revalidates.

### 15. Statuses and transitions
attempt -> matched or failed.

### 16. Permissions
Primary permission used by this specification: `casino.match`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Failed matches.

### 19. Failure and recovery
A failed match is recorded and profiles stay separate.

### 20. Audit requirements
Match attempt and result.

### 21. Acceptance criteria
A failed match does not merge profiles.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.
