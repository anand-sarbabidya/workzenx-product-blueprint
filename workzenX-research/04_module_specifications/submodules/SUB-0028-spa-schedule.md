# SUB-0028 Spa schedule

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-020 Spa and wellness

## Feature inventory

- FEAT-00132 Schedule spa services (PARTIALLY VERIFIED). FR-000389: The system shall schedule a spa service.
- FEAT-00418 Assign a spa therapist (PROPOSED). FR-000418: The system shall assign an eligible therapist to a spa appointment.
- FEAT-00419 Complete a spa appointment (PROPOSED). FR-000419: The system shall complete a spa appointment.
- FEAT-00420 Cancel a spa appointment (PROPOSED). FR-000420: The system shall cancel a spa appointment with a reason.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000389 (PARTIALLY VERIFIED): The system shall schedule a spa service.
- FR-000418 (PROPOSED): The system shall assign an eligible therapist to a spa appointment.
- FR-000419 (PROPOSED): The system shall complete a spa appointment.
- FR-000420 (PROPOSED): The system shall cancel a spa appointment with a reason.

## Actors and responsibilities

Spa receptionist schedules a service and assigns a therapist. Therapist completes the appointment.

## Master data requirements

Business, service, therapist, appointment, and guest.

## Preconditions and triggers

Spa is active. Trigger is schedule, assign, complete, or cancel.

## Inputs and outputs

Inputs are service, therapist, time, and guest. Outputs are appointment state.

## Business processing logic

Schedule the appointment if the therapist is free. Assignment can occur at booking or later. Completion records the service as delivered. Cancellation frees the time.

## Validation requirements

Service, time, and guest are required. Overlapping therapist appointments are refused.

## Configuration options

Service duration and required skills are business configuration.

## Statuses and state transitions

Scheduled, assigned, completed, cancelled, or no-show.

## Approval and rejection mechanisms

Ordinary completion does not require approval.

## Permissions and data visibility

Receptionists see appointments for authorized spa businesses. Therapists see assigned appointments.

## Notifications and escalations

Notify the therapist when assigned. Notify reception when a guest does not arrive.

## Exception handling

Overlap, missing service, and wrong business are refused.

## Audit requirements

Record schedule, assign, complete, cancel, and no-show.

## Reporting requirements

Appointments by day are reported for the permitted business.

## Business rules

- BR-00394 (confirmed_constraint): A spa appointment belongs to one business and reserves a service time.
- BR-00423 (confirmed_constraint): A therapist may be assigned only when free and eligible for the service.
- BR-00424 (confirmed_constraint): Completion records delivery and does not itself take payment.
- BR-00425 (confirmed_constraint): Cancellation retains history and releases the reserved time.

## Acceptance criteria

- AC-000399: FR-000389 / FEAT-00132: Receptionist schedules Harbor massage SP-10 for guest Asha at an illustrative time. SP-10 is stored. This is a draft acceptance criterion, not an executed software test.
- AC-000428: FR-000418 / FEAT-00418: Receptionist assigns therapist Mina to SP-10. Mina sees SP-10. An overlapping assignment is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000429: FR-000419 / FEAT-00419: Mina completes SP-10. SP-10 becomes completed. Payment remains a separate record. This is a draft acceptance criterion, not an executed software test.
- AC-000430: FR-000420 / FEAT-00420: Receptionist cancels SP-10 with reason guest request. The time becomes available. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Spa scheduling can operate without Hotel PMS.

## Unresolved decisions

Licensing and health obligations are not invented.
