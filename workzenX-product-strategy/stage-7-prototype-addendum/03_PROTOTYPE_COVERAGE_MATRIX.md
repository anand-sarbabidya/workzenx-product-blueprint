# Authoritative prototype coverage matrix

Date: 2026-12-23
Status: Authoritative coverage for the interactive prototype. Simulation is claimed only after the named path is implemented.
This matrix reconciles the Stage 7 scenario catalog, the demonstration plan, the scope backlog, and the acceptance criteria. Those source files are not rewritten.

Implementation status in this matrix starts as authorized. The prototype completion record updates status only for paths that actually run.

## Classification rule

| Class | Meaning |
| --- | --- |
| Interactive priority | The reviewer can start, act, see the transition, meet the exception, recover, and reach the business outcome |
| Documentation-only | Visible in the catalog with identifiers and status. No operating cycle is simulated |
| Future demonstration | Specified enough to plan later. Not given a fake cycle |
| Research backlog | Retained capability. Detailed specification waits |
| Open business decision | Visible as open. Not simulated as a settled rule |

## Failed housekeeping inspection

The sources disagreed.

- The demonstration plan requires demonstration 12 to show “Failed inspection returns to cleaning.”
- The scope backlog lists failed room inspection as a future demonstration.
- RX-SCN-010 includes failed inspection as an exception, with recovery “Return the room to cleaning.”
- AC-044 requires only that checkout does not release the room. AC-045 covers not-ready arrival policy.

Authoritative classification for this prototype:

- Checkout, dirty, clean, and release remain interactive priority under RX-SCN-010 and AC-044.
- When the property policy requires inspection, a failed inspection returns the room to cleaning and does not offer the room for arrival. That exception and recovery are part of the interactive checkout path, because demonstration 12 requires them.
- Inspection remains a property setting under open HRS-DEC-003. The prototype does not approve inspection as mandatory.
- A fuller inspection workflow, beyond fail-and-return-to-cleaning, stays a future demonstration.

The backlog sentence that lists failed room inspection only as a later demonstration is superseded for this limited recovery path. It remains accurate for any inspection procedure beyond that path.

## Interactive priority scenarios

Each row must show starting state, actor, action, transition, exception, recovery, and business outcome in the running prototype before coverage is claimed.

