# Tranche C production functional specifications

Date: 2026-12-24
Status: Functional specification for review. Not implementation approval. Not production-ready.
Existing drafts are reused by reference. This tranche adds operating rules, refusals, permissions, and acceptance.

## MOD-001 Hotel property management

Domain: R3D-01. Tranche: C. Catalog coverage: future.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-001-*.md.

### 1. Business purpose
Coordinate an active lodging stay across the lodging modules that are activated, and keep property settings distinct from those modules.

### 2. Target customers and industries
Hotel properties. A tenant may also run non-hotel businesses.

### 3. Module boundaries
Owns property settings, accommodation types, and the property business date. Does not own reservations, rooms, stays, folios, or cleaning records.

### 4. Owned data and operational records
Property, accommodation type, business date, property policy.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Property administrator configures the property. Site manager views operational status.

### 6. Submodules and features
- SUB-0001 Property operating controls (future)
  - FEAT-00192 [future; Deferred]: Coordinate property stay operations
    Operating rule: FEAT-00192 Coordinate property stay operations. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: The Hotel property management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00252 [future; Deferred]: Configure a hotel property
    Operating rule: FEAT-00252 Configure a hotel property. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: The Hotel property management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00253 [future; Deferred]: Manage multiple properties in one tenant
    Operating rule: FEAT-00253 Manage multiple properties in one tenant. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: The Hotel property management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00254 [future; Deferred]: Maintain property operational settings and policies
    Operating rule: FEAT-00254 Maintain property operational settings and policies. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: The Hotel property management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00255 [future; Deferred]: Maintain the property business date
    Operating rule: FEAT-00255 Maintain the property business date. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: The Hotel property management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00256 [future; Deferred]: Define accommodation types
    Operating rule: FEAT-00256 Define accommodation types. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: The Hotel property management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00257 [future; Deferred]: Show a property operational dashboard
    Operating rule: FEAT-00257 Show a property operational dashboard. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: The Hotel property management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00258 [future; Deferred]: Coordinate activated lodging modules
    Operating rule: FEAT-00258 Coordinate activated lodging modules. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: The Hotel property management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00259 [future; Deferred]: Control multi-property and multi-business access
    Operating rule: FEAT-00259 Control multi-property and multi-business access. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: The Hotel property management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00260 [future; Deferred]: Produce property operational reports
    Operating rule: FEAT-00260 Produce property operational reports. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: The Hotel property management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00261 [future; Deferred]: Synchronize cross-module stay status
    Operating rule: FEAT-00261 Synchronize cross-module stay status. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: The Hotel property management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00262 [future; Deferred]: Record property configuration exceptions
    Operating rule: FEAT-00262 Record property configuration exceptions. Actor authority: property.configure plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Property draft, active. Business date advances only through the front-desk close path when that path is active. Success: Minimum contract only: A new owning record is created in its initial state for: Record property configuration exceptions. Implementation of this catalog coverage class remains deferred. Refusal: A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, activation of lodging modules, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0039: MOD-003 is optional. Fallback: Coordinate only the lodging modules that are activated.
- DEP-0040: MOD-002 is optional. Fallback: Coordinate only the lodging modules that are activated.
- DEP-0041: MOD-004 is optional. Fallback: Coordinate only the lodging modules that are activated.
- DEP-0042: MOD-005 is optional. Fallback: Coordinate only the lodging modules that are activated.
- DEP-0043: MOD-006 is optional. Fallback: Coordinate only the lodging modules that are activated.

### 10. Standalone operation
Hotel property management coordinates activated lodging modules. It does not require unused distribution modules.
Minimum master data: the records named in section 4. Required shared services: Business context, activation of lodging modules, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Property draft, active. Business date advances only through the front-desk close path when that path is active.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Property settings, policies, business date. Inspection-before-release remains a property policy while HRS-DEC-003 is open.

### 12. Business-specific policies
Coordinate only activated lodging modules. DEP-0039 through DEP-0043.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-001.md.

### 14. Rules and validation
A property action cannot invent a missing reservation or room module. Multiple properties stay inside the tenant and respect business access.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Property draft, active. Business date advances only through the front-desk close path when that path is active.

### 16. Permissions
Primary permission used by this specification: `property.configure`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Property operational counts from the activated lodging modules.

### 19. Failure and recovery
A missing activated module is reported. The property record is not used to invent that module's state.

### 20. Audit requirements
Property configuration and policy changes.

### 21. Acceptance criteria
A property can be configured without activating channel management. An action that needs an inactive lodging module is refused.

### 22. Implementation limitations
Catalog coverage is future. Night audit and date close remain HRS-DEC-004.
Open decisions: HRS-DEC-003, HRS-DEC-004, HRS-DEC-009
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-002 Room management

Domain: R3D-01. Tranche: C. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-002-*.md.

### 1. Business purpose
Maintain room inventory and status, assign a room, and keep a restricted room unavailable.

### 2. Target customers and industries
Hotel businesses.

### 3. Module boundaries
Owns room type, physical room, occupancy, and room status. Cleaning records belong to housekeeping. Stay records belong to front desk.

### 4. Owned data and operational records
Room, room type, assignment, restriction. Status includes ready, occupied, dirty, clean, inspected, restricted, out of service.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Front office assigns rooms. Housekeeping updates cleaning status. Maintenance may apply a restriction.

### 6. Submodules and features
- SUB-0002 Room inventory and status (interactive)
  - FEAT-00008 [interactive; Specified with open limitation]: Review and update room status
    Operating rule: FEAT-00008 Review and update room status. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00044 [documentation-only; Specified with open limitation]: Take a room out of order or out of service
    Operating rule: FEAT-00044 Take a room out of order or out of service. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00159 [documentation-only; Specified with open limitation]: Take a room out of service
    Operating rule: FEAT-00159 Take a room out of service. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00263 [documentation-only; Specified with open limitation]: Define room types and categories
    Operating rule: FEAT-00263 Define room types and categories. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00264 [documentation-only; Specified with open limitation]: Maintain physical room inventory
    Operating rule: FEAT-00264 Maintain physical room inventory. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00265 [documentation-only; Specified with open limitation]: Configure room amenities
    Operating rule: FEAT-00265 Configure room amenities. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00266 [documentation-only; Specified with open limitation]: Set room occupancy capacity
    Operating rule: FEAT-00266 Set room occupancy capacity. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00267 [documentation-only; Specified with open limitation]: Reconcile room occupancy
    Operating rule: FEAT-00267 Reconcile room occupancy. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00268 [interactive; Specified with open limitation]: Record housekeeping status on a room
    Operating rule: FEAT-00268 Record housekeeping status on a room. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: A new owning record is created in its initial state for: Record housekeeping status on a room. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00269 [documentation-only; Specified with open limitation]: Record a room inspection result
    Operating rule: FEAT-00269 Record a room inspection result. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: A new owning record is created in its initial state for: Record a room inspection result. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00270 [interactive; Specified with open limitation]: Apply a maintenance restriction to a room
    Operating rule: FEAT-00270 Apply a maintenance restriction to a room. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0003 Room allocation (interactive)
  - FEAT-00005 [interactive; Specified with open limitation]: View the room diary and assign rooms
    Operating rule: FEAT-00005 View the room diary and assign rooms. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00164 [documentation-only; Specified with open limitation]: Place a room on hold
    Operating rule: FEAT-00164 Place a room on hold. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00165 [documentation-only; Specified with open limitation]: Swap or shift assigned rooms
    Operating rule: FEAT-00165 Swap or shift assigned rooms. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00166 [documentation-only; Specified with open limitation]: Move an in-house guest to another room
    Operating rule: FEAT-00166 Move an in-house guest to another room. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00167 [documentation-only; Specified with open limitation]: Batch-assign rooms to arrivals
    Operating rule: FEAT-00167 Batch-assign rooms to arrivals. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00271 [documentation-only; Specified with open limitation]: Allocate a room type to a reservation
    Operating rule: FEAT-00271 Allocate a room type to a reservation. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00272 [documentation-only; Specified with open limitation]: Change an assigned room
    Operating rule: FEAT-00272 Change an assigned room. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0004 Room availability and restrictions (documentation-only)
  - FEAT-00066 [documentation-only; Specified with open limitation]: Set availability, restrictions, and sell limits
    Operating rule: FEAT-00066 Set availability, restrictions, and sell limits. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00177 [documentation-only; Specified with open limitation]: Review property availability
    Operating rule: FEAT-00177 Review property availability. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00190 [documentation-only; Specified with open limitation]: Maintain sell limits
    Operating rule: FEAT-00190 Maintain sell limits. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00191 [documentation-only; Specified with open limitation]: Apply a temporary room condition
    Operating rule: FEAT-00191 Apply a temporary room condition. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00273 [documentation-only; Specified with open limitation]: Report room availability
    Operating rule: FEAT-00273 Report room availability. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00274 [documentation-only; Specified with open limitation]: Distinguish sellable availability from physical inventory
    Operating rule: FEAT-00274 Distinguish sellable availability from physical inventory. Actor authority: rooms.status.update plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open. Success: The Room management record reaches the next allowed state for this action and the change is audited. Refusal: A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Property context, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0056: depends on MOD-050 (required). If absent: Block room operations and record the missing property context.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Room management needs property context. Housekeeping may keep a minimum room list if this module is absent. DEP-0052.
