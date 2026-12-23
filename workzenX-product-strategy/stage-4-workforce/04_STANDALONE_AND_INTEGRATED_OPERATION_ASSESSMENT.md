# Standalone and integrated operation assessment

Date: 2026-12-23
Status: Provisional functional assessment. Not commercial packaging and not pricing.
Basis: draft dependency rules in `workzenX-research/04_module_specifications/DEPENDENCY_AND_STANDALONE_OPERATION_ANALYSIS.md` and DEP-0005, DEP-0030 through DEP-0037.

A customer is not required to activate the whole workforce set in order to use one capability.

Minimum employee record, pending confirmation: employee identifier, display name, business membership, active or inactive state.

Shared services required in every configuration: identity, roles, organization context, notifications, audit, import or export, reporting fallback, and master-data controls. These are platform services, not a workforce purchase.

## Configuration assessment

| Configuration | Minimum records | Mandatory functions | Optional integrations | What must not be required | Business-specific configuration |
| --- | --- | --- | --- | --- | --- |
| Attendance-only | Minimum employee record, or SUB-0043 if HR is also active. Clock channel. | Clock in, break, clock out, exception, correction, timesheet approval. SUB-0046 and SUB-0047. | Schedule as the expected plan. Leave. Internal or external payroll. Tasks. | MOD-032, MOD-033, MOD-034, MOD-029, MOD-023. | Clock channels, who may approve, whether a schedule is used as a reference. Break statutes stay open. |
| Scheduling-only | Minimum employee record with schedule eligibility: location or role as the business defines it. | Build, review, publish, and change shifts. Coverage confirmation. SUB-0050. | Leave conflict check. Attendance comparison. Labor forecast SUB-0051. | Attendance, leave, payroll, full HR. DEP-0034 allows publication without leave. | Publication rules, who may approve a trade, role eligibility. |
| Leave and attendance | Minimum employee record. Leave balance only if the business uses balances. | Leave request and approval. Attendance cycle. | Scheduling handoff if MOD-033 is later activated. Payroll only if leave pay must be calculated. | Payroll. DEP-0031. Scheduling. DEP-0032. | Leave types and who approves. No jurisdictional leave rule is set. |
| Integrated workforce | Employee record, schedule, time, and leave where those modules are active. | The active modules, plus the handoffs in WFM-SOL-002, WFM-SOL-003, and WFM-SOL-004. | Payroll, tasks, configurable workflows, forecast. | Purchase of every workforce module when the customer activated only some of them. | Which handoffs are enforced. A business without scheduling does not run the leave-to-shift decision. |
| Workforce with external payroll | Approved time or imported time. Pay identity fields required by the external system, once known. | Readiness check, export or handoff, audit of what was sent. | MOD-034 not required. MOD-054 and MOD-055 carry the exchange. | Internal payroll calculation, tax filing, and benefits. | Mapping of employee identity to the external payroll record. Mismatch blocks that employee’s handoff. |
| Hotel using workforce beside hospitality | Workforce records only. Hospitality modules are not designed in this stage. | The workforce configuration the hotel activated. | Later hospitality handoffs, after the hospitality tranche. Unifocus evidence is labor evidence only. | Hotel room, housekeeping, or front-office modules. | Hotel shift policies can differ from another business in the same tenant, after MBD decisions. |
| Restaurant using workforce beside restaurant operations | Workforce records only. | The workforce configuration the restaurant activated. | Later restaurant handoffs. 7shifts evidence is labor evidence only. | Restaurant order, table, or kitchen modules. | Restaurant roles and shift policies. |
| Multi-business tenant | Membership per business, once MBD-004 and MBD-005 are decided. Until then, one business context per operation. | Each business runs the modules activated for it, if MBD-009 allows business-level activation. That decision is open. | Shared reporting only with an explicit grant. MOD-056 already states business-scoped results by default. | One workforce policy for every business. One forced module set for the tenant. | Different shift, leave, and approval policies per business. Cross-business replacement stays undecided under MBD-006. |

## Commercial entitlement boundary

This stage does not set prices or packages. It sets the functional boundary that packaging must respect later:

- Attendance can be activated without scheduling, leave, payroll, or full HR.
- Scheduling can be activated without attendance or leave.
- Leave can be activated without payroll.
- External payroll does not require MOD-034.
- Shared services are not a reason to require another business module.
- MBD-009 must be decided before a rule says whether activation is sold or switched on per business, per tenant, or per package.

## Standalone usability test

A standalone configuration is usable only if the customer can finish the main cycle without opening an inactive module.

- Attendance-only: clock, correct, and approve a timesheet. WFM-MEAS-008.
- Scheduling-only: publish a shift and confirm a replacement.
- Leave and attendance: approve leave and approve time, with no schedule warning required.
- External payroll: export approved time, or see the blocking identity or approval item.

## Limits

Hotel and restaurant rows state the workforce boundary only. They are not hospitality or restaurant requirements. Jurisdiction, biometric, and contractor rules remain open under GAP-0018.
