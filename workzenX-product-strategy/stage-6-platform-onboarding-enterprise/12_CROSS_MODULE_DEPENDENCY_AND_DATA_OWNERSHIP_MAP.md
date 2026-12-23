# Cross-module dependency and data ownership map

Date: 2026-12-23
Status: Functional ownership map. Not a database design.
Existing dependency identifiers are reused. New relationships that are not yet canonical dependencies are marked proposed.

## Ownership

| Record | Owning capability | May be read by | Must not be rewritten by |
| --- | --- | --- | --- |
| Customer entitlement | Platform configuration, MOD-057 | Tenant administrator during selection | Workspace users |
| Tenant and customer status | MOD-050 | Identity and module activation | A business module |
| Company profile | MOD-050 | Tenant administrator | Operational modules |
| Legal entity | MOD-050, pending MBD-002 | Accounting and business setup | A workspace template |
| Business unit | MOD-050 | Its own workspace | Another business unit |
| Branch or location | MOD-050, pending MBD-003 | The parent business | Another business |
| Workspace instance | The business workspace | Members of that workspace | A later global template edit |
| User account | MOD-048 | Membership and role services | Business modules |
| Employee record | MOD-029 or minimum local record | Attendance, tasks, and HR | Module activation |
| Role assignment | MOD-049 | Authorization checks | Entitlement changes |
| Module activation | MOD-057 for the workspace | Every module in that workspace | A user role |
| Workflow definition | MOD-025 | MOD-051 after publication | A running business record |
| Running workflow | MOD-051 and the owning module | Assignees and auditors | A later unpublished edit |
| Task | MOD-023 | The assignee's business | A hotel or restaurant owning record, unless the later decision transfers that work |
| Project | MOD-024 | Project members | Task completion alone |
| Purchase order | MOD-041 | Inventory on receipt | Inventory count |
| Stock balance | MOD-042 | Restaurant, hotel, and procurement readers | Purchase-order confirmation alone |
| Customer profile | MOD-013 | Operational modules when linked | Stay or check settlement |
| Work order | MOD-027 | Hotel or restaurant readers | Room sellability |
| Accounting document | MOD-036 | Authorized finance roles | Operational charge posting, unless accounting is active and the handoff is accepted |
| Payment record | MOD-039 | Folio, check, and accounting readers | MOD-058, which only connects the provider |
| Audit record | MOD-053 | Authorized reviewers | The original actor after the fact |

## Dependencies used by onboarding and first operation

| ID | Relationship | Effect if missing |
| --- | --- | --- |
| DEP-0001 to DEP-0004 | Attendance requires identity, roles, tenant structure, and entitlement | Clocking is blocked |
| DEP-0005 | Attendance may use a minimum local employee record | HRM is not required |
| DEP-0006 to DEP-0008 | Tasks require identity, roles, and business context | Assignment is blocked |
| DEP-0009 | Configurable workflow is optional for basic tasks | Task Management still operates |
| DEP-0010 | Published workflows require MOD-051 | Workflow execution is blocked |
| DEP-0012 | Roles require tenant and business scope | Role assignment is blocked |
| DEP-0048 | Folio requires a stay | Applies only when hotel folio is active |
| DEP-0054 | Hotel request may use tasks without transferring ownership | Hotel request remains the owning record |
| DEP-0095 | Restaurant requires business context | Restaurant service is blocked |

## Proposed relationships, not yet canonical

| Proposed ID | Relationship | Why recorded |
| --- | --- | --- |
| PX-DEP-001 | Workspace activation requires an Active tenant administrator | Proposed workzenX invariant. Invitation acceptance is evidenced by PX-SRC-002 and PX-SRC-012. The first-administrator bootstrap is not a quoted competitor procedure |
| PX-DEP-002 | Module activation requires entitlement and dependency resolution | PX-SRC-001, PX-SRC-008 |
| PX-DEP-003 | Operational action requires Active account, workspace membership, activated module, and role | PX-SRC-010, PX-SRC-014 |
| PX-DEP-004 | Inventory receipt requires a confirmed purchase order when the receipt is order-based | PX-SRC-007 |
| PX-DEP-005 | A new business workspace does not inherit another business workspace's modules | FEAT-00217, MBD-009 open |

These proposed relationships are inputs to later reconciliation. They are not added to `module_dependencies.csv` in this tranche.

## Data isolation still open

MBD-005 and MBD-008 remain open. The map requires each record to name its owner and scope. It does not decide which master data is shared across businesses.