Minimum master data: the records named in section 4. Required shared services: Property context, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Room types, amenities, occupancy capacity, sell limits.

### 12. Business-specific policies
Out of service sellability remains HRS-DEC-002. A restricted or dirty room is not offered as ready.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-002.md.

### 14. Rules and validation
A room belongs to one property. Assignment of a restricted room is refused. Sellable availability is distinct from physical inventory.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Status changes by explicit actions. Checkout dirties the room. Release to ready is a separate action while HRS-DEC-003 is open.

### 16. Permissions
Primary permission used by this specification: `rooms.status.update`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Availability and room status counts.

### 19. Failure and recovery
A refused assignment leaves the previous room assignment unchanged.

### 20. Audit requirements
Status change, assignment, restriction.

### 21. Acceptance criteria
A restricted room is not assigned as ready. Availability reporting does not treat a physical room as sellable when it is restricted.

### 22. Implementation limitations
Some allocation features are documentation-only. Out-of-service policy is open.
Open decisions: HRS-DEC-002, HRS-DEC-003
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-003 Reservation management

Domain: R3D-01. Tranche: C. Catalog coverage: interactive.
Specification status: Functionally specified for review. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-003-*.md.

### 1. Business purpose
Create, modify, cancel, and reinstate a reservation with guest, dates, and room type.

### 2. Target customers and industries
Hotel reservation staff and, later, booking channels.

### 3. Module boundaries
Owns the reservation. Room assignment may be completed in MOD-002. Folio charges belong to MOD-005.

### 4. Owned data and operational records
Reservation. States: confirmed, cancelled, no-show, waitlisted.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Reservation agent creates and modifies. Front desk consumes the reservation at arrival.

### 6. Submodules and features
- SUB-0005 Individual reservations (interactive)
  - FEAT-00002 [interactive; Functionally specified for review]: Search availability and create a reservation
    Operating rule: FEAT-00002 Search availability and create a reservation. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: The Reservation management record reaches the next allowed state for this action and the change is audited. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00003 [documentation-only; Functionally specified for review]: Cancel or reinstate a reservation
    Operating rule: FEAT-00003 Cancel or reinstate a reservation. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Cancel or reinstate a reservation. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00037 [documentation-only; Functionally specified for review]: Book a member rate or multi-leg stay
    Operating rule: FEAT-00037 Book a member rate or multi-leg stay. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: A new owning record is created in its initial state for: Book a member rate or multi-leg stay. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00063 [documentation-only; Functionally specified for review]: Create a walk-in reservation
    Operating rule: FEAT-00063 Create a walk-in reservation. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: A new owning record is created in its initial state for: Create a walk-in reservation. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00091 [documentation-only; Functionally specified for review]: Create a split-stay reservation
    Operating rule: FEAT-00091 Create a split-stay reservation. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: A new owning record is created in its initial state for: Create a split-stay reservation. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00093 [documentation-only; Functionally specified for review]: Issue a booking confirmation
    Operating rule: FEAT-00093 Issue a booking confirmation. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: The Reservation management record reaches the next allowed state for this action and the change is audited. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00176 [documentation-only; Functionally specified for review]: Book a multi-leg stay
    Operating rule: FEAT-00176 Book a multi-leg stay. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: A new owning record is created in its initial state for: Book a multi-leg stay. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00275 [documentation-only; Functionally specified for review]: Create a corporate reservation
    Operating rule: FEAT-00275 Create a corporate reservation. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: A new owning record is created in its initial state for: Create a corporate reservation. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00276 [documentation-only; Functionally specified for review]: Modify a reservation
    Operating rule: FEAT-00276 Modify a reservation. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: The Reservation management record reaches the next allowed state for this action and the change is audited. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00277 [documentation-only; Functionally specified for review]: Record a reservation deposit or guarantee
    Operating rule: FEAT-00277 Record a reservation deposit or guarantee. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: A new owning record is created in its initial state for: Record a reservation deposit or guarantee. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00278 [documentation-only; Functionally specified for review]: Process a no-show
    Operating rule: FEAT-00278 Process a no-show. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: The Reservation management record reaches the next allowed state for this action and the change is audited. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00279 [documentation-only; Functionally specified for review]: Place a reservation on a waiting list
    Operating rule: FEAT-00279 Place a reservation on a waiting list. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: The Reservation management record reaches the next allowed state for this action and the change is audited. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00280 [documentation-only; Functionally specified for review]: Schedule arrival and departure
    Operating rule: FEAT-00280 Schedule arrival and departure. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: The Reservation management record reaches the next allowed state for this action and the change is audited. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00281 [documentation-only; Functionally specified for review]: Record booking source and guest details
    Operating rule: FEAT-00281 Record booking source and guest details. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: A new owning record is created in its initial state for: Record booking source and guest details. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00282 [documentation-only; Functionally specified for review]: Select a room type during booking
    Operating rule: FEAT-00282 Select a room type during booking. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: The Reservation management record reaches the next allowed state for this action and the change is audited. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0006 Group and block reservations (documentation-only)
  - FEAT-00004 [documentation-only; Functionally specified for review]: Create and manage group blocks
    Operating rule: FEAT-00004 Create and manage group blocks. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: A new owning record is created in its initial state for: Create and manage group blocks. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00283 [documentation-only; Functionally specified for review]: Apply group overbooking and sell-limit policy
    Operating rule: FEAT-00283 Apply group overbooking and sell-limit policy. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: The Reservation management record reaches the next allowed state for this action and the change is audited. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0007 Rates and packages (documentation-only)
  - FEAT-00092 [documentation-only; Functionally specified for review]: Create a rate plan
    Operating rule: FEAT-00092 Create a rate plan. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: A new owning record is created in its initial state for: Create a rate plan. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00284 [documentation-only; Functionally specified for review]: Attach a package to a rate plan
    Operating rule: FEAT-00284 Attach a package to a rate plan. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: The Reservation management record reaches the next allowed state for this action and the change is audited. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00285 [documentation-only; Functionally specified for review]: Produce reservation reports
    Operating rule: FEAT-00285 Produce reservation reports. Actor authority: reservations.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated. Success: The Reservation management record reaches the next allowed state for this action and the change is audited. Refusal: A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, optional room availability, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0044: MOD-002 is optional. Fallback: Use a local availability view when room management is absent.

### 10. Standalone operation
A local availability view is used when room management is absent. DEP-0044.
Minimum master data: the records named in section 4. Required shared services: Business context, optional room availability, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Rate plan and package references. Rates may be stored locally when revenue management is absent.

