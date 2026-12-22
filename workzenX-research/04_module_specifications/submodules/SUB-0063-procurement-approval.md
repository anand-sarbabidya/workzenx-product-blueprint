# SUB-0063 Procurement approval

Status: tranche_4 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-041 Procurement management

## Feature inventory

- FEAT-00118 Approve a procurement document (VERIFIED). FR-000279: The system shall allow an authorized approver to approve a procurement document.
- FEAT-00342 Reject a procurement document (PROPOSED). FR-000292: The system shall allow an authorized approver to reject a procurement document with a reason.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000279 (VERIFIED): The system shall allow an authorized approver to approve a procurement document.
- FR-000292 (PROPOSED): The system shall allow an authorized approver to reject a procurement document with a reason.

## Actors and responsibilities

Approver reviews a submitted procurement document and approves or rejects it.

## Master data requirements

Submitted requisition or purchase order, requester, and approver.

## Preconditions and triggers

The document is submitted and the approver is authorized for the business.

## Inputs and outputs

Inputs are document, decision, and rejection reason. Outputs are approved or rejected state.

## Business processing logic

Approval allows the document to proceed. Rejection requires a reason and returns the document. Approval and rejection are alternative outcomes of one decision. Rejection is not performed after approval.

## Validation requirements

Only a submitted document can be decided. Rejection without a reason is refused. Self-approval is refused in this draft.

## Configuration options

Approval thresholds are business configuration. No amount threshold is approved.

## Statuses and state transitions

Submitted to approved or rejected.

## Approval and rejection mechanisms

Approval and rejection are the decision steps.

## Permissions and data visibility

Approver sees documents awaiting that approver in authorized businesses.

## Notifications and escalations

Notify the requester of approval or rejection.

## Exception handling

Wrong business, missing reason, and self-approval are refused.

## Audit requirements

Record approver, time, decision, and reason.

## Reporting requirements

Approval aging is reported for the business.

## Business rules

- BR-00284 (confirmed_constraint): Approval is separate from document creation. The creator cannot approve the same document unless a later stakeholder decision allows self-approval.
- BR-00297 (confirmed_constraint): A procurement rejection requires a reason and returns the document to the requester.

## Acceptance criteria

- AC-000289: FR-000279 / FEAT-00118: Approver approves RQ-10. The requisition becomes approved. The buyer who created RQ-10 cannot approve it under the current draft rule. Self-approval remains an unresolved decision. This is a draft acceptance criterion, not an executed software test.
- AC-000302: FR-000292 / FEAT-00342: Approver rejects RQ-10 with reason budget code missing. RQ-10 becomes rejected. Rejection without a reason is refused. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Procurement approval does not require Hotel PMS.

## Unresolved decisions

Self-approval and approval thresholds remain unresolved stakeholder decisions.
