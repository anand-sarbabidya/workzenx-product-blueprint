# Workflow runtime architecture

Date: 2026-12-24
Status: Proposed. Not approved.

## Definition and execution

MOD-025 owns workflow definitions, versions, and approvals. MOD-051 executes instances for modules that use the shared runtime. A module that does not purchase configurable workflow still uses its own explicit actions. A status dropdown is not a transition.

A running instance stays on the definition version it started with. New instances use the latest published version. Moving an instance to another version is an audited action.

## Business state

The workflow runtime does not take ownership of the module record. The module applies its business rule, then records the resulting state. Inspection PASS does not set a room Ready while HRS-DEC-003 is open. Work-order completion does not restore room sellability.

## Cross-business limit

A workflow instance stays inside one business while MBD-006 is open. Several workflows of the same type inside one business remain allowed by the functional baseline. Cross-business workflow ownership is not designed as approved behavior.

## Failure

An illegal transition returns 409 and leaves the prior state unchanged. A missing approval permission refuses the decision and does not grant the matching execute permission. Notification failure after commit does not reverse the transition.