### 12. Business-specific policies
Walk-in, corporate, group, and split-stay reservations are reservation records with the same identity and date rules.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-003.md.

### 14. Rules and validation
A reservation without dates or guest identity is refused. Departure is after arrival. Cancel and reinstate are explicit actions.
The client may validate. The server revalidates.

### 15. Statuses and transitions
confirmed -> cancelled, no-show, or in-house through front desk. Cancelled may be reinstated.

### 16. Permissions
Primary permission used by this specification: `reservations.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Arrivals, departures, cancellations.

### 19. Failure and recovery
A refused create stores no reservation.

### 20. Audit requirements
Create, modify, cancel, reinstate, no-show.

### 21. Acceptance criteria
A reservation without dates is refused. A cancelled reservation cannot be checked in.

### 22. Implementation limitations
Group overbooking policy is not decided. Deposit guarantee does not invent payment settlement rules.
Open decisions: HRS-DEC-001
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-004 Front desk and night audit

Domain: R3D-01. Tranche: C. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-004-*.md.

### 1. Business purpose
Check a guest in and out against a reservation and room. Checkout dirties the room and does not release it.

### 2. Target customers and industries
Front desk staff.

### 3. Module boundaries
Owns the stay. Reservation belongs to MOD-003. Room status belongs to MOD-002. Folio belongs to MOD-005.

### 4. Owned data and operational records
Stay. States: expected, queued, in-house, checked-out.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Front desk checks in and out. Night audit remains future coverage.

### 6. Submodules and features
- SUB-0008 Check-in and check-out (interactive)
  - FEAT-00006 [interactive; Specified with open limitation]: Check a guest in
    Operating rule: FEAT-00006 Check a guest in. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00007 [documentation-only; Specified with open limitation]: Queue an arrival
    Operating rule: FEAT-00007 Queue an arrival. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00043 [interactive; Specified with open limitation]: Check a guest out
    Operating rule: FEAT-00043 Check a guest out. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00087 [documentation-only; Specified with open limitation]: Check out from a departure list or report
    Operating rule: FEAT-00087 Check out from a departure list or report. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00094 [documentation-only; Specified with open limitation]: Add an accompanying guest
    Operating rule: FEAT-00094 Add an accompanying guest. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00110 [documentation-only; Specified with open limitation]: Complete mobile or guest self check-in
    Operating rule: FEAT-00110 Complete mobile or guest self check-in. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00160 [documentation-only; Specified with open limitation]: Flag an arrival for advance check-in
    Operating rule: FEAT-00160 Flag an arrival for advance check-in. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00161 [documentation-only; Specified with open limitation]: Check in multiple arrivals together
    Operating rule: FEAT-00161 Check in multiple arrivals together. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00162 [documentation-only; Specified with open limitation]: Reverse a same-day check-in
    Operating rule: FEAT-00162 Reverse a same-day check-in. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00163 [documentation-only; Specified with open limitation]: Reinstate a checked-out reservation
    Operating rule: FEAT-00163 Reinstate a checked-out reservation. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00286 [documentation-only; Specified with open limitation]: Register a guest at arrival
    Operating rule: FEAT-00286 Register a guest at arrival. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: A new owning record is created in its initial state for: Register a guest at arrival. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00287 [documentation-only; Specified with open limitation]: Record identity verification status
    Operating rule: FEAT-00287 Record identity verification status. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: A new owning record is created in its initial state for: Record identity verification status. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00288 [documentation-only; Specified with open limitation]: Perform early check-in
    Operating rule: FEAT-00288 Perform early check-in. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00289 [documentation-only; Specified with open limitation]: Check in a walk-in guest
    Operating rule: FEAT-00289 Check in a walk-in guest. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00290 [documentation-only; Specified with open limitation]: Operate an in-house stay
    Operating rule: FEAT-00290 Operate an in-house stay. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00291 [documentation-only; Specified with open limitation]: Perform late check-out
    Operating rule: FEAT-00291 Perform late check-out. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00292 [documentation-only; Specified with open limitation]: Perform express checkout
    Operating rule: FEAT-00292 Perform express checkout. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00293 [documentation-only; Specified with open limitation]: Handle a check-out exception
    Operating rule: FEAT-00293 Handle a check-out exception. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00294 [documentation-only; Specified with open limitation]: Change a room during the stay
    Operating rule: FEAT-00294 Change a room during the stay. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0009 Night audit and cashier close (future)
  - FEAT-00011 [future; Deferred]: Close the business date
    Operating rule: FEAT-00011 Close the business date. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: Minimum contract only: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00045 [future; Deferred]: Close a cashier shift
    Operating rule: FEAT-00045 Close a cashier shift. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: Minimum contract only: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00295 [future; Deferred]: Open a cashier shift
    Operating rule: FEAT-00295 Open a cashier shift. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: Minimum contract only: A new owning record is created in its initial state for: Open a cashier shift. Implementation of this catalog coverage class remains deferred. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00296 [future; Deferred]: Hand over a front-desk shift
    Operating rule: FEAT-00296 Hand over a front-desk shift. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: Minimum contract only: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00297 [future; Deferred]: Reconcile reservations and occupancy
    Operating rule: FEAT-00297 Reconcile reservations and occupancy. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: Minimum contract only: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00298 [future; Deferred]: Run night audit checks
    Operating rule: FEAT-00298 Run night audit checks. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: Minimum contract only: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00299 [future; Deferred]: Advance the business date
    Operating rule: FEAT-00299 Advance the business date. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: Minimum contract only: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00300 [future; Deferred]: Record a night-audit exception
    Operating rule: FEAT-00300 Record a night-audit exception. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: Minimum contract only: A new owning record is created in its initial state for: Record a night-audit exception. Implementation of this catalog coverage class remains deferred. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00301 [future; Deferred]: Produce front-desk operational reports
    Operating rule: FEAT-00301 Produce front-desk operational reports. Actor authority: frontdesk.checkin plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action. Success: Minimum contract only: The Front desk and night audit record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Reservation context, room context, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0045: depends on MOD-003 (required). If absent: Block check-in and record the missing reservation context.
- DEP-0046: depends on MOD-002 (required). If absent: Block room assignment and record the missing room context.

### 9. Optional dependencies
- DEP-0047: MOD-005 is optional. Fallback: Check out without folio settlement when folio is not active.

### 10. Standalone operation
Check-in requires reservation and room context. DEP-0045 and DEP-0046. Folio is optional at checkout.
Minimum master data: the records named in section 4. Required shared services: Reservation context, room context, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Not-ready arrival policy remains HRS-DEC-001. Both refusal and authorized continuation stay visible. Neither is approved.

### 12. Business-specific policies
Checkout without folio settlement is allowed when folio is inactive. DEP-0047.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-004.md.

### 14. Rules and validation
Check-in without reservation context or room context is refused. A dirty or restricted room is not treated as ready. Checkout does not set the room ready.
The client may validate. The server revalidates.

### 15. Statuses and transitions
expected -> in-house -> checked-out. Same-day reverse of check-in is an explicit action.

### 16. Permissions
Primary permission used by this specification: `frontdesk.checkin`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Arrivals, in-house, departures.

### 19. Failure and recovery
A refused check-in leaves the reservation confirmed and the room unoccupied.

### 20. Audit requirements
Check-in, room, check-out, reverse.

### 21. Acceptance criteria
Checkout leaves the room dirty. A check-in without a reservation is refused.

### 22. Implementation limitations
Night audit, cashier close, and business-date advance remain future coverage and HRS-DEC-004.
Open decisions: HRS-DEC-001, HRS-DEC-004
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-005 Guest folio and billing

Domain: R3D-01. Tranche: C. Catalog coverage: documentation-only.
Specification status: Jurisdiction-dependent. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-005-*.md.

### 1. Business purpose
Open a stay folio, post and adjust charges, and settle without inventing tax rules.

### 2. Target customers and industries
Hotel cashiers and front desk.

### 3. Module boundaries
Owns folio windows, charges, and settlement records. Accounting and payment services are optional.

### 4. Owned data and operational records
Folio, charge, payment posting. States: open, settled, reopened.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Folio clerk posts charges. Refund approval is separate from posting.

### 6. Submodules and features
- SUB-0010 Folio charges and adjustments (documentation-only)
  - FEAT-00010 [documentation-only; Jurisdiction-dependent]: Open and manage a guest folio
    Operating rule: FEAT-00010 Open and manage a guest folio. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: A new owning record is created in its initial state for: Open and manage a guest folio. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00038 [documentation-only; Jurisdiction-dependent]: Post a reservation charge
    Operating rule: FEAT-00038 Post a reservation charge. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00039 [documentation-only; Jurisdiction-dependent]: Adjust a reservation charge
    Operating rule: FEAT-00039 Adjust a reservation charge. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00040 [documentation-only; Jurisdiction-dependent]: Transfer reservation charges
    Operating rule: FEAT-00040 Transfer reservation charges. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00089 [documentation-only; Jurisdiction-dependent]: Split a bill and adjust folio lines
    Operating rule: FEAT-00089 Split a bill and adjust folio lines. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00302 [documentation-only; Jurisdiction-dependent]: Create multiple folio windows
    Operating rule: FEAT-00302 Create multiple folio windows. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: A new owning record is created in its initial state for: Create multiple folio windows. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00303 [documentation-only; Jurisdiction-dependent]: Configure charge types
    Operating rule: FEAT-00303 Configure charge types. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00304 [documentation-only; Jurisdiction-dependent]: Post a room charge
    Operating rule: FEAT-00304 Post a room charge. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00305 [documentation-only; Jurisdiction-dependent]: Post an ancillary charge
    Operating rule: FEAT-00305 Post an ancillary charge. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00306 [documentation-only; Jurisdiction-dependent]: Apply a folio discount
    Operating rule: FEAT-00306 Apply a folio discount. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00307 [documentation-only; Jurisdiction-dependent]: Post a deposit to a folio
    Operating rule: FEAT-00307 Post a deposit to a folio. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00308 [documentation-only; Jurisdiction-dependent]: Route charges to corporate billing
    Operating rule: FEAT-00308 Route charges to corporate billing. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0011 Folio settlement and invoicing (documentation-only)
  - FEAT-00041 [documentation-only; Jurisdiction-dependent]: Post a folio payment
    Operating rule: FEAT-00041 Post a folio payment. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00042 [documentation-only; Jurisdiction-dependent]: Generate a folio or invoice
    Operating rule: FEAT-00042 Generate a folio or invoice. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00064 [documentation-only; Jurisdiction-dependent]: Keep a folio open after departure
    Operating rule: FEAT-00064 Keep a folio open after departure. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00074 [documentation-only; Jurisdiction-dependent]: Export folio or fiscal supporting documents
    Operating rule: FEAT-00074 Export folio or fiscal supporting documents. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00090 [documentation-only; Jurisdiction-dependent]: Refund a folio payment
    Operating rule: FEAT-00090 Refund a folio payment. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00179 [documentation-only; Jurisdiction-dependent]: Maintain fiscal supporting documents
    Operating rule: FEAT-00179 Maintain fiscal supporting documents. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00309 [documentation-only; Jurisdiction-dependent]: Request and approve a refund
    Operating rule: FEAT-00309 Request and approve a refund. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00310 [documentation-only; Jurisdiction-dependent]: Settle a folio
    Operating rule: FEAT-00310 Settle a folio. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00311 [documentation-only; Jurisdiction-dependent]: Configure tax and service charge display
    Operating rule: FEAT-00311 Configure tax and service charge display. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00312 [documentation-only; Jurisdiction-dependent]: Reconcile folio postings
    Operating rule: FEAT-00312 Reconcile folio postings. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00313 [documentation-only; Jurisdiction-dependent]: Retain folio history
    Operating rule: FEAT-00313 Retain folio history. Actor authority: folio.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used. Success: The Guest folio and billing record reaches the next allowed state for this action and the change is audited. Refusal: A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Stay context, optional payment record, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0048: depends on MOD-004 (required). If absent: Block stay folio opening and record the missing stay.

### 9. Optional dependencies
- DEP-0049: MOD-036 is optional. Fallback: Keep folio records inside guest billing.
- DEP-0050: MOD-039 is optional. Fallback: Record payment without executing a payment service.
- DEP-0051: MOD-058 is optional. Fallback: Record tender without gateway execution.

### 10. Standalone operation
Folio requires a stay. Accounting and payment execution are optional. DEP-0049 through DEP-0051.
Minimum master data: the records named in section 4. Required shared services: Stay context, optional payment record, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Charge types. Tax and service-charge display is configuration and does not invent a jurisdiction tax rule.

### 12. Business-specific policies
Settlement with an unresolved balance policy stays blocked until the balance rule is decided.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-005.md.

### 14. Rules and validation
A folio requires a stay. DEP-0048. An adjustment references the original charge. A refund cannot exceed the captured amount. Fiscal document rules are jurisdiction-dependent.
The client may validate. The server revalidates.

### 15. Statuses and transitions
open -> settled. Reopen is an explicit action. A folio may remain open after departure when that feature is used.

### 16. Permissions
Primary permission used by this specification: `folio.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open folios and unsettled balances. Tax totals are not invented.

