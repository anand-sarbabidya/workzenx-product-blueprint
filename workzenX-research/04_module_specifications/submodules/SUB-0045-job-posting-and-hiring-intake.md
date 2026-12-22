# SUB-0045 Job posting and hiring intake

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-030 Recruitment

## Feature inventory

- FEAT-00083 Post a job and collect hiring intake (VERIFIED). FR-000101: The system shall allow an authorized user to post a job and collect hiring intake.
- FEAT-00241 Record a candidate application (PROPOSED). FR-000115: The system shall allow a candidate application to be recorded against a posted job.
- FEAT-00242 Move an application through hiring statuses (PROPOSED). FR-000116: The system shall allow an authorized user to move an application through configured hiring statuses.
- FEAT-00243 Record an interview outcome (PROPOSED). FR-000117: The system shall allow an authorized user to record an interview outcome.
- FEAT-00244 Record a hiring decision (PROPOSED). FR-000118: The system shall allow an authorized user to record a hiring decision.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000101 (VERIFIED): The system shall allow an authorized user to post a job and collect hiring intake.
- FR-000115 (PROPOSED): The system shall allow a candidate application to be recorded against a posted job.
- FR-000116 (PROPOSED): The system shall allow an authorized user to move an application through configured hiring statuses.
- FR-000117 (PROPOSED): The system shall allow an authorized user to record an interview outcome.
- FR-000118 (PROPOSED): The system shall allow an authorized user to record a hiring decision.

## User roles and actors

Recruiter posts a job, records applications, moves hiring statuses, and records interview outcomes. Hiring manager records the hiring decision.

## Required master data

Business, job, intake form, application, interview outcome, and hiring decision.

## Preconditions and triggers

- Preconditions: Recruitment is active for the business. The organization may be hospitality or non-hospitality. A hotel property is not required.
- Trigger: Job posting, application recording, status change, interview outcome, or hiring decision.

## Inputs and outputs

- Inputs: Business, job details, candidate identity, intake answers, status, interview outcome, and hire or no-hire decision.
- Outputs: Stored job, application, status, interview outcome, or hiring decision.

## Processing rules

Keep the job and application in one business. Move statuses using the business configuration. An interview outcome does not itself hire the candidate.

## Statuses and transitions

Job posted. Application statuses are business configuration. Decision hired or not hired.

## Validation requirements

An application must name a job in the same business. A hiring decision must name one application.

## Configuration requirements

Hiring statuses and intake fields are business configuration. No statutory hiring sequence is fixed by this draft.

## Permissions

Recruiter manages jobs and applications. Hiring manager records the hiring decision. Candidates are not business employees until a later employee record exists.

## Approval and rejection rules

The hiring decision is the decision step. Jurisdiction hiring approval rules remain unresolved and are not invented.

## Notifications

Notify the recruiter when an application is recorded. Notify the hiring manager when a decision is requested.

## Exceptions and error scenarios

Job in another business, missing application, and unauthorized decision.

## Audit requirements

Record posting, application, status, interview, and decision changes.

## Reporting requirements

Hiring reports stay inside the permitted business.

## Business rules

- BR-00106 (confirmed_constraint): A job posting belongs to one business and may be used by a non-hospitality organization.
- BR-00120 (confirmed_constraint): An application is recorded against one job in one business.
- BR-00121 (configurable_policy): Hiring statuses are business configuration. No statutory hiring sequence is invented by this draft.
- BR-00122 (confirmed_constraint): An interview outcome is recorded against one application and does not itself hire the candidate.
- BR-00123 (unresolved_decision): A hiring decision records hire or no-hire. Jurisdiction hiring rules remain unresolved under GAP-0022.

## Acceptance criteria

- AC-000111: FR-000101 / FEAT-00083: A software company posts job J-10 and records an intake form. The job belongs to that business and does not require a hotel property. This is a draft acceptance criterion, not an executed software test. Initial data and state: A software company posts job J-10 and records an intake form. The job belongs to that business and does not require a hotel property. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00083. Expected result: The system shall allow an authorized user to post a job and collect hiring intake. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000125: FR-000115 / FEAT-00241: Candidate C-10 applies to J-10. The application is stored against J-10. An application cannot be stored against a job in another business. This is a draft acceptance criterion, not an executed software test. Initial data and state: Candidate C-10 applies to J-10. The application is stored against J-10. An application cannot be stored against a job in another business. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00241. Expected result: The system shall allow a candidate application to be recorded against a posted job. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000126: FR-000116 / FEAT-00242: Recruiter moves C-10 from Applied to Interview. The status change is stored. No statutory hiring sequence is imposed by this draft. This is a draft acceptance criterion, not an executed software test. Initial data and state: Recruiter moves C-10 from Applied to Interview. The status change is stored. No statutory hiring sequence is imposed by this draft. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00242. Expected result: The system shall allow an authorized user to move an application through configured hiring statuses. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000127: FR-000117 / FEAT-00243: Recruiter records interview outcome Hold for C-10. The application is not hired by that outcome alone. This is a draft acceptance criterion, not an executed software test. Initial data and state: Recruiter records interview outcome Hold for C-10. The application is not hired by that outcome alone. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00243. Expected result: The system shall allow an authorized user to record an interview outcome. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000128: FR-000118 / FEAT-00244: Hiring manager records Hire for C-10. The decision is stored. Jurisdiction hiring rules remain unresolved and are not applied as invented rules. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hiring manager records Hire for C-10. The decision is stored. Jurisdiction hiring rules remain unresolved and are not applied as invented rules. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00244. Expected result: The system shall allow an authorized user to record a hiring decision. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Recruitment can operate for a non-hospitality organization without Hotel PMS. Employee creation after hire may use HRM or a minimum employee record.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
