# Targeted Stage 7 amendment

Date: 2026-12-23
Status: Addendum only. The Stage 7 files remain the pre-benchmark functional baseline and are not edited.
Authority: stakeholder authorization for demonstration planning. These items are not production requirements and not approval of unresolved architecture or business rules.
No new canonical module, submodule, feature, workflow, dependency, or decision identifier is assigned.

## Records preserved

- [Stage 7 readiness report](../stage-7-reconciliation-prototype-plan/16_RECONCILIATION_AND_PROTOTYPE_READINESS_REPORT.md)
- [Stakeholder decision register](../stage-7-reconciliation-prototype-plan/12_CONSOLIDATED_STAKEHOLDER_DECISION_REGISTER.md)
- [Demonstration plan](../stage-7-reconciliation-prototype-plan/14_INTERACTIVE_PROTOTYPE_DEMONSTRATION_PLAN.md)
- [Acceptance criteria](../stage-7-reconciliation-prototype-plan/15_PROTOTYPE_FUNCTIONAL_ACCEPTANCE_CRITERIA.md)
- Historical identifiers in `workzenX-research/`

## AMD-S7-001 — Demonstration decisions

These decisions apply only to a later interactive prototype demonstration.

| Item | Demonstration treatment | Decision left open |
| --- | --- | --- |
| First operational example | Attendance-only may be the first operational example | PX-DEC-008 |
| Module activation display | Business-level module activation may be shown as a provisional configuration assumption | MBD-009, HRS-DEC-009, WFM-DEC-006 |
| Employee record | The draft minimum employee record may be used if the screen labels it as an assumption | WFM-DEC-002 |
| Unresolved operational policies | Policies may be presented as configurable alternatives | HRS-DEC-001, WFM-DEC-004, and the other configurable policies already listed in the Stage 7 register |

Each screen that uses one of these items must say that the choice is provisional.

## AMD-S7-002 — Vocabulary clarification

Affects AC-012, CCR-002, MBD-002, and MBD-003. Does not settle those decisions.

The later prototype must keep these workzenX labels distinct:

- customer
- tenant
- company
- legal entity
- business unit
- branch
- workspace

The prototype must not rename those records to Google organizational unit, Dataverse business unit, Dynamics company, SAP company code, SAP client, Power Platform environment, or BTP subaccount.

A short reviewer note may say that vendor products use similar words for different boundaries. The note is explanation. It is not a new organization model.

Whether workzenX later needs a configuration grouping that is neither a business unit nor a workspace remains part of open MBD-002 and MBD-003. It is not added as a settled record type.

## AMD-S7-003 — Refusal labels

Affects the access blueprint and AC-030. No new control is added.

When the prototype refuses an action, it should name the existing control that failed:

1. commercial entitlement
2. account activation
3. workspace membership
4. module activation
5. role-based permission

A later control still does not repair an earlier failure.

## AMD-S7-004 — Preview and activation

Affects the workspace template blueprint and AC-016.

Template or scope preview does not activate the workspace and does not create the first operational record. Activation remains a separate action. This confirms Stage 7. It does not add a deployment architecture.

## Items not amended

- Functional catalog dispositions
- Historical identifiers
- Open decision outcomes
- Jurisdiction, payment-card, and privacy gaps
- Pricing and technical architecture
- The deployed portal

## Unapproved changes

No unapproved change receives a canonical identifier. AMD-S7 identifiers are amendment labels for this addendum only.