### 19. Failure and recovery
A refused posting leaves the folio balance unchanged.

### 20. Audit requirements
Post, adjust, transfer, payment, refund, settle.

### 21. Acceptance criteria
Opening a folio without a stay is refused. A tax calculation without a jurisdiction rule is refused.

### 22. Implementation limitations
Documentation-only in Stage 13. Tax and fiscal rules are jurisdiction-dependent.
Open decisions: GAP-0018, HRS-DEC-004
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-006 Housekeeping management

Domain: R3D-01. Tranche: C. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-006-*.md.

### 1. Business purpose
Assign cleaning, record inspection, and release a room only at the configured ready state.

### 2. Target customers and industries
Housekeeping staff and supervisors.

### 3. Module boundaries
Owns cleaning assignments, checklist results, inspection, linen and amenity usage, and housekeeping lost-and-found records. Room master status is coordinated with MOD-002. Facility requests belong to MOD-027. Lost-and-found ownership versus hotel requests remains AR-DEC-002.

### 4. Owned data and operational records
Cleaning assignment, inspection, lost-and-found item. Assignment states: assigned, accepted, in progress, pending inspection, rework, inspection passed.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Supervisor assigns with housekeeping.assignment.assign. Staff executes with housekeeping.cleaning.execute. Inspector uses housekeeping.inspection.verify.

