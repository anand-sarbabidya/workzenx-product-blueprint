# Multi-business demonstration use cases

Status: Draft Phase 5 demonstrations. Stakeholder assumptions remain unresolved.

## Scenario A

One tenant operates a hotel and a software company. Both use Task Management. Hotel task types may include guest follow-up. Software-company task types may include defect and delivery work. Statuses, approval rules, and workflows differ by business. Unresolved assumption: task-type ownership is business-specific. See UC-00011.

## Scenario B

One employee works in two businesses with different roles. Attendance is attributed to the business selected for the clock event. A task assignment uses the role for that business. Authorization refuses the other business unless a grant exists. Unresolved assumption: the employee selects business context at sign-in or at the start of the action. See UC-00012.

## Scenario C

A customer purchases only Attendance Management. The tenant is provisioned, one business is created, attendance is activated, minimum employee records are imported, clock events are recorded, a manager reviews attendance, and reports are produced. Hotel PMS, payroll, and task management are not required. Unresolved assumption: minimum employee fields are sufficient without HRM. See UC-00013.

## Scenario D

A customer purchases Task Management for multiple businesses and configures a different workflow template for each business. Each template is versioned and published. Tasks execute under the business workflow. Reports stay inside the permitted business unless consolidated access is granted. Unresolved assumption: template customization authority may be tenant-level or business-level. See UC-00014.

## Scenario E

A parent-level manager views consolidated reports across businesses. A business-level manager sees only the permitted business. Unresolved assumption: consolidated access is an explicit tenant grant, not an automatic parent-company right. See UC-00015.
