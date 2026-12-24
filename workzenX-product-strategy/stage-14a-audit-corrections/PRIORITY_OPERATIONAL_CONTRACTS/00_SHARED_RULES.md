# Shared rules referenced by priority contracts

Date: 2026-12-24
Status: Shared specification for review. Not implementation.

Priority contracts cite these rules by identifier. The citation does not replace the feature-specific behavior in the contract.

## S14A-SHR-ACCESS

The server derives tenant and business context from the authenticated session or API client. A client-submitted tenant, company, or business identifier is not authorization.

Five controls are checked separately:

1. Commercial entitlement: the customer may select the module or feature.
2. Account activation: the person may authenticate.
3. Workspace or business membership: the person belongs to the business whose record is in scope.
4. Module activation: the module is active for that business. Shared platform services are not optional business modules.
5. Role permission and data scope: the member may perform the action on records inside the granted scope.

Failure of any control returns 403. The stored record is unchanged. The denial is audited.

Original permission codes are preserved where the requirement names them. Approval permission does not grant execution permission. COMPANY scope remains pending AR-DEC-003. Cross-business access remains refused without an explicit grant while MBD-004 is open.

## S14A-SHR-REFUSAL

Field or rule validation returns 422. Permission or scope failure returns 403. State, concurrency, or idempotency conflict returns 409. A refused command leaves the prior state unchanged and writes an audit event.

## S14A-SHR-IDEMPOTENCY

A retryable command sends an idempotency key. The same key and the same accepted request return the original result and do not create a second record. The same key with a different request returns 409.

## S14A-SHR-AUDIT

A successful state-changing command writes an audit event after the transaction commits. The event records actor, business, record, action, prior state, new state, and time. Notification delivery is queued after commit. Delivery failure does not reverse the committed transaction.

A read-only query does not change operational state. It still records a denied read when authorization fails, if audit review is in scope for that denial.

## S14A-SHR-HISTORY

Deactivation, suspension, cancellation, or module removal stops new operations. It does not delete historical records. The visible historical set remains PX-DEC-007.

## S14A-SHR-API

API names in priority contracts are proposed functional contracts. They are not implemented endpoints and are not approved production API designs. Tenant context is not taken from the request body as authority.

Common proposed responses: 422 validation, 403 authorization, 409 state or idempotency conflict. A successful command returns the resulting record identifier and state.
