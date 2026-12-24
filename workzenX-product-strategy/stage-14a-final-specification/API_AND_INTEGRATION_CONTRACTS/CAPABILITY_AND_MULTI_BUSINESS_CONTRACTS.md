# Additional capability contracts

These capabilities are required by the original stakeholder guide or by an approved journey. They do not add canonical feature identifiers.

## S14A-CAP-001 Publish the platform catalog

Platform administrator publishes module definitions. A tenant cannot activate an unpublished module. Publication is audited.

## S14A-CAP-002 Apply a workspace template

A template may preselect modules. Application does not activate a module whose mandatory dependency is missing. Empty configuration is allowed and leaves no module active. PX-DEC-006. Template authority remains MBD-007.

## S14A-CAP-003 Solution builder

An administrator selects modules for one business. Activation is refused when a mandatory dependency is inactive. Independent module subscription is preserved. One customer is not required to buy the full suite.

## S14A-CAP-004 Activate or deactivate a submodule

Submodule activation follows the parent module. Deactivation stops new transactions. Existing authorized records remain readable. PX-DEC-007 retention is not fully decided.

## S14A-CAP-005 Restaurant day close

Restaurant manager closes the restaurant business day. Open checks block the close unless an authorized override is later approved. HRS-DEC-005 remains open, so override is not specified as allowed.

## S14A-CAP-006 Create a facility service request

Employee with `facility.request.create` submits category, title maximum 220, description, site, and location. The request is owned by MOD-027. It is not a hotel service request. Creating the request does not create a work order.

## S14A-CAP-007 Triage a facility request

Supervisor with `facility.request.manage` approves, rejects, or converts. Rejection requires a reason. Conversion creates one work order. SLA calculation remains PX-LIM-006.

## S14A-CAP-008 Verify a work order

Supervisor with `facility.work_order.verify` records PASS or REWORK only after completion submission. REWORK requires notes. Technician execution uses `facility.work_order.execute` and cannot verify.

## S14A-CAP-009 Meetings

The original guide requires meeting creation with `meetings.meeting.create`, conflict-checked location, and minutes with action items. No canonical module owns meetings. AR-DEC-005 remains open. Minutes field details remain AR-DEC-001. The functional behavior is specified here without assigning a new module.

## Multi-business alternatives

A tenant may operate more than one business, including different business types. Each business may have its own activated modules, memberships, roles, locations, rules, workflows, approvals, and records.

Shared identity: one user account may be invited once. Business membership is a separate record.

MBD-004 alternatives, neither approved:

- Alternative A: store membership in each business and assign roles separately in each business. A role in one business does not apply in another.
- Alternative B: refuse a second membership until the stakeholder decides the assignment rule.

Owning-business membership, employee assignment, attendance, and same-business task assignment continue under either alternative.

Workspace switching changes the active business context on the server. Records from the previous business are not shown.

Cross-business administration requires an explicit grant. Employment in one business does not grant it.

Module activation is specified per business as the provisional operating assumption while MBD-009 remains open. This is not an approved commercial packaging decision.

Mandatory dependency resolution refuses activation when a required module is inactive and names the missing module.

Independent subscriptions: a business may activate attendance without payroll, tasks without configurable workflow, and front desk checkout without folio. DEP-0005 and DEP-0047.
