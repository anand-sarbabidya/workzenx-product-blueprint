# SUB-0012 Cleaning assignment and status

Status: Tranche 3 specification draft. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-006 Housekeeping management

## Feature inventory

- FEAT-00009 Generate and assign housekeeping tasks (PARTIALLY VERIFIED). FR-000133: The system shall generate and assign housekeeping tasks for rooms that require cleaning.
- FEAT-00017 Assign cleaning jobs and show the housekeeping timeline (VERIFIED). FR-000136: The system shall allow an authorized user to assign cleaning jobs and view the housekeeping timeline.
- FEAT-00020 Synchronize housekeeping with the property system (VERIFIED). FR-000138: The system shall synchronize housekeeping status with the property system when that integration is active.
- FEAT-00046 Predict or record cleaning duration (VERIFIED). FR-000148: The system shall record or estimate cleaning duration for a housekeeping task.
- FEAT-00047 View housekeeping work above one property (VERIFIED). FR-000149: The system shall allow an authorized user to view housekeeping work above one property.
- FEAT-00095 Configure housekeeping status codes and cleaning schedules (PARTIALLY VERIFIED). FR-000167: The system shall allow an authorized user to configure housekeeping status codes and cleaning schedules.
- FEAT-00180 Use the housekeeping board (VERIFIED). FR-000182: The system shall allow an authorized user to use the housekeeping board.
- FEAT-00181 Track housekeeping attendant progress (VERIFIED). FR-000183: The system shall track housekeeping attendant progress.
- FEAT-00314 Maintain housekeeping personnel assignments (PROPOSED). FR-000251: The system shall maintain housekeeping personnel eligible for assignment at a property.
- FEAT-00315 Assign cleaning manually or automatically (PROPOSED). FR-000252: The system shall allow cleaning tasks to be assigned manually or automatically.
- FEAT-00316 Set cleaning priority (PROPOSED). FR-000253: The system shall allow an authorized user to set cleaning priority.
- FEAT-00317 Release a room after cleaning (PROPOSED). FR-000254: The system shall release a room after cleaning and any required inspection.
- FEAT-00318 Report housekeeping productivity (PROPOSED). FR-000255: The system shall report housekeeping productivity for the property.

Verified, partially verified, and proposed features remain distinguishable. Missing competitor evidence is not treated as a reason to exclude sponsor-requested behavior.

## Functional requirements

- FR-000133 (PARTIALLY VERIFIED): The system shall generate and assign housekeeping tasks for rooms that require cleaning.
- FR-000136 (VERIFIED): The system shall allow an authorized user to assign cleaning jobs and view the housekeeping timeline.
- FR-000138 (VERIFIED): The system shall synchronize housekeeping status with the property system when that integration is active.
- FR-000148 (VERIFIED): The system shall record or estimate cleaning duration for a housekeeping task.
- FR-000149 (VERIFIED): The system shall allow an authorized user to view housekeeping work above one property.
- FR-000167 (PARTIALLY VERIFIED): The system shall allow an authorized user to configure housekeeping status codes and cleaning schedules.
- FR-000182 (VERIFIED): The system shall allow an authorized user to use the housekeeping board.
- FR-000183 (VERIFIED): The system shall track housekeeping attendant progress.
- FR-000251 (PROPOSED): The system shall maintain housekeeping personnel eligible for assignment at a property.
- FR-000252 (PROPOSED): The system shall allow cleaning tasks to be assigned manually or automatically.
- FR-000253 (PROPOSED): The system shall allow an authorized user to set cleaning priority.
- FR-000254 (PROPOSED): The system shall release a room after cleaning and any required inspection.
- FR-000255 (PROPOSED): The system shall report housekeeping productivity for the property.

## Operational behavior

Housekeeping supervisor maintains attendants, generates and assigns cleaning, sets priority, tracks the board and progress, releases rooms, and reports productivity. Standalone housekeeping uses minimum room and person records.

## Required master data

Property, business date where the module uses it, and the stay, room, folio, housekeeping, or request records named by the features. Minimum person records are used when HRM is not purchased.

## Permissions and approvals

Property roles see only authorized properties. Approval is required for refund approval where configured, night-audit exception, and charge adjustment. Other actions do not gain an approval step unless the property later configures one.

## Business rules

