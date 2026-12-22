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

- BR-00020 (confirmed_constraint): A team announcement is delivered only to the configured audience inside the permitted business.
- BR-00028 (configurable_policy): An HR request follows an approval process only when that process is configured for the business and the request type.
- BR-00039 (configurable_policy): An automated HR workflow runs only for the HR process the business configured. It does not run for an unconfigured request type.

## Exceptions and error scenarios

Disabled self-service action, missing approver, and request from an offboarded employee.

## Audit requirements

Record announcements, configuration changes, and approval decisions.

## Reporting requirements

HR administrators can review request volumes and outcomes for the permitted business.

## Acceptance criteria

- AC-000020: FR-000020 / FEAT-00082: Hotel-A employees in the audience receive it. This is a draft acceptance criterion, not an executed software test. Initial data and state: Audience 'Hotel-A employees' is configured. Configuration: HR active in Hotel-A. Actor and permission scope: HR administrator. Action or trigger: Send an announcement to that audience. Expected result: Hotel-A employees in the audience receive it. Expected state transition or data change: Announcement stored as sent. Alternative outcome: Administrator saves a draft and does not send. Failure and exception behavior: An audience outside Hotel-A is refused. Example values are illustrative.
- AC-000028: FR-000028 / FEAT-00104: Later profile-change requests use that process. This is a draft acceptance criterion, not an executed software test. Initial data and state: No approval process exists for request type 'profile change'. Configuration: HR active. Actor and permission scope: HR administrator. Action or trigger: Configure a one-step approval for that request type. Expected result: Later profile-change requests use that process. Expected state transition or data change: Approval process stored as active. Alternative outcome: Administrator disables the process. Failure and exception behavior: A request type with no process does not invent an approver. Example values are illustrative.
- AC-000039: FR-000039 / FEAT-00183: A workflow instance is created for that request. This is a draft acceptance criterion, not an executed software test. Initial data and state: HR process 'profile change' is configured to start a workflow. Configuration: HR active. Actor and permission scope: Employee submits the request. Action or trigger: The configured HR process starts. Expected result: A workflow instance is created for that request. Expected state transition or data change: Request submitted and workflow running. Alternative outcome: A request type with automation disabled stays in manual approval. Failure and exception behavior: Automation does not run for an unconfigured request type. Example values are illustrative.

## Unresolved decisions

Working assumptions in this draft are not approved architecture. MBD-001 through MBD-010 remain proposed. Research gaps stay open unless separately resolved through evidence.
