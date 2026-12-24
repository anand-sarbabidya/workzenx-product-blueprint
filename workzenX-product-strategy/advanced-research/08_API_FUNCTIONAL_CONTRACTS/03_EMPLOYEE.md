# Create or update employee

Purpose: maintain the workforce record used by attendance, tasks, and site operations.
Actor: HR / Workforce Admin. Permission `workforce.employee.create` or `workforce.employee.update`. Scope COMPANY/SITE.
Required fields: `employee_no`, `first_name`, `employment_type`, `employment_status`.
Validation: employee number unique in the tenant; names maximum 100; department belongs to the tenant or site; team belongs to department when configured; manager is not self and does not create a cycle; termination date does not precede hire date; attendance required defaults to true.
State: status changes that the PDF marks as workflow use an explicit action rather than an ordinary edit.
Errors: 422, 403, 409.
Idempotency: create key prevents duplicate employees on retry.
Audit: identity, employment status, site, department, team, and manager changes.
Note: WFM-DEC-002 remains open. This contract preserves the PDF fields and does not reduce them to the draft minimum.
