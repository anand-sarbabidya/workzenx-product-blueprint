# Configurable SaaS onboarding journey

Date: 2026-12-24
Status: Journey contract for review. Not implementation.

This journey sequences foundation contracts. It does not create a second behavior for those features. Demonstration workspaces do not define product scope.

## Sequence

1. Platform publishes catalog items. S14A-CAP-001.
2. Platform records customer entitlement. FEAT-00219.
3. Platform onboards the tenant and invites the first administrator. FEAT-00216, FEAT-00115, FEAT-00218.
4. The first administrator activates and signs in. FEAT-00096.
5. The administrator creates a business and sites. FEAT-00217, FEAT-00231.
6. The administrator chooses a published template or an empty start. S14A-CAP-002.
7. The solution builder checks entitlement, dependencies, and master data. S14A-CAP-003.
8. Entitled modules and their submodules are activated for the business. FEAT-00220, S14A-CAP-004.
9. The administrator invites users and assigns business roles. FEAT-00218, FEAT-00222.
10. The business performs its first operational command, such as attendance clock, task create, reservation create, or check open.

## Refusals that keep the journey honest

- A draft catalog item cannot be entitled.
- A draft template cannot be applied.
- A submodule cannot be activated without its module.
- Attendance can be activated without payroll.
- An invited user cannot perform the first operational command.
- A company administrator cannot provision another tenant.
- An empty workspace cannot activate until readiness checks pass.
- Demonstration tenant names, sample properties, and prototype screens do not add or remove canonical modules.

## Open decisions that the journey does not close

MBD-001, MBD-002, MBD-007, MBD-009, MBD-010, PX-DEC-001, PX-DEC-006, AR-DEC-003, AR-DEC-004.

## Acceptance

An attendance-only onboarding can reach a successful clock event without activating hotel, restaurant, payroll, or task modules. A hotel onboarding cannot check in a guest before reservation, room, and front-desk modules are entitled and active.
