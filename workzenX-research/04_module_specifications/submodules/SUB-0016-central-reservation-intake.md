# SUB-0016 Central reservation intake

Status: tranche_6 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-009 Central reservations

## Feature inventory

- FEAT-00106 Create a central reservation (PARTIALLY VERIFIED). FR-000343: The system shall create a central reservation.
- FEAT-00174 Guide a call-center reservation (PARTIALLY VERIFIED). FR-000360: The system shall guide a call-center reservation.
- FEAT-00383 Modify a central reservation (PROPOSED). FR-000365: The system shall allow an authorized agent to modify a central reservation.
- FEAT-00384 Cancel a central reservation (PROPOSED). FR-000366: The system shall allow an authorized user to cancel a central reservation with a reason.
- FEAT-00385 Hand off a central reservation (PROPOSED). FR-000367: The system shall hand off a confirmed central reservation to the receiving property business.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000343 (PARTIALLY VERIFIED): The system shall create a central reservation.
- FR-000360 (PARTIALLY VERIFIED): The system shall guide a call-center reservation.
- FR-000365 (PROPOSED): The system shall allow an authorized agent to modify a central reservation.
- FR-000366 (PROPOSED): The system shall allow an authorized user to cancel a central reservation with a reason.
- FR-000367 (PROPOSED): The system shall hand off a confirmed central reservation to the receiving property business.

## Actors and responsibilities

Central agent creates and guides a reservation. Supervisor cancels when required. Property staff receive the reservation when property reservation management is active.

## Master data requirements

Business or reservation office, guest, stay dates, product, rate, and reservation status.

## Preconditions and triggers

Central reservations is active. Trigger is create, guide, modify, cancel, or handoff.

## Inputs and outputs

Inputs are guest, dates, product, and notes. Outputs are reservation record and handoff state.

## Business processing logic

Create the reservation in the owning office. Guided steps collect missing booking data. Modification updates dates or product before handoff. Cancellation records a reason. Handoff sends the reservation to the property business when configured.

## Validation requirements

Guest, arrival, departure, and product are required. Departure before arrival is refused. Cancellation without a reason is refused.

## Configuration options

Guided script and whether handoff is automatic are configuration.

## Statuses and state transitions

Draft, confirmed at center, modified, cancelled, or handed off.

## Approval and rejection mechanisms

Cancellation after handoff may require supervisor authority.

## Permissions and data visibility

Agents see reservations for the offices they are authorized to use.

## Notifications and escalations

Notify the property when a reservation is handed off. Notify the agent when handoff fails.

## Exception handling

Missing guest, invalid dates, and wrong office are refused.

## Audit requirements

Record create, modify, cancel, and handoff.

## Reporting requirements

Open and cancelled central reservations are reported for the permitted office.

## Business rules

- BR-00348 (confirmed_constraint): A central reservation belongs to one reservation office and records guest, dates, and product before property handoff.
- BR-00365 (configurable_policy): Guided reservation steps follow the configured script. The script is not a fixed approved sequence.
- BR-00370 (confirmed_constraint): A modification keeps the reservation identity and records the changed dates or product.
- BR-00371 (confirmed_constraint): Cancellation retains the reservation history and does not delete the record.
- BR-00372 (configurable_policy): Handoff is used when property reservation management is active. If it is inactive, the central reservation remains at the office.

## Acceptance criteria

- AC-000353: FR-000343 / FEAT-00106: Agent creates central reservation CR-10 for Harbor dates and deluxe product. CR-10 is stored. It is not a room assignment. This is a draft acceptance criterion, not an executed software test.
- AC-000370: FR-000360 / FEAT-00174: Agent follows the Harbor guide and records guest and dates for CR-10. Skipping a required configured step is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000375: FR-000365 / FEAT-00383: Agent changes CR-10 departure by one illustrative night. The new dates are stored on CR-10. A cancelled reservation cannot be modified. This is a draft acceptance criterion, not an executed software test.
- AC-000376: FR-000366 / FEAT-00384: Supervisor cancels CR-10 with reason guest request. CR-10 becomes cancelled. Cancellation without a reason is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000377: FR-000367 / FEAT-00385: Agent hands CR-10 to Harbor reservations. The handoff is recorded. If Harbor reservations are inactive, CR-10 stays at the central office. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Central reservations can operate without front desk or housekeeping. Room assignment is not performed here.

## Unresolved decisions

Travel-agent commission and hierarchy remain unresolved. FSEED-114 stays open.
