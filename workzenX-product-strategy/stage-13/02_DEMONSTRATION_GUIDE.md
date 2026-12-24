# Stage 13 demonstration guide

Date: 2026-12-24
Status: Interactive non-production prototype.
Production implementation, architecture approval, jurisdiction compliance, and performance claims are not authorized.

The current application is in `prototype/`. The previously tested prototype is preserved in `prototype-historical/`.

## Run

```bash
cd prototype
npm install
npm run dev
```

The development server listens on `http://127.0.0.1:43127`.

Static review export:

```bash
cd prototype
npm run build:static
python3 -m http.server 43217 --bind 127.0.0.1 --directory out
```

Browser storage uses `workzenx-prototype-v5`. Reset sample workspace restores the populated holdings.

## Default experience

The first visit opens Northline Hotel with fictional rooms, reservations, housekeeping, and maintenance. Switch business to Northline Kitchen or Northline Software. Switch role to perform the action that belongs to that role. Role switching is a simulation control, not sign-in.

Guided demonstration walks SaaS configuration, company setup, user activation, template setup, module configuration, attendance operations, and reporting.

Evidence stays behind the Evidence control so operational screens stay uncluttered.

## Priority journeys

1. SaaS catalog: Platform Superadmin publishes the catalog.
2. Company setup: accept the administrator invitation, save the company, create a business.
3. User activation: invite a person, accept the invitation. An invited account cannot operate.
4. Template setup: publish and preview a template, or start from a blank configuration.
5. Module activation: select systems, modules, and submodules, resolve dependencies, check readiness, activate.
6. Roles: assign a role only after membership and activation.
7. Attendance: clock in, clock out, correct an exception, approve time, prepare a payroll handoff. The handoff stores hours only.
8. Hospitality: create the live reservation, assign room 204, check in, check out, clean, inspect, release. Inspection and release stay separate while inspection is required.
9. Restaurant: open a check, send, prepare, take payment, close the check, then close the day. The board already contains fictional unfinished checks. Settle those checks, or record a demonstration override. An unpaid check blocks close. Offline close is refused. Sales are the menu prices of settled checks.
10. Projects and tasks: create a project, create and assign a task, complete, review, verify, complete the project.
11. Inventory: request a purchase, confirm it, receive goods. Confirmation does not change stock. Receipt increases stock when inventory is active.
12. Facility: submit a request, triage, assign, complete, verify, close. Room 204 stays restricted until Release room 204.
13. Workflow: publish, start, change the definition, complete the instance. The running instance keeps its started version.
14. Reporting and audit: reports use the current business records. Audit is scoped.
15. Isolation: Rafi Khan cannot open another business until a tenant administrator grants membership.

## What is not implemented

Documentation-only catalog modules are visible and labeled. They are not fully implemented. Folio settlement, channel publication, statutory payroll, and live payment providers are not connected.
