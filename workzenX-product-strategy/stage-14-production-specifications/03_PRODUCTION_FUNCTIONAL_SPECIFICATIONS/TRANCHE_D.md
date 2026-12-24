# Tranche D production functional specifications

Date: 2026-12-24
Status: Functional specification for review. Not implementation approval. Not production-ready.
Existing drafts are reused by reference. This tranche adds operating rules, refusals, permissions, and acceptance.

## MOD-013 Customer relationship management

Domain: R3D-03. Tranche: D. Catalog coverage: documentation-only.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-013-*.md.

### 1. Business purpose
Maintain a customer profile and record a suspected duplicate instead of silently merging.

### 2. Target customers and industries
Businesses that activate customer relationship management.

### 3. Module boundaries
Owns customer profiles, opportunities, and sales activities. Other modules may store a local guest name.

### 4. Owned data and operational records
Customer profile, opportunity, activity. Profile states: active, duplicate-review, archived.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Customer administrator maintains profiles. Sales user records opportunities.

### 6. Submodules and features
- SUB-0020 Customer and account profiles (documentation-only)
  - FEAT-00001 [documentation-only; Specified with open limitation]: Create and maintain a customer profile
    Operating rule: FEAT-00001 Create and maintain a customer profile. Actor authority: crm.profile.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> duplicate-review -> active or archived. Success: A new owning record is created in its initial state for: Create and maintain a customer profile. Refusal: Business context is required. DEP-0079. A merge without review is refused. A suspected duplicate is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00109 [documentation-only; Specified with open limitation]: Unify guest profiles across outlets
    Operating rule: FEAT-00109 Unify guest profiles across outlets. Actor authority: crm.profile.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> duplicate-review -> active or archived. Success: The Customer relationship management record reaches the next allowed state for this action and the change is audited. Refusal: Business context is required. DEP-0079. A merge without review is refused. A suspected duplicate is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00125 [documentation-only; Specified with open limitation]: Apply a group guest-profile hierarchy
    Operating rule: FEAT-00125 Apply a group guest-profile hierarchy. Actor authority: crm.profile.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> duplicate-review -> active or archived. Success: The Customer relationship management record reaches the next allowed state for this action and the change is audited. Refusal: Business context is required. DEP-0079. A merge without review is refused. A suspected duplicate is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00392 [documentation-only; Specified with open limitation]: Record a suspected duplicate profile
    Operating rule: FEAT-00392 Record a suspected duplicate profile. Actor authority: crm.profile.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> duplicate-review -> active or archived. Success: A new owning record is created in its initial state for: Record a suspected duplicate profile. Refusal: Business context is required. DEP-0079. A merge without review is refused. A suspected duplicate is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0021 Pipelines, campaigns, and sales activity (documentation-only)
  - FEAT-00121 [documentation-only; Specified with open limitation]: Create and customize a CRM pipeline
    Operating rule: FEAT-00121 Create and customize a CRM pipeline. Actor authority: crm.profile.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> duplicate-review -> active or archived. Success: A new owning record is created in its initial state for: Create and customize a CRM pipeline. Refusal: Business context is required. DEP-0079. A merge without review is refused. A suspected duplicate is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00393 [documentation-only; Specified with open limitation]: Create a sales opportunity
    Operating rule: FEAT-00393 Create a sales opportunity. Actor authority: crm.profile.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> duplicate-review -> active or archived. Success: A new owning record is created in its initial state for: Create a sales opportunity. Refusal: Business context is required. DEP-0079. A merge without review is refused. A suspected duplicate is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00394 [documentation-only; Specified with open limitation]: Record a sales activity
    Operating rule: FEAT-00394 Record a sales activity. Actor authority: crm.profile.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by active -> duplicate-review -> active or archived. Success: A new owning record is created in its initial state for: Record a sales activity. Refusal: Business context is required. DEP-0079. A merge without review is refused. A suspected duplicate is recorded. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0079: depends on MOD-050 (required). If absent: Block profile creation and record the missing business context.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
CRM needs business context. Reservations and dining may store a local guest name.
Minimum master data: the records named in section 4. Required shared services: Business context, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: active -> duplicate-review -> active or archived.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Profile fields, pipeline stages.

### 12. Business-specific policies
Shared profile hierarchy across businesses remains MBD-005.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-013.md.

### 14. Rules and validation
Business context is required. DEP-0079. A merge without review is refused. A suspected duplicate is recorded.
The client may validate. The server revalidates.

### 15. Statuses and transitions
active -> duplicate-review -> active or archived.

