# SUB-0043 Employee records and organization membership

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-029 Human resource and employee management

## Feature inventory

- FEAT-00148 Configure location and workforce settings (VERIFIED). FR-000033: The system shall allow an authorized administrator to configure location and workforce settings for the business.
- FEAT-00224 Create and maintain an employee record (PROPOSED). FR-000072: The system shall allow an authorized administrator to create and maintain an employee record with the identity data required for workforce operations.
- FEAT-00225 Assign an employee to one or more businesses (PROPOSED). FR-000073: The system shall allow an employee to be assigned to one or more businesses inside the same tenant.
- FEAT-00226 Onboard and offboard an employee (PROPOSED). FR-000074: The system shall allow an authorized administrator to onboard an employee and later offboard that employee, ending active access while retaining the required history.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000033 (VERIFIED): The system shall allow an authorized administrator to configure location and workforce settings for the business.
- FR-000072 (PROPOSED): The system shall allow an authorized administrator to create and maintain an employee record with the identity data required for workforce operations.
- FR-000073 (PROPOSED): The system shall allow an employee to be assigned to one or more businesses inside the same tenant.
- FR-000074 (PROPOSED): The system shall allow an authorized administrator to onboard an employee and later offboard that employee, ending active access while retaining the required history.

## User roles and actors

HR administrator maintains employees. Employee views permitted self data. Attendance may use a minimum employee record when HRM is not purchased.

## Required master data

Employee, business membership, location, and workforce settings.

## Preconditions and triggers

- Preconditions: The business is active. The administrator is authorized. HRM is activated when the full employee record is maintained in HR.
- Trigger: An employee is created, imported, assigned to a business, onboarded, or offboarded.

## Inputs and outputs

- Inputs: Employee identity, business memberships, location, workforce settings, and onboarding or offboarding action.
- Outputs: Employee record, membership, onboarding or offboarding state, and audit entry.

## Processing rules

Create or update the employee. Allow membership in more than one business. Onboard the employee into active work. Offboard by ending active access and retaining history.

## Statuses and transitions

Employee draft, active, or offboarded. Membership active or ended.

## Validation requirements

Employee identity is required. A membership must name a business in the tenant. Offboarding cannot erase attendance history.

## Configuration requirements

Location and workforce settings, and which employee fields are mandatory for the business.

## Permissions

HR administrators maintain records. Employees see their own permitted fields. Other businesses cannot see the employee unless membership or a grant exists.

## Approval and rejection rules

Onboarding and offboarding may require HR approval when the business configures that control.

## Notifications

Notify the employee and the manager when onboarding or offboarding is completed.

## Business rules

- BR-00033 (configurable_policy): Location and workforce settings apply to the business that saved them. They do not require the business to purchase a separate scheduling product.
- BR-00072 (configurable_policy): The minimum employee fields required for workforce operations are configurable. The proposed minimum is recorded in the dependency analysis and is not an approved privacy design.
- BR-00073 (confirmed_constraint): Ending membership in one business does not end membership in another business of the same tenant.
- BR-00074 (confirmed_constraint): Offboarding ends active access for the affected membership and retains attendance, task, and audit history. FSEED-041 remains open for competitor evidence.

## Exceptions and error scenarios

Duplicate employee identity, membership in an unknown business, and offboarding without authority.

## Audit requirements

Record create, update, membership, onboarding, and offboarding.

## Reporting requirements

HR administrators can list employees and memberships for permitted businesses.

## Acceptance criteria

- AC-000033: FR-000033 / FEAT-00148: Hotel-A uses that location setting. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel-A has no workforce location setting. Configuration: HR active. Actor and permission scope: HR administrator. Action or trigger: Set the Hotel-A work location. Expected result: Hotel-A uses that location setting. Expected state transition or data change: Setting stored for Hotel-A. Alternative outcome: Administrator updates the location. Failure and exception behavior: Software-B settings are unchanged. Example values are illustrative.
- AC-000072: FR-000072 / FEAT-00224: The employee record is stored. This is a draft acceptance criterion, not an executed software test. Initial data and state: No employee record exists for E-100. Configuration: HRM active. Actor and permission scope: HR administrator. Action or trigger: Create E-100 with the configured required fields. Expected result: The employee record is stored. Expected state transition or data change: Employee created in draft or active state according to configuration. Alternative outcome: Administrator updates the name. Failure and exception behavior: Save is refused when a configured required field is missing. Example values are illustrative.
- AC-000073: FR-000073 / FEAT-00225: E-100 belongs to both businesses. This is a draft acceptance criterion, not an executed software test. Initial data and state: E-100 belongs to Hotel-A. Configuration: HRM active. Actor and permission scope: HR administrator. Action or trigger: Add membership in Software-B. Expected result: E-100 belongs to both businesses. Expected state transition or data change: Second membership active. Alternative outcome: Administrator ends the Software-B membership. Failure and exception behavior: Hotel-A membership remains after the Software-B membership ends. Example values are illustrative.
- AC-000074: FR-000074 / FEAT-00226: Active access ends. History remains. This is a draft acceptance criterion, not an executed software test. Initial data and state: E-100 is active in Hotel-A and has attendance history. Configuration: HRM active. Actor and permission scope: HR administrator. Action or trigger: Offboard E-100 from Hotel-A. Expected result: Active access ends. History remains. Expected state transition or data change: Active to offboarded. Alternative outcome: Administrator onboards a new employee first. Failure and exception behavior: Offboarding does not delete attendance history. Example values are illustrative.
- AC-000092: Concrete employee membership case: one employee in two businesses. This is a draft acceptance criterion, not an executed software test. Initial data and state: E-100 belongs only to Hotel-A. Configuration: HRM active. Actor and permission scope: HR administrator. Action or trigger: add Software-B membership, then end it. Expected result: Hotel-A membership remains. Expected state transition or data change: Software-B membership active, then ended. Alternative outcome: E-100 remains active in both businesses. Failure and exception behavior: membership in a business outside the tenant is refused. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
