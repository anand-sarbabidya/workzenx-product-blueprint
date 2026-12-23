# Prototype functional acceptance criteria

Date: 2026-12-23
Status: Criteria for the future interactive prototype. Not criteria for a production system.
The prototype is not built in this tranche.

## Simulation boundary

| ID | Criterion |
| --- | --- |
| AC-001 | The prototype behaves as a simulated application. Reviewer actions change fictional record states |
| AC-002 | All people, companies, rooms, checks, and stock records are fictional |
| AC-003 | No live payment, channel, identity, or payroll system is contacted |
| AC-004 | Simulation limits are visible without opening a help document |
| AC-005 | The interface does not copy the stakeholder reference design, labels, or sample workflows |

## Configuration and onboarding

| ID | Criterion |
| --- | --- |
| AC-010 | Platform Superadmin can publish a catalog entry and a template version |
| AC-011 | A draft template cannot be selected by a customer |
| AC-012 | Customer, tenant, company, legal entity, business unit, branch, and workspace are shown as different record types |
| AC-013 | An invited administrator cannot configure the workspace |
| AC-014 | The administrator can create more than one business type in one tenant |
| AC-015 | A branch cannot be created as an independent legal entity |
| AC-016 | Template preview does not activate the workspace or create operational records |
| AC-017 | An unentitled module cannot be selected |
| AC-018 | A missing mandatory dependency blocks activation and names the dependency |
| AC-019 | Missing required master data blocks activation |
| AC-020 | An Active workspace shows only its activated modules as operations |
| AC-021 | An attendance-only workspace completes clock-in and clock-out without hospitality, restaurant, payroll, or project modules |
| AC-022 | Inactive modules do not appear as available operational functions |
| AC-023 | The wider catalog remains visible as specification, marked with its coverage class |

## Access controls

| ID | Criterion |
| --- | --- |
| AC-030 | Entitlement, account activation, workspace membership, module activation, and role permission are shown as separate controls |
| AC-031 | An inactive, invited, suspended, or deactivated account cannot perform an operational action |
| AC-032 | An unentitled module cannot be operated |
| AC-033 | An entitled but inactive module does not offer operational actions |
| AC-034 | A user from another business unit cannot open the current business records unless membership in that business is shown, and cross-business membership is not assumed |
| AC-035 | An inactive required dependency blocks the dependent action and names the dependency |
| AC-036 | A member without the required role cannot perform the action |
| AC-037 | Deactivating a module stops new work and leaves existing records available to an authorized reviewer |
| AC-038 | Changing a workflow definition does not change a running instance |

## Operating scenarios

| ID | Criterion |
| --- | --- |
| AC-040 | Each interactive scenario shows trigger, actor, state, next action, block, recovery, and business outcome |
| AC-041 | Leave can be approved when scheduling is inactive |
| AC-042 | If scheduling is active, any leave-to-shift rule is labeled as a provisional policy |
| AC-043 | A task can be completed by an eligible member of the same business |
| AC-044 | Hotel checkout does not release the room |
| AC-045 | A not-ready arrival shows the property policy without presenting one open decision as approved |
| AC-046 | A restaurant check cannot close on a failed payment |
| AC-047 | Purchase confirmation does not increase stock |
| AC-048 | Maintenance completion does not by itself release a hotel room |
| AC-049 | Switching business replaces the operational modules with the selected business configuration |
| AC-050 | A cross-business room charge is refused while that decision remains open |

## Explanation and review

| ID | Criterion |
| --- | --- |
| AC-060 | Source references open on demand and return the reviewer to the operation |
| AC-061 | A business-problem explanation distinguishes verified research, proposed workzenX behavior, and open decisions |
| AC-062 | Provisional demonstration assumptions are labeled on the screen that uses them |
| AC-063 | Reports and audit examples use the fictional records of the current business |
| AC-064 | Desktop and mobile layouts keep the current business, role, and next action usable |
| AC-065 | Management, analyst, QA, and developer readers can find the operational path without reading the research portal first |

## Not acceptance criteria for this prototype

- Production security, performance, or availability.
- Database or API correctness.
- Pricing, tax, or jurisdiction compliance.
- Completion of backlog modules.
