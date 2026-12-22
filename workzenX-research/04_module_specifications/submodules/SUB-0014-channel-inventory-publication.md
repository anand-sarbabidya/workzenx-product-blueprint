# SUB-0014 Channel inventory publication

Status: tranche_6 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-007 Channel management

## Feature inventory

- FEAT-00088 Publish channel rates, availability, and restrictions (PARTIALLY VERIFIED). FR-000342: The system shall publish channel rates, availability, and restrictions for a business.
- FEAT-00170 Set channel sell limits (VERIFIED). FR-000357: The system shall set a channel sell limit.
- FEAT-00171 Bulk-update channel inventory (VERIFIED). FR-000358: The system shall bulk-update channel inventory.
- FEAT-00172 Distribute a multi-property rate plan (VERIFIED). FR-000359: The system shall distribute a multi-property rate plan.
- FEAT-00379 Record a failed channel publication (PROPOSED). FR-000361: The system shall record a failed channel publication and keep the last successful published value.
- FEAT-00380 Map a channel product (PROPOSED). FR-000362: The system shall map a business sellable product to a channel product.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000342 (PARTIALLY VERIFIED): The system shall publish channel rates, availability, and restrictions for a business.
- FR-000357 (VERIFIED): The system shall set a channel sell limit.
- FR-000358 (VERIFIED): The system shall bulk-update channel inventory.
- FR-000359 (VERIFIED): The system shall distribute a multi-property rate plan.
- FR-000361 (PROPOSED): The system shall record a failed channel publication and keep the last successful published value.
- FR-000362 (PROPOSED): The system shall map a business sellable product to a channel product.

## Actors and responsibilities

Distribution manager publishes inventory and rates. Revenue user sets sell limits. Channel operator reviews failed publications.

## Master data requirements

Business, channel, sellable product, rate, availability, restriction, and sell limit.

## Preconditions and triggers

Channel management is active. Trigger is a rate, availability, restriction, sell-limit, or bulk update.

## Inputs and outputs

Inputs are channel, product, dates, rate, availability, and restriction. Outputs are publication record and channel result.

## Business processing logic

Prepare the update for one business and channel. Send it when a connection exists. Store success or failure. A failed publication does not change the last successful published value.

## Validation requirements

Channel, product, and date range are required. A sell limit cannot be negative. An update for another business is refused.

## Configuration options

Which channels are active and whether a restriction is published automatically are business configuration.

## Statuses and state transitions

Publication drafted, sent, succeeded, or failed.

## Approval and rejection mechanisms

A bulk update may require distribution-manager authority. Ordinary single updates do not.

## Permissions and data visibility

Distribution users see channel publications for authorized businesses only.

## Notifications and escalations

Notify the operator when a publication fails.

## Exception handling

Missing channel, inactive connection, and wrong business are refused.

## Audit requirements

Record publication request, values, result, and actor.

## Reporting requirements

Last successful publication and failed publications are reported for the permitted business.

## Business rules

- BR-00347 (confirmed_constraint): A channel publication belongs to one business and one channel. A failed publication does not replace the last successful published values.
- BR-00362 (configurable_policy): A sell limit caps how many units a channel may sell. The limit value is business configuration.
- BR-00363 (confirmed_constraint): A bulk update applies the same controlled change to the selected dates and products in one business.
- BR-00364 (unresolved_decision): Multi-property distribution remains subject to MBD-002 and MBD-003. This draft records the intended distribution and does not decide whether each property is a separate business.
- BR-00366 (confirmed_constraint): A failed publication is visible for retry and does not silently mark the channel as updated.
- BR-00367 (confirmed_constraint): A channel product map belongs to one business and one channel.

## Acceptance criteria

- AC-000352: FR-000342 / FEAT-00088: Distribution manager publishes Harbor deluxe availability for an illustrative date to channel OTA-1. The publication is recorded. A failed send leaves the previous successful values in the publication history. This is a draft acceptance criterion, not an executed software test.
- AC-000367: FR-000357 / FEAT-00170: Manager sets an illustrative sell limit of 4 deluxe rooms for OTA-1 at Harbor. The limit is stored. A negative limit is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000368: FR-000358 / FEAT-00171: Manager bulk-updates Harbor standard rooms as closed for two illustrative dates. Both dates are updated for Harbor. Quay inventory is unchanged. This is a draft acceptance criterion, not an executed software test.
- AC-000369: FR-000359 / FEAT-00172: Manager distributes illustrative rate plan RP-10 to Harbor and a second lodging business. Each business stores its own publication. The hierarchy decision remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000371: FR-000361 / FEAT-00379: OTA-1 publication for Harbor fails. The failure is recorded. The last successful Harbor availability remains the published history. This is a draft acceptance criterion, not an executed software test.
- AC-000372: FR-000362 / FEAT-00380: Manager maps Harbor deluxe to OTA-1 room code DLX. An unmapped required product blocks publication. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Channel management can prepare availability without Hotel PMS. Reservation creation remains outside this module.

## Unresolved decisions

Whether one property equals one business remains unresolved under MBD-002.