- BR-00138 (configurable_policy): A cleaning task is generated from the room condition and the property cleaning schedule. Generation rules are configuration.
- BR-00141 (confirmed_constraint): A cleaning job is assigned only to an attendant eligible for that property.
- BR-00143 (confirmed_constraint): Housekeeping can operate from its own room list when the property system is not purchased. Synchronization is optional.
- BR-00153 (configurable_policy): Cleaning duration may be recorded from actual work or estimated from configuration. The estimation method is not an approved architecture decision.
- BR-00154 (unresolved_decision): Above-property housekeeping visibility requires an explicit grant. Whether a parent relationship implies that grant remains unresolved under MBD-008.
- BR-00172 (configurable_policy): Housekeeping status codes and cleaning schedules are property configuration.
- BR-00187 (confirmed_constraint): The housekeeping board shows rooms and tasks for the selected property only.
- BR-00188 (confirmed_constraint): Attendant progress is recorded against the assigned task and the property that owns the task.
- BR-00256 (confirmed_constraint): Housekeeping assignment uses a minimum person record when HRM is not purchased.
- BR-00257 (configurable_policy): Automatic assignment uses the property assignment rules. Manual assignment remains available.
- BR-00258 (configurable_policy): Cleaning priority orders work. Priority values are property configuration.
- BR-00259 (configurable_policy): Room release requires cleaning completion and, when the property requires it, a passed inspection.
- BR-00260 (confirmed_constraint): Productivity reporting uses completed tasks and recorded duration for the selected property.

## Acceptance criteria

- AC-000143: FR-000133 / FEAT-00009: Room 204 becomes vacant dirty after checkout. Housekeeping generates a cleaning task for room 204 at Harbor. The task is assigned to an attendant. A Quay room is not included. This is a draft acceptance criterion, not an executed software test.
- AC-000146: FR-000136 / FEAT-00017: Supervisor assigns the room 204 job to attendant Mina and opens the timeline. Mina sees the job. An attendant who belongs only to Quay cannot receive the Harbor job. This is a draft acceptance criterion, not an executed software test.
- AC-000148: FR-000138 / FEAT-00020: Standalone housekeeping updates room 204 to clean. No PMS is active, and the housekeeping record is stored. When PMS integration is later active, the room status is sent to Room Management. A failed sync is recorded and does not erase the housekeeping update. This is a draft acceptance criterion, not an executed software test.
- AC-000158: FR-000148 / FEAT-00046: Attendant records an illustrative duration for the room 204 clean. The duration is stored on the task. An estimate may be shown when the property configures one. The estimate is not treated as actual time. This is a draft acceptance criterion, not an executed software test.
- AC-000159: FR-000149 / FEAT-00047: Regional manager with the grant views open cleaning work for Harbor and Quay. A Harbor supervisor without the grant sees Harbor only. This is a draft acceptance criterion, not an executed software test.
- AC-000177: FR-000167 / FEAT-00095: Supervisor configures Harbor status codes and a departure-clean schedule. Later task generation uses that schedule. Quay keeps its own codes. This is a draft acceptance criterion, not an executed software test.
- AC-000192: FR-000182 / FEAT-00180: Supervisor opens the Harbor housekeeping board and sees room 204 dirty. Quay rooms are not shown. Updating a board status updates the Harbor housekeeping record. This is a draft acceptance criterion, not an executed software test.
- AC-000193: FR-000183 / FEAT-00181: Mina starts and completes the room 204 task. Progress shows started and completed. A supervisor sees that progress for Harbor. This is a draft acceptance criterion, not an executed software test.
- AC-000261: FR-000251 / FEAT-00314: Supervisor records attendant Mina for Harbor using the minimum person record. Mina can receive Harbor cleaning tasks. Full HRM is not required. This is a draft acceptance criterion, not an executed software test.
- AC-000262: FR-000252 / FEAT-00315: Supervisor manually assigns room 204 to Mina. A later automatic run assigns other dirty rooms. Automatic assignment does not override a manual assignment already accepted. This is a draft acceptance criterion, not an executed software test.
- AC-000263: FR-000253 / FEAT-00316: Supervisor sets room 204 to arrival priority. The board shows room 204 ahead of stayover rooms. The priority labels are configuration. This is a draft acceptance criterion, not an executed software test.
- AC-000264: FR-000254 / FEAT-00317: Mina completes room 204. Inspection is required and passes. The room is released as clean. Release is refused while inspection is required and not passed. This is a draft acceptance criterion, not an executed software test.
- AC-000265: FR-000255 / FEAT-00318: Supervisor runs the Harbor productivity report. Quay tasks are excluded. This is a draft acceptance criterion, not an executed software test.

## Standalone and multi-business notes

Housekeeping can operate standalone with minimum room, person, and task records. PMS synchronization is optional.

## Unresolved decisions

MBD-001 through MBD-010, privacy, retention, identity-document rules, tax, and fiscal compliance remain unresolved. This draft is not implementation approval.

## Entity states

A cleaning task is generated, assigned, in progress, cleaned, or released. Failed inspection returns the task to rework. Release does not occur before the required cleaning and inspection.
