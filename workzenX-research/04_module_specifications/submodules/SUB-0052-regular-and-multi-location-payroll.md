# SUB-0052 Regular and multi-location payroll

Status: Tranche 2 specification draft. Not implementation-ready.
Parent module: MOD-034 Payroll management

## Feature inventory

- FEAT-00029 Run payroll across locations (VERIFIED). FR-000091: The system shall run payroll across the locations included in the payroll scope.
- FEAT-00080 Run a regular payroll from time records (PARTIALLY VERIFIED). FR-000099: The system shall run a regular payroll from available time records.
- FEAT-00249 Configure payroll calculation inputs (PROPOSED). FR-000123: The system shall calculate payroll from configured inputs. Statutory formulas are not fixed by this draft.
- FEAT-00250 Record unresolved jurisdiction payroll obligations (PROPOSED). FR-000124: The system shall record jurisdiction payroll obligations as unresolved localization requirements until evidence confirms them.
- FEAT-00251 Run payroll from imported time without leave management (PROPOSED). FR-000125: The system shall allow payroll to use imported time when leave management is not purchased.

Evidence-supported, partially evidenced, and proposed features remain distinguishable. A proposed feature is a specified requirement, not verified competitor behavior.

## Functional requirements

- FR-000091 (VERIFIED): The system shall run payroll across the locations included in the payroll scope.
- FR-000099 (PARTIALLY VERIFIED): The system shall run a regular payroll from available time records.
- FR-000123 (PROPOSED): The system shall calculate payroll from configured inputs. Statutory formulas are not fixed by this draft.
- FR-000124 (PROPOSED): The system shall record jurisdiction payroll obligations as unresolved localization requirements until evidence confirms them.
- FR-000125 (PROPOSED): The system shall allow payroll to use imported time when leave management is not purchased.

## User roles and actors

Payroll administrator selects authorized locations, loads or imports time, applies configured calculation inputs, reviews unresolved jurisdiction items, and completes the regular run.

## Required master data

Business, authorized locations, employee pay inputs, time records, calculation configuration, and payroll run.

## Preconditions and triggers

- Preconditions: Payroll is active. Leave management is optional. Attendance may be absent when time is imported.
- Trigger: The administrator starts a regular or multi-location payroll run.

## Inputs and outputs

- Inputs: Authorized locations, time records or imported time, and configured calculation inputs.
- Outputs: Payroll run result, missing-time exceptions, and unresolved jurisdiction items.

## Processing rules

Include only authorized locations. Use available time and do not invent missing time. Calculate from configured inputs. Record jurisdiction obligations as unresolved until evidence confirms them.

## Statuses and transitions

Draft run, calculated, reviewed, or completed.

## Validation requirements

A location outside the authorized scope is excluded. Missing time is reported. A statutory formula is not applied as an approved rule.

## Configuration requirements

Calculation inputs, pay elements, and location scope are configuration. Tax and contribution formulas remain unresolved.

## Permissions

Payroll administrator runs payroll for authorized locations only.

## Approval and rejection rules

Completion requires the administrator's review of the run. This draft does not invent a statutory approval chain.

## Notifications

Notify the reviewer when a run is ready. Notify the administrator of missing time.

## Exceptions and error scenarios

Unauthorized location, missing time, absent calculation inputs, and unresolved jurisdiction item left open.

## Audit requirements

Record inputs, exclusions, calculation configuration used, and completion.

## Reporting requirements

Payroll reports stay inside the authorized location and business scope.

## Business rules

- BR-00096 (confirmed_constraint): A multi-location payroll run includes only locations inside the authorized payroll scope.
- BR-00104 (confirmed_constraint): A regular payroll run uses available time records and does not invent missing time.
- BR-00128 (configurable_policy): Pay calculation uses configured inputs. This draft does not approve a statutory formula.
- BR-00129 (unresolved_decision): Tax, contribution, and other jurisdiction obligations remain unresolved under GAP-0018 and GAP-0022 until evidence confirms them.
- BR-00130 (confirmed_constraint): Payroll may use imported time when leave management is absent. Leave purchase is not an eligibility condition for a payroll run.

## Acceptance criteria

- AC-000101: FR-000091 / FEAT-00029: Payroll administrator runs payroll for authorized locations L-1 and L-2. Location L-9 outside the scope is excluded. This is a draft acceptance criterion, not an executed software test. Initial data and state: Payroll administrator runs payroll for authorized locations L-1 and L-2. Location L-9 outside the scope is excluded. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00029. Expected result: The system shall run payroll across the locations included in the payroll scope. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000109: FR-000099 / FEAT-00080: Regular payroll uses the available time records. Missing time is reported and is not invented. This is a draft acceptance criterion, not an executed software test. Initial data and state: Regular payroll uses the available time records. Missing time is reported and is not invented. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00080. Expected result: The system shall run a regular payroll from available time records. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000133: FR-000123 / FEAT-00249: Payroll administrator sets calculation inputs. The run uses those inputs. No statutory formula is treated as approved. This is a draft acceptance criterion, not an executed software test. Initial data and state: Payroll administrator sets calculation inputs. The run uses those inputs. No statutory formula is treated as approved. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00249. Expected result: The system shall calculate payroll from configured inputs. Statutory formulas are not fixed by this draft. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000134: FR-000124 / FEAT-00250: Payroll administrator records that a jurisdiction obligation is unresolved. The run does not invent a tax or contribution rule. This is a draft acceptance criterion, not an executed software test. Initial data and state: Payroll administrator records that a jurisdiction obligation is unresolved. The run does not invent a tax or contribution rule. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00250. Expected result: The system shall record jurisdiction payroll obligations as unresolved localization requirements until evidence confirms them. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.
- AC-000135: FR-000125 / FEAT-00251: Leave is not purchased. Payroll imports time for E-100 and completes the run from that imported time. This is a draft acceptance criterion, not an executed software test. Initial data and state: Leave is not purchased. Payroll imports time for E-100 and completes the run from that imported time. Configuration: the module is active for the owning business, and any numeric policy in the example is illustrative. Actor and permission scope: the actor holds the business permission for this action. Action or trigger: perform FEAT-00251. Expected result: The system shall allow payroll to use imported time when leave management is not purchased. Expected state transition or data change: the owning business record is created or updated and audited. Alternative outcome: the actor cancels before save and no record changes. Failure and exception behavior: wrong business, missing permission, inactive module, or failed validation is refused. Example values are illustrative. Unapproved policies remain proposed.

## Standalone and multi-business notes

Payroll may use imported time when leave is not purchased and when Attendance Management is not purchased. Leave purchase is not required.
One tenant may operate this module differently in different businesses. MBD-001 through MBD-010 remain proposed.

## Unresolved decisions

Privacy, retention, jurisdiction, and MBD decisions remain unresolved. This draft is not approved for implementation.
