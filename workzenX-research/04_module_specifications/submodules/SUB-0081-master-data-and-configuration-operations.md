# SUB-0081 Master data and configuration operations

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-057 Master data and configuration

## Feature inventory

- FEAT-00012 Configure screens and property controls (VERIFIED). FR-000001: The system shall allow an authorized administrator to configure screens and property controls for the business that owns those controls.
- FEAT-00077 Recalculate synchronized operational data (VERIFIED). FR-000018: The system shall recalculate synchronized operational data when an authorized configuration change requires recalculation.
- FEAT-00219 Record customer module entitlement (PROPOSED). FR-000067: The system shall record which modules the customer is entitled to use. Entitlement is not commercial pricing approval.
- FEAT-00220 Activate or deactivate a module for a business (PROPOSED). FR-000068: The system shall allow an entitled module to be activated or deactivated for one business, and deactivation shall refuse that module's operations in that business.
- FEAT-00232 Classify master data as tenant-shared or business-specific (PROPOSED). FR-000080: The system shall allow master data to be classified as tenant-shared or business-specific. The default classification remains an unresolved stakeholder decision.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000001 (VERIFIED): The system shall allow an authorized administrator to configure screens and property controls for the business that owns those controls.
- FR-000018 (VERIFIED): The system shall recalculate synchronized operational data when an authorized configuration change requires recalculation.
- FR-000067 (PROPOSED): The system shall record which modules the customer is entitled to use. Entitlement is not commercial pricing approval.
- FR-000068 (PROPOSED): The system shall allow an entitled module to be activated or deactivated for one business, and deactivation shall refuse that module's operations in that business.
- FR-000080 (PROPOSED): The system shall allow master data to be classified as tenant-shared or business-specific. The default classification remains an unresolved stakeholder decision.

## User roles and actors

Tenant administrator records entitlement and master-data classification. Business administrator activates or deactivates an entitled module for one business.

## Required master data

Entitlement, business activation, screen controls, and master-data classification.

## Preconditions and triggers

- Preconditions: The tenant exists. The module is in the approved functional baseline. Commercial packaging is not assumed.
- Trigger: Entitlement is recorded, a business activates a module, a module is deactivated, or master-data scope is classified.

## Inputs and outputs

- Inputs: Module, business, entitlement state, activation state, and shared or business-specific classification.
- Outputs: Entitlement record, activation record, refused operation after deactivation, and audit entry.

## Processing rules

Record entitlement separately from activation. Activate one business without activating every business. After deactivation, refuse new operations and keep history. Classify master data without treating the classification as approved architecture.

## Statuses and transitions

Entitlement recorded or absent. Module inactive, active, or deactivated for the business.

## Validation requirements

A module cannot be activated without entitlement. Deactivation requires an authorized administrator. Attendance activation does not require Hotel PMS, payroll, or tasks.

## Configuration requirements

Per-business activation, screen controls, and the unresolved default for shared versus business-specific master data.

## Permissions

Only authorized administrators change entitlement or activation.

## Approval and rejection rules

Deactivation that removes employee access should be confirmed by the administrator. A second approver is optional and unresolved.

## Notifications

Notify business administrators when a module is activated or deactivated.

## Business rules

Deactivation restricts access. Historical records remain available to authorized reviewers. Entitlement is not a price.

- BR-00001 (VERIFIED): The system shall allow an authorized administrator to configure screens and property controls for the business that owns those controls.
- BR-00018 (VERIFIED): The system shall recalculate synchronized operational data when an authorized configuration change requires recalculation.
- BR-00067 (PROPOSED): The system shall record which modules the customer is entitled to use. Entitlement is not commercial pricing approval.
- BR-00068 (PROPOSED): The system shall allow an entitled module to be activated or deactivated for one business, and deactivation shall refuse that module's operations in that business.
- BR-00080 (PROPOSED): The system shall allow master data to be classified as tenant-shared or business-specific. The default classification remains an unresolved stakeholder decision.

## Exceptions and error scenarios

Activation without entitlement, operation against a deactivated module, and unauthorized classification change.

## Audit requirements

Record entitlement, activation, deactivation, and master-data classification changes.

## Reporting requirements

Administrators can list entitled and activated modules by business.

## Acceptance criteria

- AC-000001: An authorized actor can complete the behavior in FR-000001, and an unauthorized actor or wrong business context is refused. Given Configure screens and property controls is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000018: An authorized actor can complete the behavior in FR-000018, and an unauthorized actor or wrong business context is refused. Given Recalculate synchronized operational data is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000067: An authorized actor can complete the behavior in FR-000067, and an unauthorized actor or wrong business context is refused. Given Record customer module entitlement is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000068: An authorized actor can complete the behavior in FR-000068, and an unauthorized actor or wrong business context is refused. Given Activate or deactivate a module for a business is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000080: An authorized actor can complete the behavior in FR-000080, and an unauthorized actor or wrong business context is refused. Given Classify master data as tenant-shared or business-specific is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
