# Configurable platform readiness assessment

Date: 2026-12-24
Status: Readiness for consolidated review. Not authorization to start Stage 13 or production implementation.

Demonstration workspace names are fictional examples. They are not the configuration model.

## Required customer paths

| Path | Readiness | Evidence | Limit |
| --- | --- | --- | --- |
| Start from an industry template | Partially ready for review | Solution builder specification and industry template entity | Template publication rules are draft. PX-DEC-005 remains open |
| Start from an empty configuration | Partially ready for review | Empty configuration is allowed if the customer selects eligible modules | Empty start still needs entitlement and dependency checks |
| Select management systems | Partially ready for review | Canonical catalog of 47 business modules | Commercial packaging is not approved |
| Select modules and eligible submodules | Partially ready for review | A submodule cannot activate without its module | MBD-009 remains open for tenant versus business activation |
| Resolve mandatory dependencies | Partially ready for review | DEP-0001 through DEP-0095 and recorded fallbacks | Runtime enforcement is proposed, not built |
| Configure business rules | Partially ready for review | Customer configuration entity and module drafts | Industry rule editors are not technically specified for most modules |
| Configure roles and permissions | Partially ready for review | Permission codes, scopes, and five access controls | COMPANY scope remains AR-DEC-003 |
| Configure workflows | Partially ready for review | MOD-025 and versioning recommendation | Designer contract is not developer-complete |
| Add or remove eligible modules | Partially ready for review | Activation and deactivation preserve history | Deactivation behavior is specified functionally, not implemented |
| Operate multiple businesses in one tenant | Not ready for closure | Stage 7 and MBD records | MBD-001 through MBD-005 remain open. Until decided, operations stay inside one business context |

## Configuration-driven and dedicated functionality

Configuration-driven:

- Catalog publication, entitlement, template selection, module and submodule activation.
- Role, scope, and workflow assignment.
- Business settings that the module draft already treats as configuration.
- Selection of which eligible management systems a business operates.

Dedicated implementation:

- Stay, folio, kitchen, stock, payroll, and maintenance state rules.
- Industry workflows that a generic form cannot safely execute.
- Jurisdiction-dependent payroll and tax behavior.
- Room release while the inspection conflict remains open.

A configurable platform can turn an eligible module on. It does not replace that module's business logic.

## Readiness conclusion

The platform direction can describe configurable construction of a management solution across the canonical catalog. It is ready for consolidated review. It is not ready to start Stage 13, and it is not ready for production development.

Open decisions must stay visible. Fictional workspaces must not be used as the scope boundary.
