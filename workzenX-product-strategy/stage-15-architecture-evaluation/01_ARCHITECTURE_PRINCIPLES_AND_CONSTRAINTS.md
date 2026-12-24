# Architecture principles and constraints

Date: 2026-12-24
Status: Stage 15 evaluation. Not approved. Not an implementation authorization.

## Product shape

workzenX is one configurable business-management platform. A tenant may operate several businesses, and those businesses may belong to different industries. A workspace may start empty. An industry template is a starting configuration, not a required product edition.

The architecture must support:

- Multiple tenants, with tenant isolation on every operational record.
- Multiple businesses under one tenant.
- Independent module subscriptions and eligible submodule activation.
- Mandatory shared platform services.
- Dependency-aware activation.
- Business-specific workflows, permissions, and data scopes.
- Standalone operation where the dependency baseline allows it.
- Later industry expansion without a new platform.

Fictional demonstration workspaces are examples only. They are not the product boundary.

## Confirmed constraints

- The server derives tenant and business context. A client-submitted tenant, company, or business identifier is not authorization.
- Entitlement, account activation, membership, module activation, and permission-plus-scope are separate checks.
- A business module owns its operational records. A related module may read a committed result and does not take ownership.
- Audit for a successful state change is part of the transaction boundary defined by the functional specification.
- Historical records remain after deactivation. Retention periods that are still open, including GAP-0020 and PX-DEC-007, are not invented here.
- MBD-001 through MBD-010 remain unapproved. Temporary prototype refusals are not permanent product policy.

## What this evaluation does not do

It does not close the Stage 14A limitations: 280 unnamed permissions, 280 unnamed functional API operations, 73 unnamed field lists, 17 missing lifecycle names, and 1081 field records with unspecified data types. It does not approve a physical database, a technology stack, or production implementation.