| ID | Demo | Starting state | Actor | Action | Transition | Exception | Recovery | Business outcome | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RX-SCN-001 | 1 | Unpublished catalog | Platform Superadmin | Publish catalog and template | Draft to published | Draft offered to customer | Withdraw draft | Customer may be entitled from a published catalog | AC-010, AC-011 |
| RX-SCN-002 | 2, 3, 4 | Published catalog | Superadmin, then Active administrator | Register customer, activate administrator, create business unit | Pending and Provisioning to business unit configured | Disabled customer. Invited administrator configures. Missing business type | Restore customer. Accept invitation. Set business type | Business unit ready for configuration. No operational module yet | AC-012, AC-013, AC-014, AC-015 |
| RX-SCN-003 | 5 | Active administrator. Workspace may still be Draft | Administrator and invited person | Invite, activate account, record memberships | Invited to Active. Workspace membership Pending | Invited person clocks. Role points at inactive module. Other business | Activate account. Remove invalid role. Keep businesses separate | Account can be Active before operation is allowed | AC-030, AC-031 |
| RX-SCN-004 | 6 | Business type set. Workspace not Active | Administrator | Preview published template | Empty to Previewed | Draft template. Preview treated as activation | Return to preview | Starting configuration exists. No operational records | AC-011, AC-016 |
| RX-SCN-005 | 6 | Previewed or empty start | Administrator | Select modules, resolve dependencies, enter master data, activate | Configuring, Blocked, Ready, Active | Unentitled module. Missing mandatory dependency. Missing master data | Add the missing item or leave unactivated | Active workspace lists only activated modules | AC-017, AC-018, AC-019, AC-020 |
| RX-SCN-006 | 7 | Attendance workspace Active | Employee, approver if configured | Clock in and clock out | In progress to recorded | Suspended user. Unresolved exception | Restore access or correct the exception | Attendance cycle finishes without unrelated modules | AC-021, AC-022 |
| Access refusals | 8 | Active workspace | Reviewer under each control | Repeat an operational action | Refusal names the failed control | Inactive account, unentitled module, inactive module, wrong business, missing dependency, missing role | Restore the named control | No refusal is silent | AC-030 to AC-036 |
| RX-SCN-007 | 9 | Leave active. Scheduling off, then on | Employee and approver | Submit and decide leave. Shift decision only if scheduling is active | Pending to approved or declined | Undecided overlap. Ineligible replacement | Decline leave or choose another person | Leave finishes alone. Shift rule stays provisional | AC-041, AC-042 |
| RX-SCN-008 | 10 | Tasks active | Creator and assignee | Assign and complete | Open to complete | Assignee from another business. Tasks inactive | Reassign to an eligible member | Work has an owner and a result | AC-043 |
| RX-SCN-009 | 11 | Hotel workspace Active | Front desk | Reserve, assign, check in | Confirmed to in house | No room. Not-ready room | Reassign, wait, or use the labeled policy | Guest in house, or arrival blocked with a named reason | AC-045 |
| RX-SCN-010 | 12 | Stay in house | Front desk, housekeeper, inspector if enabled | Check out, clean, inspect if required, release | Checked out, dirty, clean, ready | Checkout treated as release. Failed inspection when inspection is on | Return to cleaning. Do not offer the room | Room available only after the ready-state rule | AC-044 |
| RX-SCN-011 | 13 | Outlet and item. POS active | Server and kitchen if active | Add, send, prepare, pay | Open to paid or still open | Failed payment. Unpaid close | Retry or keep open | Sale settled, or visibly open | AC-046 |
| RX-SCN-012 | 14 | Stock item and location | Stock user and buyer | Count, confirm order, receive | On hand to ordered to received | Confirmation treated as stock | Receive later | On-hand quantity explained. Confirmation does not increase stock | AC-047 |
| RX-SCN-013 | 15 | Work order open | Maintenance and verifier | Complete and verify | Open to verified | Completion treated as release | Keep restriction until verification | Item usable, or still restricted | AC-048 |
| RX-SCN-014 | 16 | Tasks active. Workflows if selected | Designer and assignee | Complete a task. Run a published instance | Instance stays on started version | Definition changed while running. Workflows inactive | Continue basic tasks, or keep the started version | Work completes under the selected configuration | AC-038 |
| RX-SCN-015 | 17 | One tenant, separate businesses | Tenant administrator | Switch business | Current workspace modules replace the previous set | Hotel screen shows another business. Cross-business room charge | Return to current workspace. Refuse the charge | Each business operates inside its own configuration | AC-049, AC-050 |

## Documentation-only capabilities

These stay in the catalog browser. They are not given operating cycles.

- MOD-007 channel operations beyond a pending external result.
- MOD-019 dining reservations.
- MOD-029 full HR beyond the minimum employee record.
- MOD-034 payroll, except a visible readiness boundary if one is shown as specification.
- MOD-036 accounting documents.
- MOD-013 CRM profiles.
- MOD-039 and MOD-058 as provider or payment-management records. Local check payment is the POS fallback, not a MOD-039 cycle.
- Shared services MOD-052, MOD-054, MOD-055, MOD-056, and MOD-059, shown as supporting services.
- Submodules and features whose scenario is not in the interactive set.

## Future demonstrations

- Scheduling-only publication and replacement, if not included in the leave demonstration.
- Payroll handoff block.
- Multi-location attendance readiness.
- Hotel night audit and folio close. HRS-DEC-004 remains open.
- Restaurant close of day. HRS-DEC-005 remains open.
- Housekeeping inspection procedure beyond the failed-inspection recovery required by demonstration 12.
- Existing customer adding a business or module.
- Suspension versus deactivation with unresolved ownership.

## Research backlog

Modules deferred in the crosswalk remain backlog: MOD-008 through MOD-012, MOD-014 through MOD-016, MOD-020 through MOD-022, MOD-028, MOD-030, MOD-035, MOD-036, MOD-040, MOD-043 through MOD-047.

Also deferred: recipe depletion from sales, restaurant equipment maintenance procedure, delivery dispatch, detailed POS tender profile, Asana assignment procedure depth, and accounting invoice posting.

## Open business decisions

MBD-001 through MBD-010, HRS-DEC-001 through HRS-DEC-012, WFM-DEC-001 through WFM-DEC-012, PX-DEC-001 through PX-DEC-008, GAP-0003, GAP-0018, and GAP-0020 remain open. The prototype may show configurable alternatives. It must label them and must not mark one alternative as approved.

## Simulation claim rule

A scenario is interactive only when the running application changes fictional record state through the path in this matrix. A catalog page, a plan, or a disabled control is not simulation coverage.
