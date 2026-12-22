# SUB-0044 HR approvals and self-service

Status: Phase 4 submodule specification draft. Not implementation-ready.
Parent module: MOD-029 Human resource and employee management

## Feature inventory

- FEAT-00082 Send a team announcement (VERIFIED). FR-000020: The system shall allow an authorized HR user to send a team announcement to the intended audience.
- FEAT-00104 Configure an HR approval process (VERIFIED). FR-000028: The system shall allow an authorized administrator to configure an HR approval process.
- FEAT-00183 Automate an HR workflow (VERIFIED). FR-000039: The system shall allow an authorized administrator to automate a configured HR workflow.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000020 (VERIFIED): The system shall allow an authorized HR user to send a team announcement to the intended audience.
- FR-000028 (VERIFIED): The system shall allow an authorized administrator to configure an HR approval process.
- FR-000039 (VERIFIED): The system shall allow an authorized administrator to automate a configured HR workflow.

## User roles and actors

HR administrator configures approvals and announcements. Employee submits a self-service request. Approver accepts or rejects it.

## Required master data

HR approval process, announcement audience, and employee request.

## Preconditions and triggers

- Preconditions: HRM is active for the business. The employee belongs to that business.
- Trigger: An announcement is sent, an approval process is configured, or an employee submits a request.

## Inputs and outputs

- Inputs: Announcement text, audience, approval steps, and employee request.
- Outputs: Delivered announcement, approval decision, automated HR workflow instance, and audit entry.

## Processing rules

Send the announcement to the intended audience. Route a configured request through approval. Automate the HR workflow only for the configured process.

## Statuses and transitions

Request submitted, approved, rejected, or returned.

## Validation requirements

Audience must be inside the permitted business. An approver cannot approve their own restricted request where the business forbids it.

## Configuration requirements

Approval steps, self-service actions enabled for the business, and announcement audience rules.

## Permissions

Employees perform only enabled self-service actions. Approvers act only for the business they are granted.

## Approval and rejection rules

Approval and rejection record actor, time, and reason. Rejection returns the request to the employee.

## Notifications

Notify the audience of an announcement and the employee of an approval outcome.

## Business rules

HR approval does not grant access to another business.

- BR-00020 (VERIFIED): The system shall allow an authorized HR user to send a team announcement to the intended audience.
- BR-00028 (VERIFIED): The system shall allow an authorized administrator to configure an HR approval process.
- BR-00039 (VERIFIED): The system shall allow an authorized administrator to automate a configured HR workflow.

## Exceptions and error scenarios

Disabled self-service action, missing approver, and request from an offboarded employee.

## Audit requirements

Record announcements, configuration changes, and approval decisions.

## Reporting requirements

HR administrators can review request volumes and outcomes for the permitted business.

## Acceptance criteria

- AC-000020: An authorized actor can complete the behavior in FR-000020, and an unauthorized actor or wrong business context is refused. Given Send a team announcement is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000028: An authorized actor can complete the behavior in FR-000028, and an unauthorized actor or wrong business context is refused. Given Configure an HR approval process is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.
- AC-000039: An authorized actor can complete the behavior in FR-000039, and an unauthorized actor or wrong business context is refused. Given Automate an HR workflow is available in an activated business and the actor is authorized, when the actor performs that action, then the system records the permitted result. Given the actor lacks permission, the module is inactive, or the business context is wrong, when the same action is attempted, then the system refuses it and retains the refusal in the audit history.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
