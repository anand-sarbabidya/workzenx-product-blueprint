# Problem-to-solution and customer value matrix

Date: 2026-12-23
Status: Provisional. No competitive superiority is claimed.
Evidence: PX-SRC records in the examination register. Customer reviews were not collected in this tranche.

## Classification key

- Market-standard: leading products already document the capability.
- Differentiation hypothesis: a workzenX coordination rule that still needs stakeholder acceptance. It is not a proven market gap.
- Customer-reported: not used. No review set was collected.

## Matrix

| ID | Problem | Evidence | Market or hypothesis | workzenX response | Customer value | Measurement |
| --- | --- | --- | --- | --- | --- | --- |
| PX-SOL-001 | A customer can be given a module they are not allowed to use, or a module can be activated without its dependency | Odoo installs required apps and uninstall can remove dependent apps. PX-SRC-001 | Market-standard dependency handling. Hypothesis: show the dependency and block unentitled activation | Entitlement, dependency check, and activation stay separate | Workspace cannot activate with a missing required dependency | Count of blocked activations that name the missing dependency |
| PX-SOL-002 | Company, legal entity, branch, business, and workspace are treated as the same record | Odoo separates company and branch. PX-SRC-003. NetSuite subsidiary is a legal entity. PX-SRC-015. monday.com workspace is an operating container. PX-SRC-013 | Hypothesis: keep the six concepts distinct until MBD decisions are made | Onboarding records each concept separately | Administrator can see which record is being created | Count of setup records with an explicit concept type |
| PX-SOL-003 | An invited person is treated as an active operator | Odoo, monday.com, and Xero require invitation acceptance. PX-SRC-002, PX-SRC-012, PX-SRC-022 | Market-standard | Invited users cannot operate until activation | No operational action by an unaccepted invitee | Count of operational actions attempted by Invited users, expected zero |
| PX-SOL-004 | Account status, module activation, workspace membership, and role are collapsed into one access flag | Salesforce license and profile are separate. PX-SRC-008. monday.com account and workspace permissions are separate. PX-SRC-014. Stakeholder reference also collapses entitlement, activation, and permission | Hypothesis: keep five controls visible | Access check evaluates entitlement, activation, account, membership, and role | A user can be active and still correctly blocked from a module | Count of blocks that name the failed control |
| PX-SOL-005 | Suspension and deactivation are treated as deletion | Salesforce preserves history on deactivation. PX-SRC-009. Okta suspension keeps assignments. PX-SRC-010, PX-SRC-011 | Market-standard | Suspend retains membership. Deactivate stops access. Neither deletes history | Reviewers can still see prior work | Count of deactivated users whose historical records remain |
| PX-SOL-006 | A template change rewrites a live workspace without a decision | monday.com template creates a new workspace. PX-SRC-013. Process Street publish does not have to update every run immediately. PX-SRC-021 | Hypothesis: template version and workspace instance stay separate | Upgrade is explicit | Existing operations continue on the accepted configuration | Count of workspaces whose template version changes only after an accepted upgrade |
| PX-SOL-007 | A workflow edit changes in-progress work without saying so | Jira publish and migration. PX-SRC-019. Process Street run update choice. PX-SRC-020, PX-SRC-021 | Market-standard version control, with a workzenX visibility rule | Publish names whether runs stay or update | Operators know which version a run is using | Count of runs that show their workflow version |
| PX-SOL-008 | Generic tasks replace the owning hotel, restaurant, or workforce record | DEP-0054 and HRS-DEC-010 | Hypothesis | Task may notify or assign. Owning module keeps the business record | A closed task does not by itself check in a guest or settle a check | Count of handoffs that still require the owning record to complete |
| PX-SOL-009 | Purchase, receipt, and stock are treated as one event | Odoo receipt validation updates stock after the purchase order is confirmed. PX-SRC-007 | Market-standard | Procurement and inventory keep separate records | Stock changes only when receipt is accepted | Count of confirmed orders whose stock has not yet moved |
| PX-SOL-010 | A new business in an existing tenant inherits another business's modules | WF-00152 and FEAT-00217 | Hypothesis, pending MBD-009 | Each business workspace has its own module activation | Hotel modules do not appear in the restaurant or software workspace | Count of cross-business module leaks, expected zero |

## What is not claimed

- That competitors lack onboarding, templates, tasks, or inventory.
- That workzenX is superior.
- That any open MBD or hospitality decision has been settled by this matrix.
