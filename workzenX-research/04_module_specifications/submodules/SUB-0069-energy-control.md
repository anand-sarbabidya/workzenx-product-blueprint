# SUB-0069 Energy control

Status: tranche_7 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-046 Sustainability and energy

## Feature inventory

- FEAT-00143 Control guestroom energy use (PARTIALLY VERIFIED). FR-000396: The system shall control guestroom energy use.
- FEAT-00440 Record an energy-control override (PROPOSED). FR-000440: The system shall record a manual guestroom energy override.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000396 (PARTIALLY VERIFIED): The system shall control guestroom energy use.
- FR-000440 (PROPOSED): The system shall record a manual guestroom energy override.

## Actors and responsibilities

Engineer sets guestroom energy behavior. System applies the configured state from occupancy when occupancy is available.

## Master data requirements

Business, room or zone, energy mode, and setpoint.

## Preconditions and triggers

Energy control is active. Trigger is mode change or occupancy change.

## Inputs and outputs

Inputs are room, mode, and setpoint. Outputs are energy-control state.

## Business processing logic

Apply the configured mode for occupied, vacant, or unsold rooms. A manual override is recorded.

## Validation requirements

Room and mode are required. A setpoint outside the configured range is refused.

## Configuration options

Modes and setpoint ranges are business configuration. No energy target is approved.

## Statuses and state transitions

Mode occupied, vacant, unsold, or manual override.

## Approval and rejection mechanisms

Manual override may require engineer authority.

## Permissions and data visibility

Engineers see energy states for authorized businesses.

## Notifications and escalations

Notify the engineer when a device command fails.

## Exception handling

Unknown room, out-of-range setpoint, and wrong business are refused.

## Audit requirements

Record mode change, setpoint, and override.

## Reporting requirements

Rooms by energy mode are reported for the permitted business.

## Business rules

- BR-00401 (configurable_policy): Guestroom energy mode follows business configuration. Occupied and vacant rooms may use different modes.
- BR-00445 (confirmed_constraint): An override records the actor and remains until released.

## Acceptance criteria

- AC-000406: FR-000396 / FEAT-00143: Engineer sets Harbor room 210 to occupied mode. The mode is stored. The setpoint range is configuration. This is a draft acceptance criterion, not an executed software test.
- AC-000450: FR-000440 / FEAT-00440: Engineer overrides room 210 to manual mode. The override is stored and audited. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Energy control can operate without Hotel PMS using a local room reference.

## Unresolved decisions

No energy-saving legal obligation is invented.
