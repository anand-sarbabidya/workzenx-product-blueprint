# MOD-054 Integration and API gateway

Status: tranche_4 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Integration and API Gateway exchanges data with external systems, monitors requests, and records failures.

## Submodule inventory

- [SUB-0078 Integration and API gateway operations](submodules/SUB-0078-integration-and-api-gateway-operations.md)

## Applicable business types and settings

Shared service for hotel and non-hotel businesses. Endpoint configuration is business-specific.

## Integration dependencies

Calling modules own their business records. The gateway owns exchange status.

## Standalone operation

Shared service, not a standalone business product. Web or module operation can continue to show the last successful business state when an exchange fails.

## Unresolved decisions

Technical protocol, credential storage, and cross-border transfer rules remain unresolved.
