# Expanded standalone product candidate catalog

Date: 2026-12-22
Status: Revised provisional commercial assessment. Not an approved product catalog.

The original mandate asks that major functional modules be independently configurable and independently marketable where viable. This catalog assesses that objective. It does not approve every candidate as a separate product.

No unsupported claim of commercial independence is made. Competitor sale of a similar product is a market signal, not a workzenX packaging decision. Deployment architecture is not used as the packaging decision.

Structured records: [datasets/provisional_standalone_candidates.csv](datasets/provisional_standalone_candidates.csv).

| Candidate | Name | Functional basis | Classification | Justification |
| --- | --- | --- | --- | --- |
| R3P-001 | Attendance Management System | R3M-031 | viable_standalone_candidate | Clock-in, location controls, time-card review, and timesheet approval are evidenced. Payroll can remain a separate product. |
| R3P-002 | Human Resource Management System | R3M-029 | viable_standalone_candidate | HR approvals, organization membership, and workforce records are evidenced. Several HR seeds remain deferred. |
| R3P-003 | Employee Management System | R3S-043 | dependent_component | Employee records are required by HR, attendance, leave, scheduling, and payroll. A separate employee product is not approved. |
| R3P-004 | Payroll Management System | R3M-034 | viable_standalone_candidate | Regular, multi-location, and off-cycle payroll are evidenced. ADP evidence is dated. Regional payroll rules remain incomplete. |
| R3P-005 | Leave Management System | R3M-032 | viable_standalone_candidate | Request, approval, balances, and policies are evidenced. Leave depends on employee identity. |
| R3P-006 | Workforce Scheduling System | R3M-033 | viable_standalone_candidate | Shift creation, publication, draft schedules, and labor forecast are evidenced. |
| R3P-007 | Task Management System | R3M-023 | viable_standalone_candidate | Work items, templates, assignment, and collaboration are evidenced. Task management is distinct from workflow runtime. |
| R3P-008 | Project Management System | R3M-024 | viable_standalone_candidate | Workspaces, views, dependencies, and status transitions are evidenced. Testing and delivery workflows are proposed, not verified. |
| R3P-009 | Configurable Workflow Management System | R3M-025 | viable_standalone_candidate | Workflow runs, approvals, conditions, and version control are evidenced. Shared runtime remains a platform service. |
| R3P-010 | Room Management System | R3M-002 | candidate_requiring_additional_evidence | Room status and allocation are evidenced inside PMS products. Independent room-management commercialization is not established. |
| R3P-011 | Reservation Management System | R3M-003 | viable_standalone_candidate | Reservation create, change, and cancel are widely evidenced. Inventory and rates remain dependencies. |
| R3P-012 | Housekeeping Management System | R3M-006 | viable_standalone_candidate | Housekeeping products are marketed separately. Several examined procedures remain partial or dated. |
| R3P-013 | Hotel Property Management System | R3M-001 | industry_solution_bundle | PMS products coordinate stay modules. The suite is a commercial bundle and does not replace the underlying modules. |
| R3P-014 | Maintenance Management and CMMS | R3M-027 | viable_standalone_candidate | Work-order and preventive-maintenance evidence exists. Hotel and horizontal work orders share concepts without being identical products. |
| R3P-015 | Asset Management System | R3M-028 | candidate_requiring_additional_evidence | Asset registration is evidenced as a maintenance prerequisite. A complete asset product is not established. |
| R3P-016 | Inventory and Warehouse Management System | R3M-042 | viable_standalone_candidate | Storeroom and site evidence exists. Receiving, transfer, and reconciliation remain unevidenced. |
| R3P-017 | Procurement Management System | R3M-041 | viable_standalone_candidate | Requisition, purchase order, and approval evidence exists. Supplier and receiving depth is incomplete. |
| R3P-018 | Accounting Management System | R3M-036 | viable_standalone_candidate | Invoice and receivable evidence exists. Ledger, payables, cash, and reconciliation remain incomplete. |
| R3P-019 | Expense Management System | R3M-037 | viable_standalone_candidate | Expense submission is evidenced. One Sage page says its Intacct edition is not sold standalone; that is competitor packaging, not a workzenX decision. |
| R3P-020 | Customer Relationship Management System | R3M-013 | viable_standalone_candidate | Common CRM is proposed, with hospitality profile extensions. Hospitality CRM procedures remain limited. |
| R3P-021 | Restaurant Management System | R3M-017 | candidate_requiring_additional_evidence | Current evidence is stronger for POS and dining reservations than for full restaurant operations. |
| R3P-022 | Point of Sale System | R3M-018 | viable_standalone_candidate | Outlet payment and menu evidence exists. Kitchen and recipe functions remain unevidenced. |
| R3P-023 | Channel Management System | R3M-007 | viable_standalone_candidate | Channel inventory evidence exists and depends on an inventory source. |
| R3P-024 | Direct Booking System | R3M-008 | viable_standalone_candidate | Booking-widget evidence exists. The website boundary remains open. |
| R3P-025 | Revenue Management System | R3M-010 | viable_standalone_candidate | Price control and upload are evidenced. IDeaS remains overview-only. |
| R3P-026 | Sales and Event Management System | R3M-022 | viable_standalone_candidate | Event creation evidence is dated and partial. |
| R3P-027 | Dining Reservation System | R3M-019 | viable_standalone_candidate | Dining booking evidence is partially verified from a dated training PDF. |
| R3P-028 | Learning Management System | R3M-035 | candidate_requiring_additional_evidence | Training assignment evidence is overview-only. |
| R3P-029 | Payment Management | R3M-039 | dependent_component | Business payment functions depend on payment providers. Independent commercialization is not supported. |
| R3P-030 | Payment integration service | R3V-011 | shared_platform_service | Provider connection is a reusable integration service and does not own the business payment process. |
| R3P-031 | Casino hospitality integration | R3M-047 | candidate_requiring_additional_evidence | The OASIS page returned HTTP 403. No capability was recorded. |
| R3P-032 | Central Reservation System | R3M-009 | viable_standalone_candidate | Central reservation evidence is partial. Inventory remains a dependency. |
| R3P-033 | Budgeting and Forecasting System | R3M-038 | viable_standalone_candidate | Budget and rolling-forecast evidence exists. FairPlanner procedures were not found. |
| R3P-034 | Hotel service request operations | R3M-026 | dependent_component | Hotel requests depend on stay context and are distinct from general task management. |
| R3P-035 | Front desk and night audit | R3M-004 | dependent_component | Arrival, departure, and business-date close depend on the reservation and folio. |
| R3P-036 | Guest folio and billing | R3M-005 | dependent_component | Folio settlement depends on the stay and on payment management. |
