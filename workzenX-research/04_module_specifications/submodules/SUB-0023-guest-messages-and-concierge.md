# SUB-0023 Guest messages and concierge

Status: tranche_6 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-015 Guest communication and concierge

## Feature inventory

- FEAT-00065 Send a guest message or set a wake-up call (VERIFIED). FR-000341: The system shall send a guest message or set a wake-up call.
- FEAT-00128 Sell ancillary offers and guide a call-center booking (PARTIALLY VERIFIED). FR-000351: The system shall record an ancillary offer and guide a call-center booking.
- FEAT-00131 Build a shared guest itinerary (PARTIALLY VERIFIED). FR-000353: The system shall build a shared guest itinerary.
- FEAT-00158 Schedule a wake-up call (VERIFIED). FR-000356: The system shall schedule a wake-up call.
- FEAT-00398 Record message delivery status (PROPOSED). FR-000380: The system shall record the delivery status of a guest message.
- FEAT-00399 Cancel a wake-up call (PROPOSED). FR-000381: The system shall allow an authorized user to cancel a scheduled wake-up call.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000341 (VERIFIED): The system shall send a guest message or set a wake-up call.
- FR-000351 (PARTIALLY VERIFIED): The system shall record an ancillary offer and guide a call-center booking.
- FR-000353 (PARTIALLY VERIFIED): The system shall build a shared guest itinerary.
- FR-000356 (VERIFIED): The system shall schedule a wake-up call.
- FR-000380 (PROPOSED): The system shall record the delivery status of a guest message.
- FR-000381 (PROPOSED): The system shall allow an authorized user to cancel a scheduled wake-up call.

## Actors and responsibilities

Guest-service agent sends a message, schedules a wake-up call, offers an ancillary, and updates an itinerary.

## Master data requirements

Business, guest contact, message, wake-up call, offer, and itinerary.

## Preconditions and triggers

Guest communication is active. Trigger is message send, wake-up schedule, offer, or itinerary update.

## Inputs and outputs

Inputs are guest contact, content, time, and itinerary items. Outputs are communication records and delivery state.

## Business processing logic

Record the communication for one business. A wake-up call remains scheduled until completed or cancelled. An itinerary collects items for the guest without owning the source reservation.

## Validation requirements

Guest contact and content or wake-up time are required. A wake-up time in the past is refused.

## Configuration options

Templates and whether an offer requires acceptance are business configuration.

## Statuses and state transitions

Message drafted, sent, or failed. Wake-up scheduled, completed, or cancelled.

## Approval and rejection mechanisms

Ordinary messages do not require approval. A bulk message may require supervisor authority.

## Permissions and data visibility

Agents see communications for authorized businesses only.

## Notifications and escalations

Notify the agent when a message delivery fails. Notify the assigned staff when a wake-up is due.

## Exception handling

Missing contact, past wake-up time, and wrong business are refused.

## Audit requirements

Record message, delivery result, wake-up, offer, and itinerary change.

## Reporting requirements

Failed messages and scheduled wake-up calls are reported for the permitted business.

## Business rules

- BR-00346 (confirmed_constraint): A guest message and a wake-up call are business records. A failed send is stored as failed.
- BR-00356 (configurable_policy): An ancillary offer is recorded against the guest interaction. Acceptance is separate from the offer.
- BR-00358 (confirmed_constraint): An itinerary collects guest items for one business stay or visit and does not replace the source reservation.
- BR-00361 (confirmed_constraint): A wake-up call belongs to one guest stay or visit and remains scheduled until completed or cancelled.
- BR-00385 (confirmed_constraint): A message remains failed until a later successful send is recorded.
- BR-00386 (confirmed_constraint): Cancellation retains the wake-up history and stops the scheduled call.

## Acceptance criteria

- AC-000351: FR-000341 / FEAT-00065: Agent sends Harbor message MSG-10 to guest Asha. The send result is stored. A failed send remains visible. This is a draft acceptance criterion, not an executed software test.
- AC-000361: FR-000351 / FEAT-00128: Agent records Harbor offer spa credit for Asha. The offer is stored as offered. It is not treated as accepted until acceptance is recorded. This is a draft acceptance criterion, not an executed software test.
- AC-000363: FR-000353 / FEAT-00131: Agent adds dinner and spa items to Asha's Harbor itinerary IT-10. The itinerary shows both items. Cancelling the itinerary does not cancel the source reservation. This is a draft acceptance criterion, not an executed software test.
- AC-000366: FR-000356 / FEAT-00158: Agent schedules a wake-up for Asha at an illustrative Harbor time. The call is scheduled. A past time is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000390: FR-000380 / FEAT-00398: Delivery of MSG-10 fails. MSG-10 shows failed. A later successful send updates the status and keeps the failure history. This is a draft acceptance criterion, not an executed software test.
- AC-000391: FR-000381 / FEAT-00399: Agent cancels Asha's Harbor wake-up. The call becomes cancelled. A completed call cannot be cancelled. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Guest communication can operate without Hotel PMS when guest contact is available.

## Unresolved decisions

Messaging consent and privacy rules remain unresolved.