### 16. Permissions
Primary permission used by this specification: `crm.profile.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Profiles in duplicate review.

### 19. Failure and recovery
A refused merge leaves both profiles unchanged.

### 20. Audit requirements
Create, duplicate flag, merge decision.

### 21. Acceptance criteria
A silent merge is refused. A profile cannot be created without business context.

### 22. Implementation limitations
Documentation-only. Cross-business profile sharing is undecided.
Open decisions: MBD-005
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-014 Loyalty and rewards

Domain: R3D-03. Tranche: D. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-014-*.md.

### 1. Business purpose
Enroll a member, record points, and redeem only an accepted award.

### 2. Target customers and industries
Businesses that activate loyalty.

### 3. Module boundaries
Owns membership enrollment, points, tiers, and awards.

### 4. Owned data and operational records
Member, points entry, award. States: enrolled, suspended.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Loyalty administrator enrolls and records awards.

### 6. Submodules and features
- SUB-0022 Tiers, awards, and claims (research backlog)
  - FEAT-00016 [research backlog; Deferred]: Manage loyalty claims, tiers, and awards
    Operating rule: FEAT-00016 Manage loyalty claims, tiers, and awards. Actor authority: loyalty.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by enrolled -> suspended. Success: Minimum contract only: The Loyalty and rewards record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Redemption of an unaccepted award is refused. Points entries are append-only. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00395 [research backlog; Deferred]: Enroll a loyalty member
    Operating rule: FEAT-00395 Enroll a loyalty member. Actor authority: loyalty.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by enrolled -> suspended. Success: Minimum contract only: A new owning record is created in its initial state for: Enroll a loyalty member. Implementation of this catalog coverage class remains deferred. Refusal: Redemption of an unaccepted award is refused. Points entries are append-only. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00396 [research backlog; Deferred]: Record loyalty points earned
    Operating rule: FEAT-00396 Record loyalty points earned. Actor authority: loyalty.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by enrolled -> suspended. Success: Minimum contract only: A new owning record is created in its initial state for: Record loyalty points earned. Implementation of this catalog coverage class remains deferred. Refusal: Redemption of an unaccepted award is refused. Points entries are append-only. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00397 [research backlog; Deferred]: Redeem an accepted award
    Operating rule: FEAT-00397 Redeem an accepted award. Actor authority: loyalty.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by enrolled -> suspended. Success: Minimum contract only: The Loyalty and rewards record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Redemption of an unaccepted award is refused. Points entries are append-only. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional CRM profile, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0080: MOD-013 is optional. Fallback: Enroll the member with a local member reference.

### 10. Standalone operation
Loyalty can enroll without CRM.
Minimum master data: the records named in section 4. Required shared services: Optional CRM profile, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: enrolled -> suspended.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Tier and award definitions.

### 12. Business-specific policies
Enrollment may use a local member reference if CRM is absent. DEP-0080.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-014.md.

### 14. Rules and validation
Redemption of an unaccepted award is refused. Points entries are append-only.
The client may validate. The server revalidates.

### 15. Statuses and transitions
enrolled -> suspended.

### 16. Permissions
Primary permission used by this specification: `loyalty.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Enrolled members and redemptions.

### 19. Failure and recovery
A refused redemption leaves the points balance unchanged.

### 20. Audit requirements
Enroll, points, redeem.

### 21. Acceptance criteria
An unaccepted award cannot be redeemed.

### 22. Implementation limitations
Research backlog. Minimum contract recorded. Implementation deferred.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-036 Accounting management

Domain: R3D-07. Tranche: D. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-036-*.md.

### 1. Business purpose
Keep accounts, balanced journals, receivables, payables, and period close as logical records.

### 2. Target customers and industries
Businesses that activate accounting.

### 3. Module boundaries
Owns accounting records. Folio can remain inside guest billing when accounting is absent.

### 4. Owned data and operational records
Account, journal, receivable, payable, period. Period states: open, closed.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Accountant posts journals and closes periods.

