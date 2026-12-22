# SUB-0015 Booking engine

Status: tranche_6 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-008 Direct booking

## Feature inventory

- FEAT-00107 Create a direct-booking widget (PARTIALLY VERIFIED). FR-000344: The system shall allow an authorized user to publish a direct-booking widget for a business.
- FEAT-00138 Publish a hospitality website (PARTIALLY VERIFIED). FR-000354: The system shall allow an authorized user to publish a hospitality website for a business.
- FEAT-00381 Search direct-booking availability (PROPOSED). FR-000363: The system shall search direct-booking availability for selected dates and products.
- FEAT-00382 Submit a direct booking request (PROPOSED). FR-000364: The system shall create a direct booking request from a completed widget submission.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000344 (PARTIALLY VERIFIED): The system shall allow an authorized user to publish a direct-booking widget for a business.
- FR-000354 (PARTIALLY VERIFIED): The system shall allow an authorized user to publish a hospitality website for a business.
- FR-000363 (PROPOSED): The system shall search direct-booking availability for selected dates and products.
- FR-000364 (PROPOSED): The system shall create a direct booking request from a completed widget submission.

## Actors and responsibilities

Guest or booker uses the widget or website. Distribution manager publishes the widget. Reservation staff receive the resulting request.

## Master data requirements

Business, widget, public product, stay dates, guest contact, and booking request.

## Preconditions and triggers

Direct booking is active. Trigger is widget publication, availability search, or booking request.

## Inputs and outputs

Inputs are dates, product, occupancy, and guest contact. Outputs are availability result and booking request.

## Business processing logic

Search the business availability held for direct booking. Create a request when the guest submits. Hand the request to reservation management when that module is active. Otherwise keep the request pending in direct booking.

## Validation requirements

Dates, product, and guest contact are required. A departure date before arrival is refused.

## Configuration options

Widget appearance and whether payment is requested at booking are business configuration. Payment rules are not invented.

## Statuses and state transitions

Request submitted, accepted by reservations, or pending.

## Approval and rejection mechanisms

Publishing a widget requires distribution authority. Guest submission does not.

## Permissions and data visibility

Public users see only published products and rates. Staff see requests for authorized businesses.

## Notifications and escalations

Notify reservation staff when a direct booking request arrives.

## Exception handling

Invalid dates, unpublished product, and inactive module are refused.

## Audit requirements

Record publication, search, and submitted request.

## Reporting requirements

Direct booking requests are reported for the permitted business.

## Business rules

- BR-00349 (confirmed_constraint): A booking widget belongs to one business and offers only that business's published products.
- BR-00359 (configurable_policy): Website content is business-specific. Publication does not by itself create a reservation.
- BR-00368 (confirmed_constraint): Availability search returns only the business that owns the widget.
- BR-00369 (confirmed_constraint): A direct booking request is not a confirmed reservation until reservation handling accepts it.

## Acceptance criteria

- AC-000354: FR-000344 / FEAT-00107: Manager publishes Harbor widget W-10. A guest can submit a Harbor request through W-10. The widget does not offer Quay products. This is a draft acceptance criterion, not an executed software test.
- AC-000364: FR-000354 / FEAT-00138: Manager publishes the Harbor website with the booking widget. The site is marked published. Quay content is unchanged. This is a draft acceptance criterion, not an executed software test.
- AC-000373: FR-000363 / FEAT-00381: Guest searches Harbor widget W-10 for two illustrative nights. Harbor availability is returned. Quay availability is not returned. This is a draft acceptance criterion, not an executed software test.
- AC-000374: FR-000364 / FEAT-00382: Guest submits a Harbor request for deluxe on illustrative dates. Request DR-10 is stored. It is not marked confirmed by the widget alone. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Direct booking can capture a request without Hotel PMS. Confirmation as a reservation requires reservation handling.

## Unresolved decisions

FSEED-108 remains unresolved. Guest self-service beyond booking request is not closed by this draft.
