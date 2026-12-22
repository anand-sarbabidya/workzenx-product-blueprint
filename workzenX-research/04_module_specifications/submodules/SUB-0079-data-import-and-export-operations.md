# SUB-0079 Data import and export operations

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-055 Data import and export

## Feature inventory

- FEAT-00073 Create and schedule a data export (VERIFIED). FR-000098: The system shall allow an authorized user to create a data export.
- FEAT-00178 Schedule a data export (VERIFIED). FR-000108: The system shall allow an authorized user to schedule a data export.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000098 (VERIFIED): The system shall allow an authorized user to create a data export.
- FR-000108 (VERIFIED): The system shall allow an authorized user to schedule a data export.

## User roles and actors

Administrator selects one business, imports rows, reviews rejected rows, and exports permitted records. A schedule may repeat an export while it remains active.

## Required master data

Business, import file, row result, export request, and schedule.

## Preconditions and triggers

- Preconditions: The administrator is authorized for the selected business.
- Trigger: Import, export, or scheduled export.

## Inputs and outputs

- Inputs: Business, rows, and export selection.
- Outputs: Accepted rows, rejected-row report, or export file.

## Processing rules

Validate each row against the target business. Reject invalid rows. Export only permitted records.

## Statuses and transitions

Import accepted or rejected by row. Export requested, scheduled, completed, or stopped.

## Validation requirements

A row without the required business membership is rejected. An export cannot include another business.

## Configuration requirements

Required import columns depend on the target record. Schedule timing is configuration. Example schedules are illustrative.

## Permissions

Administrator imports and exports only the permitted business.

## Approval and rejection rules

Import and export have no approval step unless the target module requires one for the resulting record.

## Notifications

Notify the administrator when an import finishes or a scheduled export stops.

## Exceptions and error scenarios

Invalid row, inactive schedule, and unauthorized business.

## Audit requirements

Record import results, rejected rows, and exports.

## Reporting requirements

Rejected-row reports stay in the selected business.

## Business rules

- BR-00103 (confirmed_constraint): An export contains only records from the permitted business scope.
- BR-00113 (configurable_policy): A scheduled export runs only while the schedule is active and the requester remains authorized.

## Acceptance criteria

- AC-000108: FR-000098 / FEAT-00073: Administrator exports Hotel-A leave records. The export excludes Software-B records. This is a draft acceptance criterion, not an executed software test. Initial data and state: Administrator exports Hotel-A leave records. The export excludes Software-B records. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00073. Expected result: The system shall allow an authorized user to create a data export. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000118: FR-000108 / FEAT-00178: Administrator schedules a weekly export. Illustrative schedule only. The export stops if the schedule is deactivated. This is a draft acceptance criterion, not an executed software test. Initial data and state: Administrator schedules a weekly export. Illustrative schedule only. The export stops if the schedule is deactivated. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00178. Expected result: The system shall allow an authorized user to schedule a data export. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Standalone modules may use import when HRM or another source module is absent.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