### 6. Submodules and features
- SUB-0055 Invoices and receivables (research backlog)
  - FEAT-00076 [research backlog; Deferred]: Manage accounts receivable
    Operating rule: FEAT-00076 Manage accounts receivable. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: The Accounting management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00112 [research backlog; Deferred]: Create and send an accounting invoice
    Operating rule: FEAT-00112 Create and send an accounting invoice. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: A new owning record is created in its initial state for: Create and send an accounting invoice. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00350 [research backlog; Deferred]: Maintain a billing account
    Operating rule: FEAT-00350 Maintain a billing account. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: The Accounting management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00351 [research backlog; Deferred]: Allocate a receipt to a receivable
    Operating rule: FEAT-00351 Allocate a receipt to a receivable. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: The Accounting management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00352 [research backlog; Deferred]: Issue a credit note
    Operating rule: FEAT-00352 Issue a credit note. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: The Accounting management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0056 Accounting actuals (research backlog)
  - FEAT-00147 [research backlog; Deferred]: Import accounting actuals
    Operating rule: FEAT-00147 Import accounting actuals. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: The Accounting management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0085 Journals, payables, and cash (research backlog)
  - FEAT-00353 [research backlog; Deferred]: Maintain a chart of accounts
    Operating rule: FEAT-00353 Maintain a chart of accounts. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: The Accounting management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00354 [research backlog; Deferred]: Post a balanced journal
    Operating rule: FEAT-00354 Post a balanced journal. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: The Accounting management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00355 [research backlog; Deferred]: Record a supplier payable
    Operating rule: FEAT-00355 Record a supplier payable. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: A new owning record is created in its initial state for: Record a supplier payable. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00356 [research backlog; Deferred]: Record a cash or bank movement
    Operating rule: FEAT-00356 Record a cash or bank movement. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: A new owning record is created in its initial state for: Record a cash or bank movement. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00357 [research backlog; Deferred]: Record a reconciliation difference
    Operating rule: FEAT-00357 Record a reconciliation difference. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: A new owning record is created in its initial state for: Record a reconciliation difference. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00358 [research backlog; Deferred]: Classify a posting by cost center
    Operating rule: FEAT-00358 Classify a posting by cost center. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: The Accounting management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00359 [research backlog; Deferred]: Close an accounting period
    Operating rule: FEAT-00359 Close an accounting period. Actor authority: accounting.post plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by Period open -> closed. Reopen is an explicit privileged action and is not silently available. Success: Minimum contract only: The Accounting management record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, optional folio reference, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0065: depends on MOD-050 (required). If absent: Block accounting and record the missing business context.

### 9. Optional dependencies
- DEP-0066: MOD-005 is optional. Fallback: Create the invoice without a folio reference.

### 10. Standalone operation
Accounting needs business context. An invoice can be created without a folio reference. DEP-0066.
Minimum master data: the records named in section 4. Required shared services: Business context, optional folio reference, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: Period open -> closed. Reopen is an explicit privileged action and is not silently available.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Chart of accounts, cost center.

### 12. Business-specific policies
An unbalanced journal is refused. A posting to a closed period is refused.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-036.md.

### 14. Rules and validation
Business context is required. DEP-0065. Debits equal credits. A receipt allocation cannot exceed the open receivable.
The client may validate. The server revalidates.

### 15. Statuses and transitions
Period open -> closed. Reopen is an explicit privileged action and is not silently available.

### 16. Permissions
Primary permission used by this specification: `accounting.post`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open receivables and period status. No statutory financial statement is invented.

### 19. Failure and recovery
A refused journal posts nothing.

### 20. Audit requirements
Post, allocation, period close.

### 21. Acceptance criteria
An unbalanced journal is refused. A closed period rejects a new posting.

### 22. Implementation limitations
Research backlog. Jurisdiction accounting rules are not invented.
Open decisions: GAP-0018
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-037 Expense management

Domain: R3D-07. Tranche: D. Catalog coverage: documentation-only.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-037-*.md.

### 1. Business purpose
Submit an expense report with lines and receipt references, then approve or reject it.

### 2. Target customers and industries
Employees and expense approvers.

### 3. Module boundaries
Owns expense reports, lines, and receipt references. Reimbursement payment is a later handoff.

### 4. Owned data and operational records
Expense report, line, receipt reference. States: draft, submitted, approved, rejected, ready-for-reimbursement.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Claimant submits. Approver decides. The claimant cannot approve their own report when separation is configured.

### 6. Submodules and features
- SUB-0057 Expense reports (documentation-only)
  - FEAT-00122 [documentation-only; Specified with open limitation]: Create and submit an expense report
    Operating rule: FEAT-00122 Create and submit an expense report. Actor authority: expense.approve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> submitted -> approved or rejected. Approved -> ready-for-reimbursement. Success: A new owning record is created in its initial state for: Create and submit an expense report. Refusal: A submitted report needs at least one line. Approval of a report with no lines is refused. Amount is greater than zero. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00360 [documentation-only; Specified with open limitation]: Add an expense line
    Operating rule: FEAT-00360 Add an expense line. Actor authority: expense.approve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> submitted -> approved or rejected. Approved -> ready-for-reimbursement. Success: The Expense management record reaches the next allowed state for this action and the change is audited. Refusal: A submitted report needs at least one line. Approval of a report with no lines is refused. Amount is greater than zero. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00361 [documentation-only; Specified with open limitation]: Record an expense receipt reference
    Operating rule: FEAT-00361 Record an expense receipt reference. Actor authority: expense.approve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> submitted -> approved or rejected. Approved -> ready-for-reimbursement. Success: A new owning record is created in its initial state for: Record an expense receipt reference. Refusal: A submitted report needs at least one line. Approval of a report with no lines is refused. Amount is greater than zero. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00362 [documentation-only; Specified with open limitation]: Approve or reject an expense report
    Operating rule: FEAT-00362 Approve or reject an expense report. Actor authority: expense.approve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> submitted -> approved or rejected. Approved -> ready-for-reimbursement. Success: The decision is recorded. Execution authority is not granted by the approval alone. Action: Approve or reject an expense report. Refusal: A submitted report needs at least one line. Approval of a report with no lines is refused. Amount is greater than zero. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00363 [documentation-only; Specified with open limitation]: Mark an approved expense ready for reimbursement
    Operating rule: FEAT-00363 Mark an approved expense ready for reimbursement. Actor authority: expense.approve plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> submitted -> approved or rejected. Approved -> ready-for-reimbursement. Success: The Expense management record reaches the next allowed state for this action and the change is audited. Refusal: A submitted report needs at least one line. Approval of a report with no lines is refused. Amount is greater than zero. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional task reference, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0067: MOD-023 is optional. Fallback: Record the claimant on the expense report.

