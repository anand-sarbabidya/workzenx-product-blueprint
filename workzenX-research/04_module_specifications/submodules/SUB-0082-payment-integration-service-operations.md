# SUB-0082 Payment integration service operations

Status: tranche_5 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-058 Payment integration service

## Feature inventory

- FEAT-00195 Connect a payment provider (PROPOSED). FR-000309: The system shall allow an authorized administrator to connect a payment provider for a business.
- FEAT-00375 Submit a payment authorization request (PROPOSED). FR-000335: The system shall submit a payment authorization request to the connected provider.
- FEAT-00376 Record a provider result (PROPOSED). FR-000336: The system shall record the provider result for a payment authorization request.
- FEAT-00377 Submit a provider refund request (PROPOSED). FR-000337: The system shall submit a refund request to the provider for a captured provider payment.
- FEAT-00378 Record a provider failure (PROPOSED). FR-000338: The system shall record a payment-provider failure without deleting the business payment request.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000309 (PROPOSED): The system shall allow an authorized administrator to connect a payment provider for a business.
- FR-000335 (PROPOSED): The system shall submit a payment authorization request to the connected provider.
- FR-000336 (PROPOSED): The system shall record the provider result for a payment authorization request.
- FR-000337 (PROPOSED): The system shall submit a refund request to the provider for a captured provider payment.
- FR-000338 (PROPOSED): The system shall record a payment-provider failure without deleting the business payment request.

## Actors and responsibilities

Integration administrator connects a provider. Payment flow submits authorization and refund requests. Operator reviews failed provider exchanges.

## Master data requirements

Business, provider connection, authorization request, provider result, and refund request.

## Preconditions and triggers

Payment integration is active and a provider connection exists. Trigger is connection, authorization request, provider result, refund request, or failure review.

## Inputs and outputs

Inputs are connection reference, payment reference, and amount. Outputs are provider request state and result.

## Business processing logic

Submit the provider request for the owning business. Store success, decline, or failure. A failure does not mark the business payment captured. A refund request references the original provider result.

## Validation requirements

Connection and payment reference are required. Secrets are not written to operational reports. A request for another business is refused.

## Configuration options

Provider endpoint and retry limit are configuration, not an approved architecture.

## Statuses and state transitions

Request pending, succeeded, declined, failed, or cancelled.

## Approval and rejection mechanisms

Connection changes require administrator authority. A retry of a failed request does not require a second approval.

## Permissions and data visibility

Operators see exchange status for authorized businesses. Credential values are hidden.

## Notifications and escalations

Notify the operator when a provider request fails.

## Exception handling

Missing connection, inactive service, and retry of a successful request are refused.

## Audit requirements

Record connection change, request, result, and retry.

## Reporting requirements

Failed and pending provider requests are reported for the permitted business.

## Business rules

- BR-00314 (confirmed_constraint): A provider connection belongs to one business. Credential values are not shown in operational reports.
- BR-00340 (confirmed_constraint): An authorization request references one business payment and one provider connection for the same business.
- BR-00341 (confirmed_constraint): A successful result may mark the business payment captured. A decline or failure does not mark it captured.
- BR-00342 (confirmed_constraint): A provider refund request references the original successful provider result.
- BR-00343 (confirmed_constraint): A provider failure leaves the business payment uncaptured and keeps the failure visible for retry.

## Acceptance criteria

- AC-000319: FR-000309 / FEAT-00195: Administrator connects provider link PL-10 for Harbor. Harbor payments can use PL-10. Quay cannot. The report shows the connection name and not the secret. This is a draft acceptance criterion, not an executed software test.
- AC-000345: FR-000335 / FEAT-00375: Harbor submits authorization for PAY-10 through PL-10. The provider request is recorded as pending. A request without a connection is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000346: FR-000336 / FEAT-00376: Provider returns success for PAY-10. The result is stored and PAY-10 can become captured. A decline leaves PAY-10 uncaptured. This is a draft acceptance criterion, not an executed software test.
- AC-000347: FR-000337 / FEAT-00377: Harbor submits a provider refund for PAY-10. The refund request is recorded. A refund request without the original result is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000348: FR-000338 / FEAT-00378: Provider call for PAY-13 fails. The failure is recorded. PAY-13 is not captured. The business request remains available. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

The service can exchange payments for a non-hotel business without Hotel PMS. It cannot complete a payment without the business payment record.

## Unresolved decisions

PCI obligations, credential architecture, and provider choice remain unresolved.
