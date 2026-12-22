# SUB-0050 Shift planning and publication

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-033 Workforce scheduling

## Feature inventory

- FEAT-00025 Create and publish shifts (VERIFIED). FR-000087: The system shall allow an authorized user to create and publish shifts.
- FEAT-00028 Generate a draft or recommended schedule (VERIFIED). FR-000090: The system shall allow an authorized user to generate a draft or recommended schedule.
- FEAT-00189 Generate a recommended weekly schedule (VERIFIED). FR-000109: The system shall allow an authorized user to generate a recommended weekly schedule.
- FEAT-00247 Configure a business-specific shift policy (PROPOSED). FR-000121: The system shall allow each business to configure its own shift policy.
- FEAT-00248 Assign an employee to a shift (PROPOSED). FR-000122: The system shall allow an authorized user to assign an eligible employee to a shift.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000087 (VERIFIED): The system shall allow an authorized user to create and publish shifts.
- FR-000090 (VERIFIED): The system shall allow an authorized user to generate a draft or recommended schedule.
- FR-000109 (VERIFIED): The system shall allow an authorized user to generate a recommended weekly schedule.
- FR-000121 (PROPOSED): The system shall allow each business to configure its own shift policy.
- FR-000122 (PROPOSED): The system shall allow an authorized user to assign an eligible employee to a shift.

## User roles and actors

Scheduler configures the business shift policy, creates shifts, publishes them, and assigns eligible employees. Employee views an assigned published shift.

## Required master data

Business shift policy, draft schedule, shift, and assignment.

## Preconditions and triggers

- Preconditions: Workforce scheduling is active for the business. Hotel PMS is not required.
- Trigger: Policy configuration, draft generation, publication, or assignment.

## Inputs and outputs

- Inputs: Business, shift policy, shift times, and eligible employee.
- Outputs: Draft or published shift and assignment.

## Processing rules

Apply the owning business shift policy. A recommended schedule stays a draft until publication. Assignment requires an eligible employee in that business.

## Statuses and transitions

Draft, published, assigned, or cancelled.

## Validation requirements

Shift times and business are required. An employee who is not eligible in the business cannot be assigned.

## Configuration requirements

Shift length, rest, and publication rules are business configuration. Hotel-A and Software-B may use different policies.

## Permissions

Scheduler manages shifts in the permitted business. Employee sees assigned shifts.

## Approval and rejection rules

Publication does not require a separate approval unless the business configures one. This draft does not invent that approval.

## Notifications

Notify assigned employees when a shift is published or assigned.

## Exceptions and error scenarios

Draft treated as published, ineligible employee, and wrong business.

## Audit requirements

Record policy, publication, and assignment changes.

## Reporting requirements

Schedule reports stay in the permitted business.

## Business rules

- BR-00092 (confirmed_constraint): A published shift belongs to one business and uses that business shift policy.
- BR-00095 (confirmed_constraint): A recommended schedule remains a draft until an authorized user publishes it.
- BR-00114 (confirmed_constraint): A recommended weekly schedule does not assign employees until it is published and assignment is confirmed.
- BR-00126 (configurable_policy): Shift length, rest, and publication rules are business configuration. One tenant may use different shift policies in different businesses.
- BR-00127 (confirmed_constraint): An employee may be assigned to a shift only in a business where that employee is eligible.

## Acceptance criteria

- AC-000097: FR-000087 / FEAT-00025: Scheduler publishes shift S-10 for Hotel-A. The published shift uses the Hotel-A shift policy. Software-B does not receive that shift. This is a draft acceptance criterion, not an executed software test. Initial data and state: Scheduler publishes shift S-10 for Hotel-A. The published shift uses the Hotel-A shift policy. Software-B does not receive that shift. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00025. Expected result: The system shall allow an authorized user to create and publish shifts. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000100: FR-000090 / FEAT-00028: Scheduler generates a draft schedule. The draft is not visible as published until an authorized user publishes it. This is a draft acceptance criterion, not an executed software test. Initial data and state: Scheduler generates a draft schedule. The draft is not visible as published until an authorized user publishes it. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00028. Expected result: The system shall allow an authorized user to generate a draft or recommended schedule. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000119: FR-000109 / FEAT-00189: Scheduler generates a recommended weekly schedule. Employees are not assigned until publication and assignment are confirmed. This is a draft acceptance criterion, not an executed software test. Initial data and state: Scheduler generates a recommended weekly schedule. Employees are not assigned until publication and assignment are confirmed. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00189. Expected result: The system shall allow an authorized user to generate a recommended weekly schedule. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000131: FR-000121 / FEAT-00247: Hotel-A sets a different shift policy from Software-B. Publishing a Hotel-A shift uses the Hotel-A policy only. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A sets a different shift policy from Software-B. Publishing a Hotel-A shift uses the Hotel-A policy only. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00247. Expected result: The system shall allow each business to configure its own shift policy. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000132: FR-000122 / FEAT-00248: Scheduler assigns E-100 to Hotel-A shift S-10. E-200, who is not eligible in Hotel-A, cannot be assigned. This is a draft acceptance criterion, not an executed software test. Initial data and state: Scheduler assigns E-100 to Hotel-A shift S-10. E-200, who is not eligible in Hotel-A, cannot be assigned. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00248. Expected result: The system shall allow an authorized user to assign an eligible employee to a shift. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Scheduling can operate without Hotel PMS. Different businesses in one tenant may use different shift policies.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
