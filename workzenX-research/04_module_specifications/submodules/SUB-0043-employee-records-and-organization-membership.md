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

Purchase of HRM is not required for attendance to keep a minimum employee record. FSEED-041 remains open for competitor evidence; onboarding is specified here as stakeholder-requested.

- BR-00033 (VERIFIED): The system shall allow an authorized administrator to configure location and workforce settings for the business.
- BR-00072 (PROPOSED): The system shall allow an authorized administrator to create and maintain an employee record with the identity data required for workforce operations.
- BR-00073 (PROPOSED): The system shall allow an employee to be assigned to one or more businesses inside the same tenant.
- BR-00074 (PROPOSED): The system shall allow an authorized administrator to onboard an employee and later offboard that employee, ending active access while retaining the required history.

## Exceptions and error scenarios

Duplicate employee identity, membership in an unknown business, and offboarding without authority.

## Audit requirements

Record create, update, membership, onboarding, and offboarding.

## Reporting requirements

HR administrators can list employees and memberships for permitted businesses.

## Acceptance criteria

- AC-000033: An authorized actor can complete the behavior in FR-000033, and an unauthorized actor or wrong business context is refused. Given Configure location and workforce settings is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000072: An authorized actor can complete the behavior in FR-000072, and an unauthorized actor or wrong business context is refused. Given Create and maintain an employee record is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000073: An authorized actor can complete the behavior in FR-000073, and an unauthorized actor or wrong business context is refused. Given Assign an employee to one or more businesses is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000074: An authorized actor can complete the behavior in FR-000074, and an unauthorized actor or wrong business context is refused. Given Onboard and offboard an employee is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
