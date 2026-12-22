# SUB-0068 Guest Wi-Fi and in-room media

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-045 Guest technology and access

## Feature inventory

- FEAT-00145 Present in-room media and manage guest Wi-Fi (PARTIALLY VERIFIED). FR-000398: The system shall present in-room media and manage guest Wi-Fi.
- FEAT-00169 Manage guest Wi-Fi access (PARTIALLY VERIFIED). FR-000402: The system shall manage guest Wi-Fi access.
- FEAT-00439 End a guest Wi-Fi grant (PROPOSED). FR-000439: The system shall end a guest Wi-Fi grant.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000398 (PARTIALLY VERIFIED): The system shall present in-room media and manage guest Wi-Fi.
- FR-000402 (PARTIALLY VERIFIED): The system shall manage guest Wi-Fi access.
- FR-000439 (PROPOSED): The system shall end a guest Wi-Fi grant.

## Actors and responsibilities

Guest uses Wi-Fi or in-room media. Administrator grants or ends access.

## Master data requirements

Business, guest or device, Wi-Fi grant, and media profile.

## Preconditions and triggers

Guest technology is active. Trigger is media presentation, Wi-Fi grant, or Wi-Fi end.

## Inputs and outputs

Inputs are guest or device, room, and grant period. Outputs are access state.

## Business processing logic

Present the configured media for the business. Grant Wi-Fi for the configured period. End the grant when the period or stay reference ends.

## Validation requirements

Business and device or guest reference are required. An ended grant cannot start a new session.

## Configuration options

Wi-Fi duration and media content are business configuration.

## Statuses and state transitions

Grant active or ended.

## Approval and rejection mechanisms

Ordinary guest Wi-Fi does not require approval.

## Permissions and data visibility

Administrators see grants for authorized businesses. Network secrets are hidden.

## Notifications and escalations

Notify the administrator when a grant fails.

## Exception handling

Missing device, ended grant, and wrong business are refused.

## Audit requirements

Record media presentation, grant, and end.

## Reporting requirements

Active Wi-Fi grants are reported for the permitted business.

## Business rules

- BR-00403 (confirmed_constraint): Media presentation and Wi-Fi grants belong to one business.
- BR-00407 (confirmed_constraint): A Wi-Fi grant is active only for its configured period or until ended.
- BR-00444 (confirmed_constraint): An ended grant refuses a new session.

## Acceptance criteria

- AC-000408: FR-000398 / FEAT-00145: Guest device at Harbor is presented the Harbor media profile and receives a Wi-Fi grant. This is a draft acceptance criterion, not an executed software test.
- AC-000412: FR-000402 / FEAT-00169: Administrator grants Harbor Wi-Fi to guest Asha. The grant is active. Quay Wi-Fi is unaffected. This is a draft acceptance criterion, not an executed software test.
- AC-000449: FR-000439 / FEAT-00439: Administrator ends Asha's Harbor Wi-Fi grant. A new session is refused. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Wi-Fi and media can operate without full PMS when a local guest reference is used.

## Unresolved decisions

Network architecture is not selected. FSEED-109 remains unresolved.