### 10. Standalone operation
Expense reports operate without accounting. Accounting posting is optional.
Minimum master data: the records named in section 4. Required shared services: Optional task reference, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: draft -> submitted -> approved or rejected. Approved -> ready-for-reimbursement.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Expense categories.

### 12. Business-specific policies
The claimant can be recorded without a task record. DEP-0067.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-037.md.

### 14. Rules and validation
A submitted report needs at least one line. Approval of a report with no lines is refused. Amount is greater than zero.
The client may validate. The server revalidates.

### 15. Statuses and transitions
draft -> submitted -> approved or rejected. Approved -> ready-for-reimbursement.

### 16. Permissions
Primary permission used by this specification: `expense.approve`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Submitted and approved reports.

### 19. Failure and recovery
A rejected report does not become ready for reimbursement.

### 20. Audit requirements
Submit, decision, reimbursement readiness.

### 21. Acceptance criteria
A report with no lines cannot be approved.

### 22. Implementation limitations
Documentation-only. Tax treatment of expenses is jurisdiction-dependent.
Open decisions: GAP-0018
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-038 Budgeting and forecasting

Domain: R3D-07. Tranche: D. Catalog coverage: documentation-only.
Specification status: Functionally specified for review. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-038-*.md.

### 1. Business purpose
Create, approve, and revise a budget version and compare it with actuals when actuals exist.

### 2. Target customers and industries
Finance administrators.

### 3. Module boundaries
Owns budget versions and forecasts. Accounting owns actuals.

### 4. Owned data and operational records
Budget version, forecast. States: draft, approved, superseded.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Budget owner drafts. Approver approves. Approval and drafting stay separate.

### 6. Submodules and features
- SUB-0058 Budgets and forecasts (documentation-only)
  - FEAT-00146 [documentation-only; Functionally specified for review]: Create a budget and rolling forecast
    Operating rule: FEAT-00146 Create a budget and rolling forecast. Actor authority: budget.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> approved -> superseded. Success: A new owning record is created in its initial state for: Create a budget and rolling forecast. Refusal: Approval is an explicit action. A revision creates a new version and supersedes the prior approved version only after approval. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00364 [documentation-only; Functionally specified for review]: Create a budget version
    Operating rule: FEAT-00364 Create a budget version. Actor authority: budget.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> approved -> superseded. Success: A new owning record is created in its initial state for: Create a budget version. Refusal: Approval is an explicit action. A revision creates a new version and supersedes the prior approved version only after approval. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00365 [documentation-only; Functionally specified for review]: Approve a budget version
    Operating rule: FEAT-00365 Approve a budget version. Actor authority: budget.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> approved -> superseded. Success: The decision is recorded. Execution authority is not granted by the approval alone. Action: Approve a budget version. Refusal: Approval is an explicit action. A revision creates a new version and supersedes the prior approved version only after approval. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00366 [documentation-only; Functionally specified for review]: Compare budget with actuals
    Operating rule: FEAT-00366 Compare budget with actuals. Actor authority: budget.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> approved -> superseded. Success: The Budgeting and forecasting record reaches the next allowed state for this action and the change is audited. Refusal: Approval is an explicit action. A revision creates a new version and supersedes the prior approved version only after approval. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00367 [documentation-only; Functionally specified for review]: Revise a rolling forecast
    Operating rule: FEAT-00367 Revise a rolling forecast. Actor authority: budget.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> approved -> superseded. Success: The Budgeting and forecasting record reaches the next allowed state for this action and the change is audited. Refusal: Approval is an explicit action. A revision creates a new version and supersedes the prior approved version only after approval. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional accounting actuals, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0068: MOD-036 is optional. Fallback: Store the budget and report variance as unavailable.

### 10. Standalone operation
A budget can be stored without accounting actuals. Variance is reported as unavailable.
Minimum master data: the records named in section 4. Required shared services: Optional accounting actuals, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: draft -> approved -> superseded.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Budget period and lines.

### 12. Business-specific policies
An unapproved version is not the active budget. Variance is unavailable when actuals are absent. DEP-0068.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-038.md.

### 14. Rules and validation
Approval is an explicit action. A revision creates a new version and supersedes the prior approved version only after approval.
The client may validate. The server revalidates.

### 15. Statuses and transitions
draft -> approved -> superseded.

