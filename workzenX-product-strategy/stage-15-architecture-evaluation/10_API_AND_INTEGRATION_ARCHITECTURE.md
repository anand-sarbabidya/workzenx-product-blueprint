# API and integration architecture

Date: 2026-12-24
Status: Proposed conventions. Not approved. Physical endpoints are not selected.

## Request path

```mermaid
sequenceDiagram
  participant Client
  participant API as Application API
  participant Module as Owning module
  participant Audit
  participant Outbox
  Client->>API: Authenticated command with idempotency key and version
  API->>API: Bind server context and apply five controls
  alt refused
    API-->>Client: 403 or 422 or 409, prior state unchanged
  else accepted
    API->>Module: Validate business rule
    Module->>Audit: Write audit in the same transaction
    Module->>Outbox: Write event in the same transaction
    API-->>Client: Resulting record state
  end
```

## Conventions

- The API is server-authoritative. The client does not submit authorization context as proof.
- Resources are read and listed. State changes use explicit commands.
- Request bodies carry the structured fields named by the authoritative feature record. Fields that are not named remain backlog items.
- Success returns the resulting record state or the query result.
- A refusal returns a stable error code, a message, and the unchanged prior state.
- Validation errors use 422. Authorization errors use 403. State, concurrency, or idempotency conflicts use 409.
- Lists are paginated and filtered inside the caller's scope. A filter cannot widen scope.
- Retryable commands require an idempotency key.
- Updates carry a version. A stale version returns 409.
- Versioning is part of the published contract. The version scheme is not selected.

## Authentication and authorization

API clients authenticate before any resource call. The server derives tenant and business context. The five controls apply to API calls in the same order as interactive calls. A hidden user-interface control is not the authorization check.

## Functional API backlog

The Stage 14A functional API catalog remains the backlog. Where a prior contract names an operation, that operation is retained as a functional proposal. Where the reviewed source does not name an operation, the backlog row stays unnamed. This architecture does not invent those 280 operations.

Refinement note, 2026-12-24: proposed functional operation identifiers are recorded in `refinement/`. Physical paths remain unselected. The proposed identifiers are not approved contracts.

Refinement for Stage 15 is limited to these principles: commands are explicit, refusals use the shared error contract, retryable commands are idempotent, lists are scoped and paginated, and external publication happens after commit. Named operations are not rewritten into a new approved contract set.

## Events, webhooks, and jobs

A committed transaction writes an outbox event. Publication happens after commit. Domain events stay inside the platform. Integration events leave through the gateway.

Webhook delivery uses HTTPS, a signing secret shown once and stored protected, destination controls, retry with backoff, and a dead letter. Redirects are not followed. Replay keeps the original event identifier.

Background jobs cover notification delivery, webhook delivery, import, export, and other work that must survive a request. A failed job remains visible.

## Import, export, and mobile sync

Import validates each row and does not silently replace history. Export uses the same scope as the operational screen.

Mobile clients may queue only supported actions, show pending sync, and reuse the idempotency key. The server remains authoritative. A conflict returns the server record for review. Offline recovery does not apply last-write-wins to corrections or approvals. The supported offline action list still needs stakeholder confirmation under TD-007.
