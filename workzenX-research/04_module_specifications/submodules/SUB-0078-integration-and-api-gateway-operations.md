# SUB-0078 Integration and API gateway operations

Status: tranche_4 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-054 Integration and API gateway

## Feature inventory

- FEAT-00014 Exchange data with external systems (VERIFIED). FR-000269: The system shall exchange data with an external system through a controlled integration request.
- FEAT-00075 Monitor asynchronous integration requests (VERIFIED). FR-000275: The system shall monitor asynchronous integration requests.
- FEAT-00117 Create an integration process and call hospitality APIs (VERIFIED). FR-000278: The system shall allow an authorized user to create an integration process and call a hospitality API.
- FEAT-00347 Configure an integration endpoint (PROPOSED). FR-000297: The system shall allow an authorized administrator to configure an integration endpoint for a business.
- FEAT-00348 Retry a failed integration request (PROPOSED). FR-000298: The system shall allow an authorized user to retry a failed integration request.
- FEAT-00349 Map integration fields (PROPOSED). FR-000299: The system shall allow an authorized user to map business fields to an integration endpoint.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000269 (VERIFIED): The system shall exchange data with an external system through a controlled integration request.
- FR-000275 (VERIFIED): The system shall monitor asynchronous integration requests.
- FR-000278 (VERIFIED): The system shall allow an authorized user to create an integration process and call a hospitality API.
- FR-000297 (PROPOSED): The system shall allow an authorized administrator to configure an integration endpoint for a business.
- FR-000298 (PROPOSED): The system shall allow an authorized user to retry a failed integration request.
- FR-000299 (PROPOSED): The system shall allow an authorized user to map business fields to an integration endpoint.

## Actors and responsibilities

Integration administrator configures endpoints and field maps. Operator monitors requests and retries failures. Business modules submit exchange requests.

## Master data requirements

Business, endpoint, field map, and integration request.

## Preconditions and triggers

The gateway is active for the business. Trigger is configuration, exchange, monitor review, or retry.

## Inputs and outputs

Inputs are endpoint, map, and payload reference. Outputs are request status and audit record.

## Business processing logic

Validate the endpoint and required map, send or record the request, and store success or failure. A failed exchange does not complete the calling business transaction by itself.

## Validation requirements

Endpoint and required mapped fields are required. Secrets are not written to operational reports.

## Configuration options

Retry limit and endpoint availability are configuration, not an approved architecture.

## Statuses and state transitions

Request pending, succeeded, failed, or cancelled.

## Approval and rejection mechanisms

Endpoint configuration changes require administrator authority. Retry does not require a second approval.

## Permissions and data visibility

Operators see requests for authorized businesses. Credential values are not visible in ordinary monitoring.

## Notifications and escalations

Notify the operator when a request fails.

## Exception handling

Missing map, inactive endpoint, and retry of a successful request are refused.

## Audit requirements

Record configuration, exchange attempt, result, and retry.

## Reporting requirements

Failed and pending requests are reported for the business.

## Business rules

- BR-00274 (confirmed_constraint): An integration exchange records the business, the external system, and the request outcome. A failed exchange does not silently mark the business transaction complete.
- BR-00280 (confirmed_constraint): An asynchronous request remains visible until it succeeds, fails, or is cancelled by an authorized user.
- BR-00283 (confirmed_constraint): An integration process runs only for the business that owns it and only with the configured external endpoint.
- BR-00302 (confirmed_constraint): An integration endpoint configuration belongs to one business and does not expose credentials in operational reports.
- BR-00303 (configurable_policy): A retry is allowed only for a failed request. Retry limits are configuration and are not an approved technical architecture.
- BR-00304 (configurable_policy): A field map belongs to one endpoint and one business. An unmapped required field blocks the exchange.

## Acceptance criteria

- AC-000279: FR-000269 / FEAT-00014: Harbor sends an availability update to an external channel. The gateway records the request and the success result. A failed exchange is stored as failed and the Harbor availability record is unchanged by the failure itself. This is a draft acceptance criterion, not an executed software test.
- AC-000285: FR-000275 / FEAT-00075: Operator opens the Harbor integration monitor and sees request IR-10 still pending. After the external system responds, IR-10 shows completed. A Quay operator does not see IR-10. This is a draft acceptance criterion, not an executed software test.
- AC-000288: FR-000278 / FEAT-00117: Administrator creates process IP-10 for Harbor and calls the configured hospitality API. The call is logged. A process without an endpoint is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000307: FR-000297 / FEAT-00347: Administrator configures endpoint EP-10 for Harbor. Harbor processes can use EP-10. Quay processes cannot. The report shows the endpoint name and not the secret. This is a draft acceptance criterion, not an executed software test.
- AC-000308: FR-000298 / FEAT-00348: Operator retries failed request IR-11. A new attempt is recorded. Retry of a successful request is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000309: FR-000299 / FEAT-00349: Administrator maps Harbor room status to the external status field. An exchange with a missing required map is refused and recorded. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

The gateway is a shared service. It can carry exchanges for hotel and non-hotel businesses. It is not a standalone business product.

## Unresolved decisions

Technical protocol and credential architecture are not selected. Privacy of exchanged guest data remains unresolved under GAP-0020.