### 16. Permissions
Primary permission used by this specification: `budget.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Budget versus actuals, or variance unavailable.

### 19. Failure and recovery
A refused approval leaves the previous approved version active.

### 20. Audit requirements
Version create, approval, revision.

### 21. Acceptance criteria
A draft budget is not used as the active budget. Variance without actuals is shown as unavailable.

### 22. Implementation limitations
Documentation-only.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-039 Payment management

Domain: R3D-07. Tranche: D. Catalog coverage: documentation-only.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-039-*.md.

### 1. Business purpose
Record a business payment, refund, void, or fraud hold separately from provider execution.

### 2. Target customers and industries
Businesses that take payments.

### 3. Module boundaries
Owns the business payment. MOD-058 owns the provider request.

### 4. Owned data and operational records
Business payment. States: pending, captured, failed, refunded, voided, held.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Cashier records payment. Fraud reviewer releases or rejects a hold. Refund is an explicit action.

### 6. Submodules and features
- SUB-0059 Payment capture and refund (documentation-only)
  - FEAT-00116 [documentation-only; Specified with open limitation]: Take a hospitality payment
    Operating rule: FEAT-00116 Take a hospitality payment. Actor authority: payment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> captured, failed, voided, or held. captured -> refunded. held -> released or rejected. Success: The Payment management record reaches the next allowed state for this action and the change is audited. Refusal: Void applies to an uncaptured payment. Refund applies to a captured payment and cannot exceed it. A held payment cannot be captured until released. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00154 [documentation-only; Specified with open limitation]: Separate business payment management from payment integration
    Operating rule: FEAT-00154 Separate business payment management from payment integration. Actor authority: payment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> captured, failed, voided, or held. captured -> refunded. held -> released or rejected. Success: The Payment management record reaches the next allowed state for this action and the change is audited. Refusal: Void applies to an uncaptured payment. Refund applies to a captured payment and cannot exceed it. A held payment cannot be captured until released. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00368 [documentation-only; Specified with open limitation]: Refund a captured payment
    Operating rule: FEAT-00368 Refund a captured payment. Actor authority: payment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> captured, failed, voided, or held. captured -> refunded. held -> released or rejected. Success: The Payment management record reaches the next allowed state for this action and the change is audited. Refusal: Void applies to an uncaptured payment. Refund applies to a captured payment and cannot exceed it. A held payment cannot be captured until released. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00369 [documentation-only; Specified with open limitation]: Void an uncaptured payment
    Operating rule: FEAT-00369 Void an uncaptured payment. Actor authority: payment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> captured, failed, voided, or held. captured -> refunded. held -> released or rejected. Success: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Void an uncaptured payment. Refusal: Void applies to an uncaptured payment. Refund applies to a captured payment and cannot exceed it. A held payment cannot be captured until released. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0060 Payment fraud review (documentation-only)
  - FEAT-00135 [documentation-only; Specified with open limitation]: Score card-authorization fraud risk
    Operating rule: FEAT-00135 Score card-authorization fraud risk. Actor authority: payment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> captured, failed, voided, or held. captured -> refunded. held -> released or rejected. Success: The Payment management record reaches the next allowed state for this action and the change is audited. Refusal: Void applies to an uncaptured payment. Refund applies to a captured payment and cannot exceed it. A held payment cannot be captured until released. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00370 [documentation-only; Specified with open limitation]: Hold a payment for fraud review
    Operating rule: FEAT-00370 Hold a payment for fraud review. Actor authority: payment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> captured, failed, voided, or held. captured -> refunded. held -> released or rejected. Success: The Payment management record reaches the next allowed state for this action and the change is audited. Refusal: Void applies to an uncaptured payment. Refund applies to a captured payment and cannot exceed it. A held payment cannot be captured until released. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00371 [documentation-only; Specified with open limitation]: Release or reject a held payment
    Operating rule: FEAT-00371 Release or reject a held payment. Actor authority: payment.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by pending -> captured, failed, voided, or held. captured -> refunded. held -> released or rejected. Success: The Payment management record reaches the next allowed state for this action and the change is audited. Refusal: Void applies to an uncaptured payment. Refund applies to a captured payment and cannot exceed it. A held payment cannot be captured until released. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Optional provider service, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0069: MOD-058 is optional. Fallback: Keep the business payment pending and do not mark it captured.
- DEP-0072: MOD-005 is optional. Fallback: Record the payment without a folio reference.

### 10. Standalone operation
Business payment can be recorded locally. Provider execution is separate. DEP-0084.
Minimum master data: the records named in section 4. Required shared services: Optional provider service, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: pending -> captured, failed, voided, or held. captured -> refunded. held -> released or rejected.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Tender type references.

### 12. Business-specific policies
A payment is not marked captured while the provider result is missing. DEP-0069.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-039.md.

### 14. Rules and validation
Void applies to an uncaptured payment. Refund applies to a captured payment and cannot exceed it. A held payment cannot be captured until released.
The client may validate. The server revalidates.

### 15. Statuses and transitions
pending -> captured, failed, voided, or held. captured -> refunded. held -> released or rejected.

### 16. Permissions
Primary permission used by this specification: `payment.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Failed, held, and captured payments.