### 6. Submodules and features
- SUB-0012 Cleaning assignment and status (interactive)
  - FEAT-00009 [documentation-only; Specified with open limitation]: Generate and assign housekeeping tasks
    Operating rule: FEAT-00009 Generate and assign housekeeping tasks. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00017 [documentation-only; Specified with open limitation]: Assign cleaning jobs and show the housekeeping timeline
    Operating rule: FEAT-00017 Assign cleaning jobs and show the housekeeping timeline. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00020 [documentation-only; Specified with open limitation]: Synchronize housekeeping with the property system
    Operating rule: FEAT-00020 Synchronize housekeeping with the property system. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00046 [documentation-only; Specified with open limitation]: Predict or record cleaning duration
    Operating rule: FEAT-00046 Predict or record cleaning duration. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00047 [documentation-only; Specified with open limitation]: View housekeeping work above one property
    Operating rule: FEAT-00047 View housekeeping work above one property. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00095 [documentation-only; Specified with open limitation]: Configure housekeeping status codes and cleaning schedules
    Operating rule: FEAT-00095 Configure housekeeping status codes and cleaning schedules. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00180 [documentation-only; Specified with open limitation]: Use the housekeeping board
    Operating rule: FEAT-00180 Use the housekeeping board. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00181 [documentation-only; Specified with open limitation]: Track housekeeping attendant progress
    Operating rule: FEAT-00181 Track housekeeping attendant progress. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00314 [documentation-only; Specified with open limitation]: Maintain housekeeping personnel assignments
    Operating rule: FEAT-00314 Maintain housekeeping personnel assignments. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00315 [documentation-only; Specified with open limitation]: Assign cleaning manually or automatically
    Operating rule: FEAT-00315 Assign cleaning manually or automatically. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00316 [documentation-only; Specified with open limitation]: Set cleaning priority
    Operating rule: FEAT-00316 Set cleaning priority. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00317 [interactive; Specified with open limitation]: Release a room after cleaning
    Operating rule: FEAT-00317 Release a room after cleaning. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The room is released only when the configured ready condition is met and no maintenance restriction remains. Refusal: Release before inspection is refused while inspection is required. HRS-DEC-003 remains open. Verification of a work order does not release the room. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00318 [documentation-only; Specified with open limitation]: Report housekeeping productivity
    Operating rule: FEAT-00318 Report housekeeping productivity. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0013 Housekeeping inspection and exceptions (interactive)
  - FEAT-00018 [documentation-only; Specified with open limitation]: Use housekeeping checklists and inspections
    Operating rule: FEAT-00018 Use housekeeping checklists and inspections. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The inspection result PASS, FAIL, or REWORK is recorded. PASS does not set the room Ready while HRS-DEC-003 is open. Refusal: Inspection notes are required for FAIL or REWORK. An inspection that is not pending is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00067 [documentation-only; Specified with open limitation]: Record housekeeping discrepancies and room conditions
    Operating rule: FEAT-00067 Record housekeeping discrepancies and room conditions. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: A new owning record is created in its initial state for: Record housekeeping discrepancies and room conditions. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00078 [documentation-only; Specified with open limitation]: Record housekeeping exceptions
    Operating rule: FEAT-00078 Record housekeeping exceptions. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: A new owning record is created in its initial state for: Record housekeeping exceptions. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00319 [interactive; Specified with open limitation]: Return a failed inspection to cleaning rework
    Operating rule: FEAT-00319 Return a failed inspection to cleaning rework. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00320 [documentation-only; Specified with open limitation]: Escalate a housekeeping finding to maintenance
    Operating rule: FEAT-00320 Escalate a housekeeping finding to maintenance. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: The Housekeeping management record reaches the next allowed state for this action and the change is audited. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00321 [documentation-only; Specified with open limitation]: Record linen and laundry as unresolved scope
    Operating rule: FEAT-00321 Record linen and laundry as unresolved scope. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: A new owning record is created in its initial state for: Record linen and laundry as unresolved scope. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00322 [documentation-only; Specified with open limitation]: Record a housekeeping lost-and-found item
    Operating rule: FEAT-00322 Record a housekeeping lost-and-found item. Actor authority: housekeeping.cleaning.execute plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action. Success: A new owning record is created in its initial state for: Record a housekeeping lost-and-found item. Refusal: Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Minimum room list, audit, optional facility referral.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0052: MOD-002 is optional. Fallback: Use a minimum room list maintained by housekeeping.
- DEP-0053: MOD-027 is optional. Fallback: Store a local maintenance referral and room restriction.

### 10. Standalone operation
Housekeeping may use a minimum room list. Maintenance referral can be stored locally. DEP-0052 and DEP-0053. Hotel PMS synchronization is optional.
Minimum master data: the records named in section 4. Required shared services: Minimum room list, audit, optional facility referral.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Service types CHECKOUT_CLEAN, STAYOVER, DEEP_CLEAN, TURNDOWN. Inspection required is a property policy while HRS-DEC-003 is open.

### 12. Business-specific policies
PASS records the inspection. It does not by itself set the room Ready while HRS-DEC-003 is open. FAIL or REWORK returns the assignment to rework. Linen rows remain required. FEAT-00321 does not remove them.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-006.md.

### 14. Rules and validation
Required checklist items are mandatory. Issue category and description are required when an issue is found. Inspection notes are required for fail or rework. An active maintenance restriction blocks release. HRS-DEC-010 keeps housekeeping assignment as the owning record.
The client may validate. The server revalidates.

### 15. Statuses and transitions
assigned -> accepted -> in progress -> pending inspection -> passed or rework. Release is a separate action.

### 16. Permissions
Primary permission used by this specification: `housekeeping.cleaning.execute`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Dirty, assigned, cleaning, pending inspection, rework, ready, workload. Average turnaround stays evidence-incomplete.

### 19. Failure and recovery
Cleaning can still submit if the facility request service is unavailable. The issue remains visible. A failed handoff does not mark the room ready.

### 20. Audit requirements
Assignment, checklist, inspection result, release, lost-and-found custody.

### 21. Acceptance criteria
PASS does not close HRS-DEC-003. Release before the configured ready condition is refused. A restricted room is not released.

### 22. Implementation limitations
The original guide says PASS sets Ready. That sentence conflicts with HRS-DEC-003 and is not approved.
Open decisions: HRS-DEC-003, HRS-DEC-010, AR-DEC-002
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-017 Restaurant management

Domain: R3D-04. Tranche: C. Catalog coverage: interactive.
Specification status: Functionally specified for review. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-017-*.md.

### 1. Business purpose
Open a service period, seat a table, and move a kitchen ticket from sent to prepared.

### 2. Target customers and industries
Restaurant businesses.

### 3. Module boundaries
Owns service period, table seating, and kitchen tickets. Check payment belongs to MOD-018.

### 4. Owned data and operational records
Service period, table, kitchen ticket. Ticket states: sent, prepared.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Floor staff seats tables. Kitchen marks tickets prepared.

### 6. Submodules and features
- SUB-0025 Restaurant operations (interactive)
  - FEAT-00149 [documentation-only; Functionally specified for review]: Represent restaurant management beyond the register
    Operating rule: FEAT-00149 Represent restaurant management beyond the register. Actor authority: restaurant.service plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by period open; ticket sent -> prepared. Success: The Restaurant management record reaches the next allowed state for this action and the change is audited. Refusal: A ticket cannot be prepared before it is sent. Seating requires an open service period. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00403 [documentation-only; Functionally specified for review]: Open a restaurant service period
    Operating rule: FEAT-00403 Open a restaurant service period. Actor authority: restaurant.service plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by period open; ticket sent -> prepared. Success: A new owning record is created in its initial state for: Open a restaurant service period. Refusal: A ticket cannot be prepared before it is sent. Seating requires an open service period. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00404 [documentation-only; Functionally specified for review]: Seat a restaurant table
    Operating rule: FEAT-00404 Seat a restaurant table. Actor authority: restaurant.service plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by period open; ticket sent -> prepared. Success: The Restaurant management record reaches the next allowed state for this action and the change is audited. Refusal: A ticket cannot be prepared before it is sent. Seating requires an open service period. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00405 [interactive; Functionally specified for review]: Send a kitchen ticket
    Operating rule: FEAT-00405 Send a kitchen ticket. Actor authority: restaurant.service plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by period open; ticket sent -> prepared. Success: The Restaurant management record reaches the next allowed state for this action and the change is audited. Refusal: A ticket cannot be prepared before it is sent. Seating requires an open service period. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00406 [interactive; Functionally specified for review]: Mark a kitchen ticket prepared
    Operating rule: FEAT-00406 Mark a kitchen ticket prepared. Actor authority: restaurant.service plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by period open; ticket sent -> prepared. Success: The Restaurant management record reaches the next allowed state for this action and the change is audited. Refusal: A ticket cannot be prepared before it is sent. Seating requires an open service period. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0086 Recipes, food cost, and outlet exceptions (future)
  - FEAT-00407 [future; Deferred]: Maintain a recipe reference
    Operating rule: FEAT-00407 Maintain a recipe reference. Actor authority: restaurant.service plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by period open; ticket sent -> prepared. Success: Minimum contract only: The Restaurant management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: A ticket cannot be prepared before it is sent. Seating requires an open service period. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00408 [future; Deferred]: Record an intended food cost
    Operating rule: FEAT-00408 Record an intended food cost. Actor authority: restaurant.service plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by period open; ticket sent -> prepared. Success: Minimum contract only: A new owning record is created in its initial state for: Record an intended food cost. Implementation of this catalog coverage class remains deferred. Refusal: A ticket cannot be prepared before it is sent. Seating requires an open service period. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00409 [future; Deferred]: Record outlet waste
    Operating rule: FEAT-00409 Record outlet waste. Actor authority: restaurant.service plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by period open; ticket sent -> prepared. Success: Minimum contract only: A new owning record is created in its initial state for: Record outlet waste. Implementation of this catalog coverage class remains deferred. Refusal: A ticket cannot be prepared before it is sent. Seating requires an open service period. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00410 [future; Deferred]: Record a room-service order
    Operating rule: FEAT-00410 Record a room-service order. Actor authority: restaurant.service plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by period open; ticket sent -> prepared. Success: Minimum contract only: A new owning record is created in its initial state for: Record a room-service order. Implementation of this catalog coverage class remains deferred. Refusal: A ticket cannot be prepared before it is sent. Seating requires an open service period. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00411 [future; Deferred]: Record a minibar posting
    Operating rule: FEAT-00411 Record a minibar posting. Actor authority: restaurant.service plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by period open; ticket sent -> prepared. Success: Minimum contract only: A new owning record is created in its initial state for: Record a minibar posting. Implementation of this catalog coverage class remains deferred. Refusal: A ticket cannot be prepared before it is sent. Seating requires an open service period. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, optional POS check, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0095: depends on MOD-050 (required). If absent: Block restaurant service and record the missing business context.

