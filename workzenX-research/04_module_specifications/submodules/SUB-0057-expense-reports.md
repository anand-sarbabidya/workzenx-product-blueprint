# SUB-0057 Expense reports

Status: tranche_5 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-037 Expense management

## Feature inventory

- FEAT-00122 Create and submit an expense report (VERIFIED). FR-000304: The system shall allow an authorized claimant to create and submit an expense report.
- FEAT-00360 Add an expense line (PROPOSED). FR-000320: The system shall allow a claimant to add an expense line to a draft expense report.
- FEAT-00361 Record an expense receipt reference (PROPOSED). FR-000321: The system shall record a receipt reference on an expense line.
- FEAT-00362 Approve or reject an expense report (PROPOSED). FR-000322: The system shall allow an authorized approver to approve or reject a submitted expense report.
- FEAT-00363 Mark an approved expense ready for reimbursement (PROPOSED). FR-000323: The system shall mark an approved expense report ready for reimbursement.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000304 (VERIFIED): The system shall allow an authorized claimant to create and submit an expense report.
- FR-000320 (PROPOSED): The system shall allow a claimant to add an expense line to a draft expense report.
- FR-000321 (PROPOSED): The system shall record a receipt reference on an expense line.
- FR-000322 (PROPOSED): The system shall allow an authorized approver to approve or reject a submitted expense report.
- FR-000323 (PROPOSED): The system shall mark an approved expense report ready for reimbursement.

## Actors and responsibilities

Claimant creates and submits an expense report. Approver approves or rejects it. Finance clerk marks an approved report ready for reimbursement.

## Master data requirements

Business, claimant, expense report, expense line, category, amount, and receipt reference.

## Preconditions and triggers

Expense management is active. Trigger is report creation, line entry, submission, approval, rejection, or reimbursement readiness.

## Inputs and outputs

Inputs are claimant, lines, amounts, and decision. Outputs are report state and audit entry.

## Business processing logic

A report stays draft until submission. Submission requires at least one line. Approval is separate from creation. Reimbursement readiness requires approval and does not itself pay the claimant.

## Validation requirements

Claimant, category, and a positive amount are required. A claimant cannot approve their own report in this draft. A report for another business is refused.

## Configuration options

Categories, whether a receipt reference is required above a configured amount, and approval routing are business configuration. No amount threshold is approved.

## Statuses and state transitions

Draft, submitted, approved, rejected, or ready for reimbursement.

## Approval and rejection mechanisms

Approval and rejection are the decision steps. Rejection requires a reason.

## Permissions and data visibility

Claimants see their own reports. Approvers see reports awaiting them in authorized businesses.

## Notifications and escalations

Notify the approver on submission. Notify the claimant of approval or rejection.

## Exception handling

Empty report, self-approval, missing rejection reason, and wrong business are refused.

## Audit requirements

Record create, submit, approve, reject, and reimbursement readiness.

## Reporting requirements

Submitted and approved expense reports are reported for the permitted business.

## Business rules

- BR-00309 (confirmed_constraint): An expense report belongs to one claimant and one business. Submission requires at least one expense line.
- BR-00325 (confirmed_constraint): An expense line belongs to one draft report. Amount and category are required.
- BR-00326 (configurable_policy): Whether a receipt reference is required is business configuration. A missing required reference blocks submission.
- BR-00327 (confirmed_constraint): The claimant cannot approve the same report in this draft. Rejection requires a reason.
- BR-00328 (confirmed_constraint): Reimbursement readiness requires approval. It does not create a payroll result or a provider payment.

## Acceptance criteria

- AC-000314: FR-000304 / FEAT-00122: Claimant Asha creates expense report ER-10 for Harbor and submits it with one line. ER-10 becomes submitted. An empty report cannot be submitted. This is a draft acceptance criterion, not an executed software test.
- AC-000330: FR-000320 / FEAT-00360: Asha adds a Harbor travel line of 35 illustrative units to ER-10. The line is stored. Adding a line to a submitted report is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000331: FR-000321 / FEAT-00361: Asha records receipt reference RC-10 on the travel line. Submission proceeds when Harbor configuration requires a receipt and the reference is present. This is a draft acceptance criterion, not an executed software test.
- AC-000332: FR-000322 / FEAT-00362: Approver approves ER-10. ER-10 becomes approved. Asha cannot approve ER-10. Rejection without a reason is refused. This is a draft acceptance criterion, not an executed software test.
- AC-000333: FR-000323 / FEAT-00363: Finance clerk marks ER-10 ready for reimbursement. The report shows that state. A submitted unapproved report cannot be marked ready. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Expense reports can be kept without Hotel PMS. Accounting posting is optional.

## Unresolved decisions

Self-approval and receipt thresholds remain unresolved stakeholder decisions.
