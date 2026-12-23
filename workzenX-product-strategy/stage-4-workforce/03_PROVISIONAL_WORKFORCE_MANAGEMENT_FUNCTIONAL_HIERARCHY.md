# Provisional Workforce Management functional hierarchy

Date: 2026-12-23
Status: Provisional. Not a taxonomy change. Reconciliation with later industry research is still required.
Canonical baseline: modules and submodules in `workzenX-research/` are referenced and not modified.

No name in the Stage 4 request is introduced as a new canonical module.

## Ownership decision

| Requested capability | Decision | Canonical owner | Why |
| --- | --- | --- | --- |
| Employee Management | Existing module. Not a new module. | MOD-029 Human resource and employee management. SUB-0043 holds employee records and membership. | Full HR remains optional for attendance, leave, and scheduling. DEP-0005 and DEP-0030 allow a minimum local employee record. |
| Attendance Management | Existing module. | MOD-031 Attendance and time management. | Already owns clocking, time-card review, and timesheet approval. |
| Leave Management | Existing module. | MOD-032 Leave management. | Already owns requests, balances, and approval. |
| Workforce Scheduling | Existing module. | MOD-033 Workforce scheduling. | Already owns planning, publication, and labor forecast. |
| Shift Management | Not a new module. | Operating behavior inside MOD-033, mainly SUB-0050 shift planning and publication. | Coverage, open shifts, and confirmation are schedule states. A separate module would duplicate publication. |
| Timesheet Management | Not a new module. | SUB-0047 Time-card and timesheet approval, inside MOD-031. | Timesheet approval is already the attendance approval submodule. |
| Task and Assignment Management | Existing separate module. Optional handoff. | MOD-023 Task management. | Tasks can operate without attendance. Workforce scheduling must not absorb task management. |
| Payroll Management | Existing module. | MOD-034 Payroll management. SUB-0052 and SUB-0053. | Used only when payroll is activated. |
| Payroll Integration | Not a module. | Handoff through MOD-054 and MOD-055 when payroll is external. MOD-034 when payroll is internal. | DEP-0036 and DEP-0037 already allow payroll to run from imported time. |
| Approval Management | Not a new module. | Approval stays with the owning submodule: SUB-0044, SUB-0047, SUB-0049, and schedule confirmation in SUB-0050. Shared execution may use MOD-051. Permissions use MOD-049. | A single approval module would separate the decision from the record it changes. |
| Workforce Reporting | Not a new module. | MOD-056 Reporting services, with business lists as the fallback already stated for attendance. | Reporting is a shared service in the baseline. |
| Configurable Workflow Management | Existing module, optional. | MOD-025 designs and versions workflows. MOD-051 executes shared workflow steps. | Default workforce paths must work without requiring MOD-025. DEP-0009 already uses that pattern for tasks. |

## Provisional hierarchy

```text
Workforce management
├── MOD-029 Human resource and employee management          optional for standalone attendance
│   ├── SUB-0043 Employee records and organization membership
│   └── SUB-0044 HR approvals and self-service
├── MOD-031 Attendance and time management                 standalone candidate
│   ├── SUB-0046 Clock events
│   └── SUB-0047 Time-card and timesheet approval
├── MOD-032 Leave management                               standalone candidate
│   ├── SUB-0048 Leave requests and balances
│   └── SUB-0049 Leave approval
├── MOD-033 Workforce scheduling                           standalone candidate
│   ├── SUB-0050 Shift planning and publication
│   │   └── coverage and replacement confirmation          function, not a new submodule yet
│   └── SUB-0051 Labor forecast                            optional planning aid
├── MOD-034 Payroll management                             optional
│   ├── SUB-0052 Regular and multi-location payroll
│   └── SUB-0053 Off-cycle payroll
└── Optional connections
    ├── MOD-023 Task management
    ├── MOD-025 Configurable workflow management
    └── External payroll through MOD-054 and MOD-055
```

Shared services required by any activated workforce module: MOD-048, MOD-049, MOD-050, MOD-052, MOD-053, MOD-055, MOD-056, MOD-057. MOD-059 remains optional, with web operation as the fallback.

## Minimum employee record

When MOD-029 is not activated, the draft minimum remains: employee identifier, display name, business membership, and active or inactive state. This draft is still pending stakeholder confirmation. It is enough to clock, request leave, or be scheduled only after the stakeholder confirms the fields. Contact fields stay optional for clocking.

## Controlled change recommendations

These are recommendations for a later taxonomy review. They are not applied to the baseline.

| ID | Recommendation | Reason | Decision needed |
| --- | --- | --- | --- |
| WFM-CCR-001 | Keep shift coverage inside SUB-0050. Do not add a Shift Management module. | Coverage is a publication and assignment state. | Confirm that coverage does not need its own submodule. |
| WFM-CCR-002 | Keep timesheet approval inside SUB-0047. Do not add a Timesheet Management module. | The baseline already names this submodule. | None for hierarchy. Behavior remains provisional. |
| WFM-CCR-003 | Do not add Approval Management. Record approval ownership on the existing approval submodules. | Each decision changes a leave, time, or shift record. | Whether MOD-025 may later configure those approval paths. |
| WFM-CCR-004 | Do not add Workforce Reporting. Use MOD-056. | Reporting is already a shared service. | Which workforce reports are mandatory for standalone use. |
| WFM-CCR-005 | Treat external payroll as an integration boundary, not as a module. | Customers can activate attendance without MOD-034. | System of record when both internal and external payroll exist. |
| WFM-CCR-006 | Confirm the minimum employee record before any standalone rule is approved. | DEP-0005 depends on it. | Field list, privacy, and retention. GAP-0018 and GAP-0020 stay open. |
| WFM-CCR-007 | Do not add labor forecast as a required part of scheduling-only use. | SUB-0051 is a planning aid. Stage 3 found one unsuitable auto-schedule account, not a required forecast engine. | Whether forecast stays optional in the first workforce scope. |

## Relationships

- MOD-031 can use MOD-033 as the expected plan. Scheduling is not required for attendance. WFM-SCN-010 and DEP practice in the standalone analysis.
- MOD-032 stores approved leave when MOD-033 is absent. DEP-0032.
- MOD-033 can publish shifts when MOD-032 is absent. DEP-0034.
- MOD-034 can run from imported time when attendance or leave is absent. DEP-0036 and DEP-0037.
- MOD-023 may later read schedule or clock state. That handoff is not in the priority workforce scope.
- MOD-025 is not required to approve time, leave, or a replacement.

## What this hierarchy does not do

It does not approve commercial packages, module prices, or a technical architecture. It does not decide MBD-009, which asks whether activation is per business, per tenant, or per package.