### 9. Optional dependencies
- DEP-0083: MOD-018 is optional. Fallback: Keep the kitchen ticket and leave settlement pending.

### 10. Standalone operation
Restaurant service needs business context. DEP-0095. Settlement may remain pending.
Minimum master data: the records named in section 4. Required shared services: Business context, optional POS check, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: period open; ticket sent -> prepared.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Service period and table identity.

### 12. Business-specific policies
Kitchen tickets can continue if settlement is pending. DEP-0083. Recipe, waste, room service, and minibar remain future coverage.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-017.md.

### 14. Rules and validation
A ticket cannot be prepared before it is sent. Seating requires an open service period.
The client may validate. The server revalidates.

### 15. Statuses and transitions
period open; ticket sent -> prepared.

### 16. Permissions
Primary permission used by this specification: `restaurant.service`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open tickets and prepared tickets.

### 19. Failure and recovery
A refused prepare leaves the ticket sent.

### 20. Audit requirements
Period open, seat, ticket send, ticket prepared.

### 21. Acceptance criteria
Preparing an unsent ticket is refused.

### 22. Implementation limitations
Food cost and outlet exceptions remain future. Waste ownership remains HRS-DEC-007.
Open decisions: HRS-DEC-007, HRS-DEC-011
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-018 Point of sale

Domain: R3D-04. Tranche: C. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-018-*.md.

### 1. Business purpose
Open a check, add items, take a local payment, close the check, and close the business day.

### 2. Target customers and industries
Restaurant outlet staff.

### 3. Module boundaries
Owns menu items, checks, and local tender. Provider execution belongs to MOD-058 when active.

### 4. Owned data and operational records
Menu item, check, check line, local payment. Check states: open, sent, prepared, payment-failed, paid, closed. Day states: open, closed.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Server opens checks. Cashier takes payment. Manager closes the day.

### 6. Submodules and features
- SUB-0026 Outlet checks and menu (interactive)
  - FEAT-00111 [interactive; Specified with open limitation]: Take an outlet payment and maintain menu items
    Operating rule: FEAT-00111 Take an outlet payment and maintain menu items. Actor authority: pos.check.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> sent -> prepared -> paid -> closed. Day open -> closed only when checks that must be settled are settled, unless a later approved override exists. Success: The Point of sale record reaches the next allowed state for this action and the change is audited. Refusal: A check cannot close unpaid. A new check is refused after day close. Offline day close is refused. A failed payment stays visible until a successful payment. Void is an explicit action. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00168 [documentation-only; Specified with open limitation]: Add or archive a menu item
    Operating rule: FEAT-00168 Add or archive a menu item. Actor authority: pos.check.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> sent -> prepared -> paid -> closed. Day open -> closed only when checks that must be settled are settled, unless a later approved override exists. Success: The Point of sale record reaches the next allowed state for this action and the change is audited. Refusal: A check cannot close unpaid. A new check is refused after day close. Offline day close is refused. A failed payment stays visible until a successful payment. Void is an explicit action. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00412 [interactive; Specified with open limitation]: Open an outlet check
    Operating rule: FEAT-00412 Open an outlet check. Actor authority: pos.check.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> sent -> prepared -> paid -> closed. Day open -> closed only when checks that must be settled are settled, unless a later approved override exists. Success: A new owning record is created in its initial state for: Open an outlet check. Refusal: A check cannot close unpaid. A new check is refused after day close. Offline day close is refused. A failed payment stays visible until a successful payment. Void is an explicit action. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00413 [documentation-only; Specified with open limitation]: Add an item to a check
    Operating rule: FEAT-00413 Add an item to a check. Actor authority: pos.check.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> sent -> prepared -> paid -> closed. Day open -> closed only when checks that must be settled are settled, unless a later approved override exists. Success: The Point of sale record reaches the next allowed state for this action and the change is audited. Refusal: A check cannot close unpaid. A new check is refused after day close. Offline day close is refused. A failed payment stays visible until a successful payment. Void is an explicit action. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00414 [documentation-only; Specified with open limitation]: Void an outlet check
    Operating rule: FEAT-00414 Void an outlet check. Actor authority: pos.check.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> sent -> prepared -> paid -> closed. Day open -> closed only when checks that must be settled are settled, unless a later approved override exists. Success: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Void an outlet check. Refusal: A check cannot close unpaid. A new check is refused after day close. Offline day close is refused. A failed payment stays visible until a successful payment. Void is an explicit action. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, optional payment management, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0084: MOD-039 is optional. Fallback: Record the outlet payment locally on the check.

### 10. Standalone operation
POS can record local payment. Payment provider is optional.
Minimum master data: the records named in section 4. Required shared services: Business context, optional payment management, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: open -> sent -> prepared -> paid -> closed. Day open -> closed only when checks that must be settled are settled, unless a later approved override exists.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Menu items. Day-close override remains HRS-DEC-005 and is not approved. Stock reduction timing remains HRS-DEC-006.

### 12. Business-specific policies
Outlet payment can be recorded locally when payment management is inactive. DEP-0084. Cross-business hotel charge remains blocked under HRS-DEC-008.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-018.md.

### 14. Rules and validation
A check cannot close unpaid. A new check is refused after day close. Offline day close is refused. A failed payment stays visible until a successful payment. Void is an explicit action.
The client may validate. The server revalidates.

### 15. Statuses and transitions
open -> sent -> prepared -> paid -> closed. Day open -> closed only when checks that must be settled are settled, unless a later approved override exists.

