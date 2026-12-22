# SUB-0034 Projects and workspaces

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-024 Project management

## Feature inventory

- FEAT-00032 View work in list, board, and timeline forms (VERIFIED). FR-000092: The system shall show project work in list, board, and timeline forms.
- FEAT-00084 Create project documents and dashboards (VERIFIED). FR-000102: The system shall allow an authorized user to create project documents and dashboards.
- FEAT-00102 Create a project workspace (VERIFIED). FR-000105: The system shall allow an authorized user to create a project workspace in one business.
- FEAT-00175 Create a project dashboard (VERIFIED). FR-000107: The system shall allow an authorized user to create a project dashboard.
- FEAT-00238 Create and update a project (PROPOSED). FR-000112: The system shall allow an authorized user to create and update a project in one business.
- FEAT-00239 Assign project members (PROPOSED). FR-000113: The system shall allow an authorized user to assign project members from the owning business.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000092 (VERIFIED): The system shall show project work in list, board, and timeline forms.
- FR-000102 (VERIFIED): The system shall allow an authorized user to create project documents and dashboards.
- FR-000105 (VERIFIED): The system shall allow an authorized user to create a project workspace in one business.
- FR-000107 (VERIFIED): The system shall allow an authorized user to create a project dashboard.
- FR-000112 (PROPOSED): The system shall allow an authorized user to create and update a project in one business.
- FR-000113 (PROPOSED): The system shall allow an authorized user to assign project members from the owning business.

## User roles and actors

Project manager creates and updates the project and assigns members. Project member views list, board, or timeline and opens project documents and dashboards.

## Required master data

Business, project, project members, project documents, and dashboard definition.

## Preconditions and triggers

- Preconditions: Project management is entitled and activated for the business. Hotel PMS is not required. The actor holds project permission in that business.
- Trigger: The project manager creates a project or a member opens a project view.

## Inputs and outputs

- Inputs: Business, project name, members from the owning business, view choice, and document or dashboard content.
- Outputs: Stored project, membership, view result, document, or dashboard limited to the owning business.

## Processing rules

Confirm the business. Store the project in that business. Show only permitted work. Hotel PMS records are not required.

## Statuses and transitions

Project open, then closed. A closed project is reopened only by an authorized reopen.

## Validation requirements

Project name and business are required. A member must belong to the project business unless a cross-business grant exists. An ordinary update cannot move the project to another business.

## Configuration requirements

Available views and dashboard content are business configuration. No single view is mandatory for every business.

## Permissions

Project manager manages projects in the permitted business. A member sees only projects they are permitted to see.

## Approval and rejection rules

Project creation does not require an approval step unless the business later configures one. This draft does not invent that approval.

## Notifications

Notify an added member. A notification failure does not remove the membership.

## Exceptions and error scenarios

Inactive module, wrong business, ineligible member, and an attempt to move the project.

## Audit requirements

Record create, update, membership, document, and dashboard changes with actor, time, and business.

## Reporting requirements

Project dashboards stay inside the permitted business unless a consolidated grant exists.

## Business rules

- BR-00097 (configurable_policy): A project view shows only work in the project business that the viewer is permitted to see.
- BR-00107 (confirmed_constraint): A project document belongs to one project and one business.
- BR-00110 (confirmed_constraint): A project workspace belongs to exactly one business. Hotel PMS is not required to create it.
- BR-00112 (confirmed_constraint): A project dashboard reads only projects the viewer is permitted to see.
- BR-00117 (confirmed_constraint): A project cannot be moved to another business by an ordinary update.
- BR-00118 (confirmed_constraint): A project member must belong to the project business unless an explicit cross-business grant exists.

## Acceptance criteria

- AC-000102: FR-000092 / FEAT-00032: Project P-10 in Hotel-A has three work items. A Software-B user opens the Hotel-A board and is refused. The Hotel-A project manager switches from list to board and sees only Hotel-A work. This is a draft acceptance criterion, not an executed software test. Initial data and state: Project P-10 in Hotel-A has three work items. A Software-B user opens the Hotel-A board and is refused. The Hotel-A project manager switches from list to board and sees only Hotel-A work. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00032. Expected result: The system shall show project work in list, board, and timeline forms. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000112: FR-000102 / FEAT-00084: Project manager creates document 'Opening checklist' on project P-10. The document is stored on P-10. A user outside Hotel-A cannot open it. This is a draft acceptance criterion, not an executed software test. Initial data and state: Project manager creates document 'Opening checklist' on project P-10. The document is stored on P-10. A user outside Hotel-A cannot open it. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00084. Expected result: The system shall allow an authorized user to create project documents and dashboards. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000115: FR-000105 / FEAT-00102: Hotel PMS is not entitled. Project manager creates workspace P-10 in Hotel-A. The workspace exists without a hotel stay record. This is a draft acceptance criterion, not an executed software test. Initial data and state: Hotel PMS is not entitled. Project manager creates workspace P-10 in Hotel-A. The workspace exists without a hotel stay record. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00102. Expected result: The system shall allow an authorized user to create a project workspace in one business. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000117: FR-000107 / FEAT-00175: Project manager creates a dashboard for P-10. The dashboard shows P-10 only. A Software-B manager cannot open it. This is a draft acceptance criterion, not an executed software test. Initial data and state: Project manager creates a dashboard for P-10. The dashboard shows P-10 only. A Software-B manager cannot open it. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00175. Expected result: The system shall allow an authorized user to create a project dashboard. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000122: FR-000112 / FEAT-00238: Project manager creates project P-10 and updates its name. The project remains in Hotel-A. An update cannot move it to Software-B. This is a draft acceptance criterion, not an executed software test. Initial data and state: Project manager creates project P-10 and updates its name. The project remains in Hotel-A. An update cannot move it to Software-B. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00238. Expected result: The system shall allow an authorized user to create and update a project in one business. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000123: FR-000113 / FEAT-00239: E-100 belongs to Hotel-A and is added to P-10. E-200 belongs only to Software-B and cannot be added without a cross-business grant. This is a draft acceptance criterion, not an executed software test. Initial data and state: E-100 belongs to Hotel-A and is added to P-10. E-200 belongs only to Software-B and cannot be added without a cross-business grant. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00239. Expected result: The system shall allow an authorized user to assign project members from the owning business. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

A project can be created when Hotel PMS is not entitled. A minimum work record can be held by the project when task management is not purchased.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
