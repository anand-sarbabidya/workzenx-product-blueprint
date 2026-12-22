# Multi-business demonstration use cases

Status: Draft Phase 5 demonstrations. Stakeholder assumptions remain unresolved.

Presentation priority: one tenant may operate multiple business types; each business may run multiple workflow definitions and instances; stages, task types, responsibilities, permissions, and approval policies are business-specific; tenant commercial entitlement is distinct from business module activation; employees may belong to multiple businesses with scoped roles; cross-business access requires an explicit grant; shared and business-specific master data remain subject to proposed MBD-005; consolidated reporting requires authorization; workflow templates are published and versioned separately from running instances.

MBD-001 through MBD-010 remain proposed stakeholder decisions. Scenario diagrams WF-00152 and WF-00153 follow this demonstration text. Scenario E returns consolidated results only when the proposed consolidated grant is present, and refuses unauthorized consolidation.

## Scenario A hotel and software company task differences

Show one tenant running Task Management for a hotel and a software company with different rules.

Normal flow: Configure hotel task types such as guest follow-up and software task types such as defect and delivery work. Publish a hotel workflow with duty-manager approval and a software workflow with lead review. Create one task in each business. Each task follows only its business statuses and approval rules. Business reports show only that business.

Unresolved assumption: Task-type ownership is assumed to be business-specific. That assumption is not an approved architecture decision.

See [UC-00011](demonstrations/UC-00011.md).

## Scenario B employee across two businesses

Show attendance attribution, task assignment, business context, and authorization for one employee in two businesses.

Normal flow: The employee signs in and selects the hotel business. The clock event is attributed to the hotel. The employee cannot approve hotel attendance because the hotel role is employee. The employee switches to the software company, where the role is task manager, and assigns a task there. A hotel task assignment is refused unless a cross-business grant exists.

Unresolved assumption: The employee selects business context at sign-in or at the start of the action. The selection method is not approved architecture.

See [UC-00012](demonstrations/UC-00012.md).

## Scenario C attendance without PMS payroll or tasks

Operate Attendance Management alone.

Normal flow: Onboard the tenant and one business. Record attendance entitlement and activate attendance. Import minimum employee records. Configure policy. Employees clock in and out. The manager reviews attendance and produces the attendance report.

Unresolved assumption: The minimum employee field list is a working assumption pending stakeholder confirmation.

See [UC-00013](demonstrations/UC-00013.md).

## Scenario D task management with different workflow templates

Configure different workflow templates for each business that uses Task Management.

Normal flow: Create a workflow template for the first business and a different template for the second. Customize stages and approvals. Publish version 1 of each. Execute a task in each business. Publish version 2 in the first business and confirm the running task stays on version 1. Produce a business-level task report.

Unresolved assumption: Template customization authority may be tenant-level or business-level. That authority split is unresolved.

See [UC-00014](demonstrations/UC-00014.md).

## Scenario E consolidated and business-level reporting

Show consolidated reporting for an authorized parent-level manager and business-only reporting for a business manager.

Normal flow: The parent-level manager opens the consolidated report and sees both permitted businesses. The business-level manager opens the same report type and sees only the permitted business. The business-level manager's request for the other business is refused.

Unresolved assumption: Consolidated access is assumed to be an explicit tenant grant, not an automatic parent-company right. MBD reporting directions remain proposed.

See [UC-00015](demonstrations/UC-00015.md).