### 16. Permissions
Primary permission used by this specification: `pos.check.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open checks, paid checks, day status.

### 19. Failure and recovery
A failed payment leaves the check unpaid. The check is not closed.

### 20. Audit requirements
Open, add item, payment result, close, day close.

### 21. Acceptance criteria
Unpaid close is refused. A new check after day close is refused. A failed payment does not close the check.

### 22. Implementation limitations
Day-close override and stock timing remain open decisions. Demonstration override is not a production rule.
Open decisions: HRS-DEC-005, HRS-DEC-006, HRS-DEC-008
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-019 Dining reservations

Domain: R3D-04. Tranche: C. Catalog coverage: documentation-only.
Specification status: Functionally specified for review. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-019-*.md.

### 1. Business purpose
Book, modify, cancel, and seat a dining reservation.

### 2. Target customers and industries
Restaurant hosts.

### 3. Module boundaries
Owns the dining reservation. Restaurant table records are optional.

### 4. Owned data and operational records
Dining reservation. States: booked, seated, cancelled, no-show.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Host books and seats.

### 6. Submodules and features
- SUB-0027 Dining booking (documentation-only)
  - FEAT-00124 [documentation-only; Functionally specified for review]: Book a dining reservation
    Operating rule: FEAT-00124 Book a dining reservation. Actor authority: dining.reserve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by booked -> seated, cancelled, or no-show. Success: A new owning record is created in its initial state for: Book a dining reservation. Refusal: A booking needs guest identity, time, and party size. Seating a cancelled reservation is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00415 [documentation-only; Functionally specified for review]: Modify a dining reservation
    Operating rule: FEAT-00415 Modify a dining reservation. Actor authority: dining.reserve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by booked -> seated, cancelled, or no-show. Success: The Dining reservations record reaches the next allowed state for this action and the change is audited. Refusal: A booking needs guest identity, time, and party size. Seating a cancelled reservation is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00416 [documentation-only; Functionally specified for review]: Cancel a dining reservation
    Operating rule: FEAT-00416 Cancel a dining reservation. Actor authority: dining.reserve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by booked -> seated, cancelled, or no-show. Success: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Cancel a dining reservation. Refusal: A booking needs guest identity, time, and party size. Seating a cancelled reservation is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00417 [documentation-only; Functionally specified for review]: Seat a dining reservation
    Operating rule: FEAT-00417 Seat a dining reservation. Actor authority: dining.reserve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by booked -> seated, cancelled, or no-show. Success: The Dining reservations record reaches the next allowed state for this action and the change is audited. Refusal: A booking needs guest identity, time, and party size. Seating a cancelled reservation is refused. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0085: MOD-017 is optional. Fallback: Seat the reservation without a restaurant table record.

### 10. Standalone operation
Dining reservations can operate without restaurant table management.
Minimum master data: the records named in section 4. Required shared services: Business context, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: booked -> seated, cancelled, or no-show.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Party size, time, guest name.

### 12. Business-specific policies
A dining reservation can be seated without a restaurant table record. DEP-0085.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-019.md.

### 14. Rules and validation
A booking needs guest identity, time, and party size. Seating a cancelled reservation is refused.
The client may validate. The server revalidates.

### 15. Statuses and transitions
booked -> seated, cancelled, or no-show.

### 16. Permissions
Primary permission used by this specification: `dining.reserve`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Bookings by time and status.

### 19. Failure and recovery
A refused seat leaves the reservation booked.

### 20. Audit requirements
Book, modify, cancel, seat, no-show.

### 21. Acceptance criteria
Seating a cancelled reservation is refused.

### 22. Implementation limitations
Stage 13 treated this module as documentation-only.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-026 Hotel service requests

Domain: R3D-05. Tranche: C. Catalog coverage: documentation-only.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-026-*.md.

### 1. Business purpose
Record a hotel service request, assign it, and complete or escalate it. This is not a facility work order.

### 2. Target customers and industries
Hotel guest-service and internal hotel teams.

### 3. Module boundaries
Owns hotel request tickets, handover, and tracked items. Facility requests and work orders belong to MOD-027. Lost-and-found ownership remains AR-DEC-002.

### 4. Owned data and operational records
Hotel request. States: open, assigned, complete, escalated.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Guest-service staff creates and assigns. Department staff completes assigned requests.

### 6. Submodules and features
- SUB-0038 Guest and internal requests (documentation-only)
  - FEAT-00048 [documentation-only; Specified with open limitation]: Track hotel service jobs
    Operating rule: FEAT-00048 Track hotel service jobs. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00069 [documentation-only; Specified with open limitation]: Record a guest request, complaint, or incident
    Operating rule: FEAT-00069 Record a guest request, complaint, or incident. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: A new owning record is created in its initial state for: Record a guest request, complaint, or incident. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00136 [documentation-only; Specified with open limitation]: Raise a staff safety alert
    Operating rule: FEAT-00136 Raise a staff safety alert. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00182 [documentation-only; Specified with open limitation]: Create and manage a hotel request ticket
    Operating rule: FEAT-00182 Create and manage a hotel request ticket. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: A new owning record is created in its initial state for: Create and manage a hotel request ticket. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00188 [documentation-only; Specified with open limitation]: Manage hotel service orders
    Operating rule: FEAT-00188 Manage hotel service orders. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00323 [documentation-only; Specified with open limitation]: Classify a hotel service request
    Operating rule: FEAT-00323 Classify a hotel service request. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00324 [documentation-only; Specified with open limitation]: Assign a hotel service request
    Operating rule: FEAT-00324 Assign a hotel service request. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00325 [documentation-only; Specified with open limitation]: Set request priority and deadline
    Operating rule: FEAT-00325 Set request priority and deadline. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00326 [documentation-only; Specified with open limitation]: Escalate an overdue service request
    Operating rule: FEAT-00326 Escalate an overdue service request. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00327 [documentation-only; Specified with open limitation]: Transfer a request between departments
    Operating rule: FEAT-00327 Transfer a request between departments. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00328 [documentation-only; Specified with open limitation]: Complete a hotel service request
    Operating rule: FEAT-00328 Complete a hotel service request. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00329 [documentation-only; Specified with open limitation]: Record guest feedback on a request
    Operating rule: FEAT-00329 Record guest feedback on a request. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: A new owning record is created in its initial state for: Record guest feedback on a request. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00330 [documentation-only; Specified with open limitation]: Refer a service request to maintenance
    Operating rule: FEAT-00330 Refer a service request to maintenance. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0039 Shift handover and item tracking (documentation-only)
  - FEAT-00071 [documentation-only; Specified with open limitation]: Record a shift handover
    Operating rule: FEAT-00071 Record a shift handover. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: A new owning record is created in its initial state for: Record a shift handover. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00072 [documentation-only; Specified with open limitation]: Track parcels, valet, baggage, or lost items
    Operating rule: FEAT-00072 Track parcels, valet, baggage, or lost items. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00331 [documentation-only; Specified with open limitation]: Report hotel service requests
    Operating rule: FEAT-00331 Report hotel service requests. Actor authority: hotel.request.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by open -> assigned -> complete or escalated. Success: The Hotel service requests record reaches the next allowed state for this action and the change is audited. Refusal: Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Property context, optional task record, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0055: depends on MOD-050 (required). If absent: Block the request and record the missing property context.

### 9. Optional dependencies
- DEP-0054: MOD-023 is optional. Fallback: Assign the hotel request without a generic task record.

### 10. Standalone operation
Hotel requests need property context. Task management and facility management are optional.
Minimum master data: the records named in section 4. Required shared services: Property context, optional task record, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: open -> assigned -> complete or escalated.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Request classification, priority, deadline.

### 12. Business-specific policies
A hotel request can be assigned without a generic task. DEP-0054. Referral to maintenance keeps both records.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-026.md.

### 14. Rules and validation
Completion without assignment is refused. Property context is required. DEP-0055. A referred request stays open if maintenance intake fails.
The client may validate. The server revalidates.

### 15. Statuses and transitions
open -> assigned -> complete or escalated.

### 16. Permissions
Primary permission used by this specification: `hotel.request.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open, overdue, and completed requests.

### 19. Failure and recovery
Referral failure leaves the hotel request open.

### 20. Audit requirements
Create, assign, transfer, complete, refer.

### 21. Acceptance criteria
A facility work order identifier is not used as the hotel request. Completion without assignment is refused.

### 22. Implementation limitations
Lost-and-found ownership is undecided.
Open decisions: AR-DEC-002
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-027 Maintenance management and CMMS

Domain: R3D-05. Tranche: C. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-027-*.md.

### 1. Business purpose
Request, triage, assign, execute, verify, and close a work order. Verification does not release a room.

