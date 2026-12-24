# Configurable solution architecture

Date: 2026-12-24
Status: Proposed. Not approved.

## Catalog, entitlement, and activation

```mermaid
flowchart LR
  Publish[Platform publishes catalog] --> Entitle[Tenant receives entitlement]
  Entitle --> Choose[Business selects modules]
  Choose --> Depend{Mandatory dependency active?}
  Depend -->|no| Refuse[Activation refused and missing module named]
  Depend -->|yes| Active[Module active for that business]
  Active --> Sub[Eligible submodule follows parent module]
```

Publication, entitlement, and activation are separate records. A tenant cannot activate an unpublished module. A template may preselect modules and does not activate a module whose mandatory dependency is missing. Empty configuration is valid and leaves no business module active.

Submodule activation follows the parent module. Deactivation stops new transactions. Existing authorized records remain readable.

## Solution builder

An administrator selects modules for one business. One customer is not required to buy the full suite. Attendance without payroll, tasks without configurable workflow, and checkout without folio remain valid where the dependency baseline marks the dependency optional.

MBD-007 template authority and MBD-009 activation scope remain open. MBD-010 industry defaults remain optional templates. PX-DEC-006 remains open for template content.

## Configuration versus activation

Changing a screen control does not activate a module. A control for an inactive module is stored only when the owning module allows pre-activation setup. Otherwise the write is refused.
