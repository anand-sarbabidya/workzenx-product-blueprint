# workzenX simulated workspace

This is an interactive simulated application. A reviewer configures a fictional customer, activates a workspace, switches role and business, and completes operating cycles.

It is not a production system. It does not contact live identity, payment, channel, or payroll services. Open stakeholder decisions stay labeled on the screens that use them.

The stakeholder OZ Workforce HTML is an explanatory reference only. This interface is original.

## Run locally

```bash
cd prototype
npm install
npm run dev
```

The development server listens on `http://127.0.0.1:43127`.

## Suggested first path

1. As Platform Superadmin, publish the catalog and the attendance-only template.
2. Register Northline Holdings and invite the administrator.
3. Switch to the tenant administrator. Configuration stays blocked until the invitation is accepted.
4. Save the company profile and create the attendance business. The workspace is still Draft.
5. Invite the employee, preview the published template, add the minimum employee record, and activate the workspace.
6. Assign operational roles, then clock in, clock out, and approve the timesheet.

Reset simulation restores the starting records.

## Scope

The priority journey is SaaS configuration, company setup, user activation, workspace template setup, module configuration, workspace activation, and the first attendance cycle.

Later screens cover leave, tasks, hotel arrival and checkout, restaurant settlement, inventory receipt, maintenance, workflow version, and business switching.

Documentation-only and future items stay in the catalog. They are not given fake operating cycles.