### 19. Failure and recovery
A missing provider result leaves the payment pending or failed. It is not marked captured.

### 20. Audit requirements
Record, capture result, refund, void, hold, release.

### 21. Acceptance criteria
A payment is not captured without a provider result when provider execution is required. A refund above the captured amount is refused.

### 22. Implementation limitations
Card-data handling remains GAP-0003. Fraud scoring method is not selected.
Open decisions: GAP-0003
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-040 Business intelligence

Domain: R3D-07. Tranche: D. Catalog coverage: research backlog.
Specification status: Deferred. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-040-*.md.

### 1. Business purpose
Define a scoped performance report and restrict who can see it.

### 2. Target customers and industries
Business managers.

### 3. Module boundaries
Owns report definitions and visibility. Source records stay in operational modules.

### 4. Owned data and operational records
Report definition, schedule, visibility grant.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Report author defines. Viewer sees only granted reports inside scope.

### 6. Submodules and features
- SUB-0061 Operational performance reporting (research backlog)
  - FEAT-00015 [research backlog; Deferred]: Run operational reports
    Operating rule: FEAT-00015 Run operational reports. Actor authority: bi.report.view plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. Success: Minimum contract only: The Business intelligence record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0071. A formula that is not defined is not invented. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00372 [research backlog; Deferred]: Define a business-scoped report
    Operating rule: FEAT-00372 Define a business-scoped report. Actor authority: bi.report.view plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. Success: Minimum contract only: The Business intelligence record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0071. A formula that is not defined is not invented. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00373 [research backlog; Deferred]: Schedule report delivery
    Operating rule: FEAT-00373 Schedule report delivery. Actor authority: bi.report.view plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. Success: Minimum contract only: The Business intelligence record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0071. A formula that is not defined is not invented. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00374 [research backlog; Deferred]: Restrict report visibility
    Operating rule: FEAT-00374 Restrict report visibility. Actor authority: bi.report.view plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by draft -> published. Success: Minimum contract only: The Business intelligence record reaches the next allowed state for this action and the change is audited. Implementation of this catalog coverage class remains deferred. Refusal: Business context is required. DEP-0071. A formula that is not defined is not invented. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, reporting data, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0071: depends on MOD-050 (required). If absent: Block the report and record the missing business context.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Operational lists remain available if business intelligence is absent.
Minimum master data: the records named in section 4. Required shared services: Business context, reporting data, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: draft -> published.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Scope, schedule, visibility.

### 12. Business-specific policies
A report outside the caller's scope is refused. Consolidated reporting remains MBD-008.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-040.md.

### 14. Rules and validation
Business context is required. DEP-0071. A formula that is not defined is not invented.
The client may validate. The server revalidates.

### 15. Statuses and transitions
draft -> published.

### 16. Permissions
Primary permission used by this specification: `bi.report.view`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Published report list.

### 19. Failure and recovery
A failed scheduled delivery does not change source records.

### 20. Audit requirements
Definition, visibility change, delivery.

### 21. Acceptance criteria
A viewer without the visibility grant cannot open the report.

### 22. Implementation limitations
Research backlog. Implementation deferred.
Open decisions: MBD-008
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-041 Procurement management

Domain: R3D-08. Tranche: D. Catalog coverage: interactive.
Specification status: Functionally specified for review. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-041-*.md.

### 1. Business purpose
Request, confirm, approve, and receive a purchase. Confirmation does not change stock.

### 2. Target customers and industries
Procurement staff and approvers.

### 3. Module boundaries
Owns suppliers, requisitions, purchase orders, and receipts. Stock increase belongs to inventory when that module is active.

### 4. Owned data and operational records
Supplier, requisition, purchase order, receipt. States: requested, confirmed, approved, received, rejected.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Requester creates. Approver approves or rejects. Receiver records receipt. Approval and receipt stay separate.

