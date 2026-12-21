# Functional taxonomy rules

Status: Approved under DEC-013, DEC-021
Date: 2026-12-21

This structure describes what the software does. It is independent of commercial packaging.

## Hierarchy

| Level | Class | Definition |
| --- | --- | --- |
| 0 | Ecosystem | The complete workzenX functional family and shared platform |
| 1 | Business domain | A business area that can contain multiple functional modules |
| 2 | Functional module | A coherent functional area with users, records, and processes |
| 3 | Submodule | A distinct business-process area inside a functional module |
| 4 | Feature | A user- or system-visible capability |
| 5 | Functional requirement | A testable statement of required behavior |

## Cross-cutting linked entities

These are independently identifiable and may link to multiple functional branches:

- Business rules
- Workflows
- Use cases
- Roles and permissions
- Integration requirements
- Acceptance criteria
- Reports
- KPIs

Do not force these into a single rigid parent when they apply across branches. Record canonical ownership where one owner exists, and explicit links where multiple apply.

## Special functional placements

| Placement | Rule |
| --- | --- |
| Shared platform service | Receives canonical functional placement under the platform domain or equivalent. Not omitted because it is not sold alone. |
| Dependent functional component | Placed under its owning functional module or suite process area. Still specified with workflows, use cases, security, and integrations as applicable. |
| External integration capability | Represented as an integration requirement linked to the functional owners that depend on it. |

## Rules

1. Functional placement does not depend solely on whether the capability is independently sold.
2. Standalone commercial viability is assessed in the commercial structure, not by renaming the functional hierarchy.
3. Every capability has one canonical functional owner.
4. Illustrative examples remain provisional until research supports them.
5. Final taxonomy is established in Phase 3, after competitor capability discovery and normalization.
