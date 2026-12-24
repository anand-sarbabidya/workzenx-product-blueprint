# Stage 13 demonstration contracts

Date: 2026-12-24
Status: Scoped prototype preparation. Not a new research phase. Not production architecture.
The historical prototype is preserved in `prototype-historical/`. Stage 13 continues in `prototype/`.

These contracts reuse the existing module drafts, dependency register, and Stage 5 restaurant close research. Open decisions stay open. Demonstration assumptions are labeled and do not approve stakeholder policy.

## Demonstration assumptions

- One fictional tenant, Northline Holdings, may contain independent businesses.
- Module activation is demonstrated at business level. MBD-009 remains open.
- Cross-business access is refused unless a tenant administrator grants explicit membership. MBD-004 remains open.
- When inspection is required, inspection and room release are separate actions. HRS-DEC-003 remains open.
- Payment and payroll handoff are simulated. No statutory payroll or tax rule is invented.
- Restaurant close of day is a researched operation. RM-JRN-007, RM-SOL-002, and HR-SRC-019 describe close requirements, excluded open checks, and a recorded override. HRS-DEC-005 remains open. The prototype shows the override as a demonstration assumption and does not approve it.

## Restaurant daily close

Owner: MOD-018. Reports through MOD-056. Attendance is required only when the business configured clock-out and MOD-031 is active.

| Item | Contract |
| --- | --- |
| Start | Manager opens close of day for the current restaurant business |
| Fields | Business date, open check count, paid sales, excluded check IDs, override reason, actor |
| States | Open checks remain, close ready, closed, closed with demonstration override |
| Permission | Manager role on the current business |
| Validation | Close without override is refused while a check is unpaid or still open |
| Override | Demonstration assumption only. Reason is required. Excluded checks stay visible. HRS-DEC-005 is not approved |
| Offline | A simulated offline close is refused and the day stays open |
| Inventory | If MOD-042 is active, a paid check reduces the linked stock item once. If inventory is inactive, settlement still completes |
| Historical checks | Unpaid fictional checks on the board block close until they are settled or excluded by the demonstration override |
| Outcome | Close report lists menu-price sales from settled checks and any excluded checks |

## Other priority journeys

| Journey | Start | Required actions | Refusal examples | Outcome |
| --- | --- | --- | --- | --- |
| SaaS catalog | Unpublished catalog | Publish catalog | Non-superadmin publish | Catalog published |
| Company setup | Registered customer | Accept invitation, save company, create business | Invited administrator configures | Business draft exists |
| User activation | Invited user | Accept invitation | Invited user clocks in | Account active |
| Template setup | Draft template | Publish, preview | Draft template applied | Preview does not create operations |
| Module activation | Selected modules | Resolve dependencies, readiness, activate | Missing mandatory dependency | Workspace active |
| Roles | Active member | Assign role | Role without membership | Role held on that business |
| Attendance | Active attendance module | Clock, correct, approve, payroll handoff | Duplicate clock, rejected correction | Time record preserved; payroll packet has hours only |
| Hospitality | Reservation | Assign, check in, check out, clean, inspect, release | Check-in without room; release before inspection when required | Room ready only after release |
| Restaurant service | Open check | Send, prepare, pay, close check, close day | Failed payment close; unpaid day close | Check closed; day report stored |
| Project and task | Create project | Define task, assign, execute, review, verify, complete | Assign before create; outsider assignee | Project completed after verification |
| Inventory | Purchase request | Confirm, receive | Confirm does not change stock; repeat receipt | Stock increases only on receipt when inventory is active |
| Facility | Service request | Triage, assign, execute, verify, close | Verify before completion | Work closed; room release remains separate |
| Workflow | Published definition | Start, edit definition, complete | Restart while running | Instance keeps started version |
| Reporting and audit | Completed operations | Open scoped report and audit | Other business audit hidden | Metrics match simulated records |
| Isolation | Two businesses | Switch business; refuse or grant membership | Rafi Khan without membership | Records stay in the owning business |

## Catalog boundary

The canonical catalog remains 10 domains, 59 modules, 86 submodules, and 443 features. Interactive demonstration covers the journeys above. Other modules remain visible as documentation-only, future, research backlog, or decision-blocked. They are not presented as implemented.