### 2. Target customers and industries
Facility technicians and supervisors. Hotel housekeeping may refer issues here.

### 3. Module boundaries
Owns facility service requests and work orders. This is not MOD-026. Asset register and stock are optional.

### 4. Owned data and operational records
Service request, work order, time log, parts row. Request states: submitted, triaged, rejected, converted. Work order states: assigned, in progress, on hold, complete, verification passed, rework, closed.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Requester uses facility.request.create. Supervisor uses facility.request.manage, facility.work_order.assign, and facility.work_order.verify. Technician uses facility.work_order.execute.

### 6. Submodules and features
- SUB-0040 Work orders (interactive)
  - FEAT-00019 [documentation-only; Specified with open limitation]: Create a maintenance request from housekeeping
    Operating rule: FEAT-00019 Create a maintenance request from housekeeping. Actor authority: facility.work_order.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed. Success: A new owning record is created in its initial state for: Create a maintenance request from housekeeping. Refusal: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00051 [documentation-only; Specified with open limitation]: Prioritize maintenance by room occupancy
    Operating rule: FEAT-00051 Prioritize maintenance by room occupancy. Actor authority: facility.work_order.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed. Success: The Maintenance management and CMMS record reaches the next allowed state for this action and the change is audited. Refusal: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00120 [interactive; Specified with open limitation]: Create, start, and complete a work order
    Operating rule: FEAT-00120 Create, start, and complete a work order. Actor authority: facility.work_order.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed. Success: A new owning record is created in its initial state for: Create, start, and complete a work order. Refusal: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00332 [documentation-only; Specified with open limitation]: Assign a work order to a technician
    Operating rule: FEAT-00332 Assign a work order to a technician. Actor authority: facility.work_order.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed. Success: The Maintenance management and CMMS record reaches the next allowed state for this action and the change is audited. Refusal: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00333 [documentation-only; Specified with open limitation]: Record work-order labor and parts
    Operating rule: FEAT-00333 Record work-order labor and parts. Actor authority: facility.work_order.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed. Success: A new owning record is created in its initial state for: Record work-order labor and parts. Refusal: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00334 [interactive; Specified with open limitation]: Restrict a room from a maintenance work order
    Operating rule: FEAT-00334 Restrict a room from a maintenance work order. Actor authority: facility.work_order.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed. Success: The Maintenance management and CMMS record reaches the next allowed state for this action and the change is audited. Refusal: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0041 Preventive maintenance (future)
  - FEAT-00021 [future; Deferred]: Plan and schedule preventive maintenance
    Operating rule: FEAT-00021 Plan and schedule preventive maintenance. Actor authority: facility.work_order.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed. Success: Minimum contract only: The Maintenance management and CMMS record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00050 [future; Deferred]: Control a preventive-maintenance cycle
    Operating rule: FEAT-00050 Control a preventive-maintenance cycle. Actor authority: facility.work_order.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed. Success: Minimum contract only: The Maintenance management and CMMS record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00335 [future; Deferred]: Generate due preventive work
    Operating rule: FEAT-00335 Generate due preventive work. Actor authority: facility.work_order.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed. Success: Minimum contract only: The Maintenance management and CMMS record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00336 [future; Deferred]: Defer preventive maintenance
    Operating rule: FEAT-00336 Defer preventive maintenance. Actor authority: facility.work_order.assign plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed. Success: Minimum contract only: The Maintenance management and CMMS record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Site and location, audit, optional asset and stock.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0057: MOD-006 is optional. Fallback: Accept a maintenance request entered directly.
- DEP-0058: MOD-028 is optional. Fallback: Record the asset identity on the work order.
- DEP-0059: MOD-042 is optional. Fallback: Record parts on the work order without reducing stock.
- DEP-0060: MOD-002 is optional. Fallback: Store the room restriction on the work order.

### 10. Standalone operation
Maintenance accepts a direct request. Asset and stock links are optional. DEP-0057 through DEP-0060.
Minimum master data: the records named in section 4. Required shared services: Site and location, audit, optional asset and stock.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Categories, priority, optional SLA policy reference. SLA calculation remains undefined. PX-LIM-006.

### 12. Business-specific policies
Completion without verification does not close a work order that requires verification. A room restriction stays until a separate release.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-027.md.

### 14. Rules and validation
Location belongs to the site. Rejection reason is required. Hold reason is required. Resolution is required on completion. Verification notes are required for rework. Parts quantity is greater than zero. Parts do not reduce stock when inventory is inactive. DEP-0059.
The client may validate. The server revalidates.

### 15. Statuses and transitions
submitted -> triaged or rejected -> converted. assigned -> in progress -> complete -> verified or rework -> closed.

### 16. Permissions
Primary permission used by this specification: `facility.work_order.assign`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open work orders, pending verification, pending parts. SLA due soon and SLA risk stay unavailable until the calculation is decided.

### 19. Failure and recovery
A failed verification leaves the work order complete and unverified. Stock is unchanged when inventory is absent.

### 20. Audit requirements
Triage decision, assignment, hold, completion, verification.

### 21. Acceptance criteria
Verification before completion is refused. Closure before required verification is refused. Verification does not release room 204.

### 22. Implementation limitations
SLA formula is not defined. Preventive maintenance remains future coverage.
Open decisions: PX-LIM-006, HRS-DEC-003
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-028 Asset management

Domain: R3D-05. Tranche: C. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-028-*.md.

### 1. Business purpose
Register an asset, record location and condition, link it to work, and retire it.

### 2. Target customers and industries
Facility and asset administrators. The original guide also requires technician scan.

### 3. Module boundaries
Owns the asset register, codes, meters, and history. Work orders may store an asset identity when this module is absent.

### 4. Owned data and operational records
Asset, meter reading, document reference. States: active, retired.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Asset administrator registers assets. Technician views with assets.asset.view.

### 6. Submodules and features
- SUB-0042 Asset register (research backlog)
  - FEAT-00052 [research backlog; Deferred]: Register assets for maintenance
    Operating rule: FEAT-00052 Register assets for maintenance. Actor authority: assets.asset.view plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> retired. Success: Minimum contract only: A new owning record is created in its initial state for: Register assets for maintenance. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00337 [research backlog; Deferred]: Record asset location and condition
    Operating rule: FEAT-00337 Record asset location and condition. Actor authority: assets.asset.view plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> retired. Success: Minimum contract only: A new owning record is created in its initial state for: Record asset location and condition. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00338 [research backlog; Deferred]: Link an asset to a work order
    Operating rule: FEAT-00338 Link an asset to a work order. Actor authority: assets.asset.view plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> retired. Success: Minimum contract only: The Asset management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00339 [research backlog; Deferred]: Retire an asset
    Operating rule: FEAT-00339 Retire an asset. Actor authority: assets.asset.view plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> retired. Success: Minimum contract only: The Asset management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0064: depends on MOD-050 (required). If absent: Block asset registration and record the missing business context.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
A work order may record an asset identity when the asset register is absent. DEP-0058.
Minimum master data: the records named in section 4. Required shared services: Business context, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: active -> retired.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Category, public scan code, meter.

### 12. Business-specific policies
A retired asset cannot receive a new work order. Scan resolves the public code inside the site context.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-028.md.

### 14. Rules and validation
Business context is required. DEP-0064. A scan that does not resolve is refused. Meter corrections retain the prior reading when a later rule requires monotonic meters.
The client may validate. The server revalidates.

### 15. Statuses and transitions
active -> retired.

### 16. Permissions
Primary permission used by this specification: `assets.asset.view`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Assets out of service. Available only when this module is active.

### 19. Failure and recovery
A failed scan creates no work-order change.

### 20. Audit requirements
Register, location, condition, retirement, scan.

### 21. Acceptance criteria
A retired asset is refused on a new work order. A scan outside the site is refused.

### 22. Implementation limitations
Catalog coverage is research backlog. Original PDF asset screens remain requirements and are specified as fields even though module implementation is deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.