### 6. Submodules and features
- SUB-0062 Requisitions and purchase orders (interactive)
  - FEAT-00114 [interactive; Functionally specified for review]: Create a requisition or purchase order
    Operating rule: FEAT-00114 Create a requisition or purchase order. Actor authority: procurement.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested -> confirmed -> approved -> received. Rejection is explicit. Success: A new owning record is created in its initial state for: Create a requisition or purchase order. Refusal: A repeat receipt of the same quantity against a fully received order is refused. A receipt before confirmation is refused. Rejection reason is required. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00173 [documentation-only; Functionally specified for review]: Create and post a purchase order
    Operating rule: FEAT-00173 Create and post a purchase order. Actor authority: procurement.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested -> confirmed -> approved -> received. Rejection is explicit. Success: A new owning record is created in its initial state for: Create and post a purchase order. Refusal: A repeat receipt of the same quantity against a fully received order is refused. A receipt before confirmation is refused. Rejection reason is required. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00340 [documentation-only; Functionally specified for review]: Maintain a supplier record
    Operating rule: FEAT-00340 Maintain a supplier record. Actor authority: procurement.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested -> confirmed -> approved -> received. Rejection is explicit. Success: The Procurement management record reaches the next allowed state for this action and the change is audited. Refusal: A repeat receipt of the same quantity against a fully received order is refused. A receipt before confirmation is refused. Rejection reason is required. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00341 [interactive; Functionally specified for review]: Receive goods against a purchase order
    Operating rule: FEAT-00341 Receive goods against a purchase order. Actor authority: procurement.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested -> confirmed -> approved -> received. Rejection is explicit. Success: The Procurement management record reaches the next allowed state for this action and the change is audited. Refusal: A repeat receipt of the same quantity against a fully received order is refused. A receipt before confirmation is refused. Rejection reason is required. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0063 Procurement approval (documentation-only)
  - FEAT-00118 [documentation-only; Functionally specified for review]: Approve a procurement document
    Operating rule: FEAT-00118 Approve a procurement document. Actor authority: procurement.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested -> confirmed -> approved -> received. Rejection is explicit. Success: The decision is recorded. Execution authority is not granted by the approval alone. Action: Approve a procurement document. Refusal: A repeat receipt of the same quantity against a fully received order is refused. A receipt before confirmation is refused. Rejection reason is required. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00342 [documentation-only; Functionally specified for review]: Reject a procurement document
    Operating rule: FEAT-00342 Reject a procurement document. Actor authority: procurement.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by requested -> confirmed -> approved -> received. Rejection is explicit. Success: The explicit terminal or hold action is recorded and new use of the record is stopped. Action: Reject a procurement document. Refusal: A repeat receipt of the same quantity against a fully received order is refused. A receipt before confirmation is refused. Rejection reason is required. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, optional inventory, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- No additional mandatory business-module dependency is recorded. Shared platform context still applies.

### 9. Optional dependencies
- DEP-0061: MOD-042 is optional. Fallback: Record receipt without increasing stock.

### 10. Standalone operation
Procurement can receive goods without inventory. Stock does not change in that path.
Minimum master data: the records named in section 4. Required shared services: Business context, optional inventory, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: requested -> confirmed -> approved -> received. Rejection is explicit.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Supplier record.

### 12. Business-specific policies
Receipt is recorded without increasing stock when inventory is inactive. DEP-0061.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-041.md.

### 14. Rules and validation
A repeat receipt of the same quantity against a fully received order is refused. A receipt before confirmation is refused. Rejection reason is required.
The client may validate. The server revalidates.

### 15. Statuses and transitions
requested -> confirmed -> approved -> received. Rejection is explicit.

