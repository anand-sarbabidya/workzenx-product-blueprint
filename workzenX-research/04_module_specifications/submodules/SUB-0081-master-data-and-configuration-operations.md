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

- BR-00001 (configurable_policy): A screen or property control applies only to the business that owns it. Changing that control does not alter another business.
- BR-00018 (confirmed_constraint): Recalculation runs only after an authorized configuration change. A failed recalculation does not silently replace the previous operational result.
- BR-00067 (confirmed_constraint): A module cannot be activated for a business unless the customer entitlement for that module is recorded. Entitlement is not a price.
- BR-00068 (confirmed_constraint): After a module is deactivated for a business, new operations of that module are refused in that business and historical records remain available to authorized reviewers.
- BR-00080 (unresolved_decision): Master data classified as business-specific is not visible to another business without a share. The default classification remains unresolved under MBD-005.

## Exceptions and error scenarios

Activation without entitlement, operation against a deactivated module, and unauthorized classification change.

## Audit requirements

Record entitlement, activation, deactivation, and master-data classification changes.

## Reporting requirements

Administrators can list entitled and activated modules by business.

## Acceptance criteria

- AC-000001: FR-000001 / FEAT-00012: Hotel-A uses the new control. Software-B is unchanged. This is a draft acceptance criterion, not an executed software test. Initial data and state: Business Hotel-A has screen control 'task list columns' set to the default. Business Software-B has its own setting. Configuration: Hotel-A task module active. Actor and permission scope: Business administrator of Hotel-A. Action or trigger: Change the Hotel-A column control. Expected result: Hotel-A uses the new control. Software-B is unchanged. Expected state transition or data change: Control record for Hotel-A changes from default to the new value. Alternative outcome: Administrator cancels and the control stays at the default. Failure and exception behavior: A Software-B administrator cannot change the Hotel-A control. Example values are illustrative.
- AC-000018: FR-000018 / FEAT-00077: Synchronized data is recalculated. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A changes a synchronized operational setting. Configuration: Recalculation required by that setting. Actor and permission scope: Business administrator. Action or trigger: Save the configuration change. Expected result: Synchronized data is recalculated. Expected state transition or data change: Previous result remains until recalculation succeeds. Alternative outcome: Administrator reverses the setting and recalculates again. Failure and exception behavior: A failed recalculation leaves the previous result in place and records the failure. Example values are illustrative.
- AC-000067: FR-000067 / FEAT-00219: Attendance may later be activated. This is a draft acceptance criterion, not an executed software test. Initial data and state: Customer entitlement for attendance is not recorded. Configuration: Entitlement administration permitted. Actor and permission scope: Tenant administrator. Action or trigger: Record attendance entitlement. Expected result: Attendance may later be activated. Expected state transition or data change: Entitlement recorded. Alternative outcome: Administrator records entitlement without activating any business. Failure and exception behavior: Activation before entitlement is refused. Example values are illustrative.
- AC-000068: FR-000068 / FEAT-00220: New Hotel-A clock events are refused. History remains reviewable. This is a draft acceptance criterion, not an executed software test. Initial data and state: Attendance is active in Hotel-A and not active in Software-B. Configuration: Attendance entitlement recorded. Actor and permission scope: Business administrator of Hotel-A. Action or trigger: Deactivate attendance in Hotel-A. Expected result: New Hotel-A clock events are refused. History remains reviewable. Expected state transition or data change: Active to deactivated. Alternative outcome: Administrator reactivates attendance. Failure and exception behavior: Software-B is unchanged because attendance was never active there. Example values are illustrative.
- AC-000080: FR-000080 / FEAT-00232: Software-B cannot see E-100. This is a draft acceptance criterion, not an executed software test. Initial data and state: Employee record E-100 is unclassified. Configuration: MBD-005 unresolved. Actor and permission scope: Tenant administrator. Action or trigger: Classify E-100 as business-specific to Hotel-A. Expected result: Software-B cannot see E-100. Expected state transition or data change: Classification stored. Alternative outcome: Administrator records a share if a later decision allows sharing. Failure and exception behavior: The default classification is not treated as approved. Example values are illustrative.
- AC-000087: Common authorization scenario: a deactivated module refuses new operations. This is a draft acceptance criterion, not an executed software test. Initial data and state: attendance is deactivated for Hotel-A and historical clock events exist. Configuration: attendance entitlement remains recorded. Actor and permission scope: employee E-100 belongs to Hotel-A. Action or trigger: clock in. Expected result: refusal. Expected state transition or data change: no new clock event. Alternative outcome: an authorized reviewer can still open historical records. Failure and exception behavior: the refusal is audited. Example values are illustrative.
- AC-000090: Concrete tenant activation case: activate attendance for one business only. This is a draft acceptance criterion, not an executed software test. Initial data and state: tenant T-1 contains Hotel-A and Software-B. Attendance entitlement is recorded. Attendance is inactive in both businesses. Configuration: business-level activation. Actor and permission scope: tenant administrator. Action or trigger: activate attendance for Hotel-A. Expected result: Hotel-A can record attendance and Software-B cannot. Expected state transition or data change: Hotel-A attendance inactive to active. Alternative outcome: later deactivation refuses new Hotel-A clocks and keeps history. Failure and exception behavior: activation without entitlement is refused. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
