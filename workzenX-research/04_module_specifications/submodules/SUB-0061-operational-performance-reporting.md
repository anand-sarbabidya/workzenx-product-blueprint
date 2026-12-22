# SUB-0061 Operational performance reporting

Status: tranche_5 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-040 Business intelligence

## Feature inventory

- FEAT-00015 Run operational reports (PARTIALLY VERIFIED). FR-000300: The system shall run an operational report for an authorized business.
- FEAT-00372 Define a business-scoped report (PROPOSED). FR-000332: The system shall allow an authorized user to define a report for a business.
- FEAT-00373 Schedule report delivery (PROPOSED). FR-000333: The system shall schedule delivery of an active report to permitted recipients.
- FEAT-00374 Restrict report visibility (PROPOSED). FR-000334: The system shall restrict report results to businesses the actor is authorized to see.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000300 (PARTIALLY VERIFIED): The system shall run an operational report for an authorized business.
- FR-000332 (PROPOSED): The system shall allow an authorized user to define a report for a business.
- FR-000333 (PROPOSED): The system shall schedule delivery of an active report to permitted recipients.
- FR-000334 (PROPOSED): The system shall restrict report results to businesses the actor is authorized to see.

## Actors and responsibilities

Analyst runs a report. Report owner defines a business-scoped report. Scheduler delivers a configured report to permitted recipients.

## Master data requirements

Business, report definition, filter, schedule, and permitted recipient.

## Preconditions and triggers

Business intelligence is active and the source module is active. Trigger is report run, definition save, or scheduled delivery.

## Inputs and outputs

Inputs are definition, business, period, and filters. Outputs are report result and delivery record.

## Business processing logic

Run the report only for businesses the analyst may see. A saved definition does not grant access by itself. Scheduled delivery sends only to permitted recipients.

## Validation requirements

Business and definition are required. A report that includes another business is refused unless consolidated access is later approved.

## Configuration options

Schedule timing and recipient lists are business configuration.

## Statuses and state transitions

Definition draft or active. Run completed or failed. Delivery sent or failed.

## Approval and rejection mechanisms

Publishing a shared definition may require report-owner authority.

## Permissions and data visibility

Analysts see results only for authorized businesses. Recipients see only delivered reports they are permitted to receive.

## Notifications and escalations

Notify the owner when a scheduled delivery fails.

## Exception handling

Inactive source module, missing permission, and cross-business filter without approved consolidated access are refused.

## Audit requirements

Record definition change, run, and delivery result.

## Reporting requirements

The report itself is the reporting output. Run history is reported for the permitted business.

## Business rules

- BR-00305 (confirmed_constraint): An operational report returns records only for businesses the actor may see. Running a report does not change the source records.
- BR-00337 (confirmed_constraint): A report definition belongs to one business unless a later consolidated-reporting decision allows a tenant definition.
- BR-00338 (configurable_policy): Scheduled delivery uses the same business visibility as an interactive run. A failed delivery is recorded.
- BR-00339 (unresolved_decision): Consolidated reporting access remains unresolved under MBD-008. This draft refuses cross-business results unless a later decision grants that access.

## Acceptance criteria

- AC-000310: FR-000300 / FEAT-00015: Analyst runs Harbor occupancy report RPT-10. The result contains Harbor records only. A Quay analyst cannot run the Harbor report. This is a draft acceptance criterion, not an executed software test.
- AC-000342: FR-000332 / FEAT-00372: Owner saves Harbor definition RPT-10 for open work orders. The definition is stored for Harbor. MBD-008 remains unresolved for tenant-wide definitions. This is a draft acceptance criterion, not an executed software test.
- AC-000343: FR-000333 / FEAT-00373: Owner schedules RPT-10 for Harbor recipients. Delivery is recorded. A recipient without Harbor access is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000344: FR-000334 / FEAT-00374: Analyst authorized only for Harbor requests a Harbor and Quay report. The request is refused. Business-level Harbor reporting still succeeds. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Reporting can operate for a non-hotel business without Hotel PMS when that business has an active source module.

## Unresolved decisions

MBD-008 remains unresolved. This draft does not grant tenant-wide consolidated access.
