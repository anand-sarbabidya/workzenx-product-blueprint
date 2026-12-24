# Recommended logical architecture

Date: 2026-12-24
Status: Recommended. Not approved.

```mermaid
flowchart TB
  subgraph clients [Clients]
    Web[Web client]
    Mobile[Mobile client]
    ApiClient[External API client]
  end
  subgraph edge [Application boundary]
    Authn[Authentication]
    Context[Tenant and business context]
    Access[Five access controls]
  end
  subgraph platform [Shared platform services]
    Catalog[Catalog entitlement and activation]
    Identity[Identity membership and roles]
    Org[Tenant business location]
    Workflow[Workflow runtime]
    Notify[Notifications]
    Audit[Audit]
    Integrate[Integration and webhooks]
    Report[Reporting]
    Files[Import export and files]
  end
  subgraph modules [Business modules]
    Own[Module-owned operational records]
  end
  subgraph async [Workers]
    Outbox[Outbox publisher]
    Jobs[Background jobs]
  end
  Web --> Authn
  Mobile --> Authn
  ApiClient --> Authn
  Authn --> Context --> Access
  Access --> platform
  Access --> modules
  modules --> Audit
  modules --> Outbox
  Outbox --> Integrate
  Outbox --> Notify
  Jobs --> Files
  Jobs --> Report
```

## Responsibilities

The client collects input and displays server state. It does not decide tenant, permission, or workflow outcome.

The application boundary authenticates the caller, binds one current business, and applies entitlement, account activation, membership, module activation, and permission with data scope.

Platform services provide catalog, identity, organization, configuration, workflow execution, notification, audit, integration, reporting, import, export, and localization. They do not own hotel rooms, attendance events, tasks, or work orders.

Each business module owns its records and calls platform services for shared controls. An inactive optional dependency uses the fallback in the retained dependency baseline. A missing required dependency blocks the operation.

Workers publish committed outbox events, deliver notifications and webhooks, and run exports and other long jobs. A worker failure leaves the committed business record unchanged and leaves the job visible for retry.

## Deployment view

One transactional application deployment contains the platform services and business modules. A worker deployment processes the outbox and background jobs. This logical split does not select a cloud vendor or a container platform.