### 16. Permissions
Primary permission used by this specification: `procurement.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
Open orders and receipts.

### 19. Failure and recovery
A refused receipt leaves stock and order status unchanged.

### 20. Audit requirements
Create, confirm, approve, reject, receive.

### 21. Acceptance criteria
Confirmation does not change stock. A second full receipt is refused.

### 22. Implementation limitations
Procurement approval fields are documentation-only.
Open decisions: None named for this module beyond the shared MBD set.
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.

## MOD-042 Inventory and warehouse management

Domain: R3D-08. Tranche: D. Catalog coverage: interactive.
Specification status: Specified with open limitation. Implementation status: not implemented.
Stage 13 status: demonstration only where the prototype represented this module. Prototype behavior is not production verification.
Prior draft, reused and not replaced: workzenX-research/04_module_specifications/MOD-042-*.md.

### 1. Business purpose
Record storerooms, on-hand quantity, issues, transfers, counts, and consumption once.

### 2. Target customers and industries
Inventory staff.

### 3. Module boundaries
Owns storerooms and stock movements. Procurement receipts may increase stock when both modules are active.

### 4. Owned data and operational records
Storeroom, stock balance, movement, count. Count may record a variance.
Every operational record carries tenant and business context. A client-submitted company identifier is not authorization.

### 5. Actors and responsibilities
Storekeeper records movements and counts.

### 6. Submodules and features
- SUB-0064 Storerooms and sites (interactive)
  - FEAT-00113 [interactive; Specified with open limitation]: Create a storeroom or inventory site
    Operating rule: FEAT-00113 Create a storeroom or inventory site. Actor authority: inventory.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by On hand changes only by a recorded movement or an approved count variance. Success: A new owning record is created in its initial state for: Create a storeroom or inventory site. Refusal: Business context and a storeroom are required. DEP-0062. Issue quantity cannot exceed on-hand unless a later negative-stock policy is approved. No such policy is approved here. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
- SUB-0084 Stock movements and counts (interactive)
  - FEAT-00343 [interactive; Specified with open limitation]: Record stock on hand
    Operating rule: FEAT-00343 Record stock on hand. Actor authority: inventory.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by On hand changes only by a recorded movement or an approved count variance. Success: A new owning record is created in its initial state for: Record stock on hand. Refusal: Business context and a storeroom are required. DEP-0062. Issue quantity cannot exceed on-hand unless a later negative-stock policy is approved. No such policy is approved here. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00344 [documentation-only; Specified with open limitation]: Issue stock from a storeroom
    Operating rule: FEAT-00344 Issue stock from a storeroom. Actor authority: inventory.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by On hand changes only by a recorded movement or an approved count variance. Success: The Inventory and warehouse management record reaches the next allowed state for this action and the change is audited. Refusal: Business context and a storeroom are required. DEP-0062. Issue quantity cannot exceed on-hand unless a later negative-stock policy is approved. No such policy is approved here. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00345 [documentation-only; Specified with open limitation]: Transfer stock between storerooms
    Operating rule: FEAT-00345 Transfer stock between storerooms. Actor authority: inventory.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by On hand changes only by a recorded movement or an approved count variance. Success: The Inventory and warehouse management record reaches the next allowed state for this action and the change is audited. Refusal: Business context and a storeroom are required. DEP-0062. Issue quantity cannot exceed on-hand unless a later negative-stock policy is approved. No such policy is approved here. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.
  - FEAT-00346 [interactive; Specified with open limitation]: Count stock and record a variance
    Operating rule: FEAT-00346 Count stock and record a variance. Actor authority: inventory.manage plus the caller's data scope inside the current business. Preconditions: active account, business membership, entitled and active module, and the current state allowed by On hand changes only by a recorded movement or an approved count variance. Success: The Inventory and warehouse management record reaches the next allowed state for this action and the change is audited. Refusal: Business context and a storeroom are required. DEP-0062. Issue quantity cannot exceed on-hand unless a later negative-stock policy is approved. No such policy is approved here. A refused action leaves the prior state unchanged, returns a validation, permission, or state error, and writes an audit event.

### 7. Required platform services
Business context, audit.
Shared identity, roles, tenant and business context, activation, and audit are required unless this module is itself that service.

### 8. Mandatory functional dependencies
- DEP-0062: depends on MOD-050 (required). If absent: Block stock operations and record the missing business context.

### 9. Optional dependencies
- No optional business dependency is recorded.

### 10. Standalone operation
Inventory needs business context and a storeroom. Procurement is optional.
Minimum master data: the records named in section 4. Required shared services: Business context, audit.
Activation prerequisites: entitlement, active administrator, business context, and mandatory dependencies.
Completion criteria: the terminal state in this lifecycle is reached and audited: On hand changes only by a recorded movement or an approved count variance.
A customer is not required to buy an unrelated management system where the fallback above exists.

### 11. Configuration options
Storeroom and item identity.

### 12. Business-specific policies
A second consumption of the same source document is refused. Stock reduction timing for restaurant sales remains HRS-DEC-006.

### 13. Workflows and use cases
The primary use case is authorized, checked, transitioned, and audited. Transition detail: 07_WORKFLOW_STATE_TRANSITION_SPECIFICATIONS/MOD-042.md.

### 14. Rules and validation
Business context and a storeroom are required. DEP-0062. Issue quantity cannot exceed on-hand unless a later negative-stock policy is approved. No such policy is approved here.
The client may validate. The server revalidates.

### 15. Statuses and transitions
On hand changes only by a recorded movement or an approved count variance.

### 16. Permissions
Primary permission used by this specification: `inventory.manage`. Original PDF codes remain authoritative where the guide named them. Server enforcement is required.

### 17. Integration contracts
Cross-module handoff names source, destination owner, idempotency key, and failure state. See 09_INTEGRATION_CONTRACTS/. Proposed endpoints are not implemented APIs.

### 18. Reporting
On-hand and count variance.

### 19. Failure and recovery
A refused movement leaves the prior quantity.

### 20. Audit requirements
Issue, transfer, count, variance.

### 21. Acceptance criteria
A duplicate consumption of the same source document is refused. A count variance is recorded without deleting the prior quantity.

### 22. Implementation limitations
Restaurant stock timing is open.
Open decisions: HRS-DEC-006
This specification is for review. It is not production code, a selected stack, or a measured performance result.

### 23. Research and requirement traceability
Canonical source: prototype/lib/sim/canonical.json. Dependencies: workzenX-research/04_module_specifications/DEPENDENCY_REGISTER.md. Feature operating rules: 03_PRODUCTION_FUNCTIONAL_SPECIFICATIONS/FEATURE_BEHAVIOR_REGISTER.csv. Requirement rows: 02_MASTER_REQUIREMENT_COMPLETION_REGISTER.csv.
