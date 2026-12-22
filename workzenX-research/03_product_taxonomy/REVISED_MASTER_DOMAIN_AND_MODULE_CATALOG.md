# Revised master domain and module catalog

Date: 2026-12-22
Status: Revised provisional draft for sponsor approval. Not approved.

Identifiers use the R3 prefix. They are not canonical DOM, MOD, SUB, or FEAT identifiers. Canonical taxonomy tables remain empty.

The first provisional draft is preserved in [first_draft/](first_draft/). This revision does not reopen Phase 1 or Phase 2.

Functional ownership, commercial packaging, and technical implementation remain separate decisions.

Structured records: [datasets/provisional_domains.csv](datasets/provisional_domains.csv), [datasets/provisional_modules.csv](datasets/provisional_modules.csv), [datasets/provisional_relationships.csv](datasets/provisional_relationships.csv).

## Domains

| Domain | Name | Purpose |
| --- | --- | --- |
| R3D-01 | Property stay operations | Run rooms, reservations, front desk, folios, and housekeeping. |
| R3D-02 | Distribution and revenue | Sell and price inventory across direct and indirect channels. |
| R3D-03 | Guest and customer relationships | Hold customer records and manage guest communication. |
| R3D-04 | Outlets, events, and leisure | Operate restaurants, dining, spa, golf, and events. |
| R3D-05 | Work, maintenance, and assets | Manage tasks, projects, service requests, maintenance, and assets. |
| R3D-06 | People and workforce | Employ, schedule, attend, leave, pay, and train people. |
| R3D-07 | Finance and performance | Account, budget, expense, pay, and report. |
| R3D-08 | Procurement and inventory | Buy, receive, store, and consume stock. |
| R3D-09 | Specialist operations | Cover membership, parking, guest technology, sustainability, and casino integration. |
| R3D-10 | Shared platform | Provide services used by more than one business module. |

## Modules

| Module | Parent domain | Name | Commercial classification | Purpose |
| --- | --- | --- | --- | --- |
| R3M-001 | R3D-01 | Hotel property management | industry_solution_bundle | Coordinate a lodging stay across reservations, rooms, front desk, and folio. |
| R3M-002 | R3D-01 | Room management | candidate_requiring_additional_evidence | Control room inventory, status, allocation, and availability. |
| R3M-003 | R3D-01 | Reservation management | viable_standalone_candidate | Create, change, and cancel lodging reservations, including groups. |
| R3M-004 | R3D-01 | Front desk and night audit | dependent_component | Check guests in and out and close the business date. |
| R3M-005 | R3D-01 | Guest folio and billing | dependent_component | Post, adjust, transfer, settle, and invoice guest charges. |
| R3M-006 | R3D-01 | Housekeeping management | viable_standalone_candidate | Assign and track room cleaning and inspection. |
| R3M-007 | R3D-02 | Channel management | viable_standalone_candidate | Publish availability, rates, and restrictions to channels. |
| R3M-008 | R3D-02 | Direct booking | viable_standalone_candidate | Accept bookings on the business's own channel. |
| R3M-009 | R3D-02 | Central reservations | viable_standalone_candidate | Hold and sell inventory above one property. |
| R3M-010 | R3D-02 | Revenue management | viable_standalone_candidate | Set and publish selling prices. |
| R3M-011 | R3D-02 | Hotel content management | candidate_requiring_additional_evidence | Maintain and distribute property content. |
| R3M-012 | R3D-02 | Market intelligence and rate parity | candidate_requiring_additional_evidence | Compare market rates and monitor parity. |
| R3M-013 | R3D-03 | Customer relationship management | viable_standalone_candidate | Manage customer records, accounts, pipelines, and campaigns. |
| R3M-014 | R3D-03 | Loyalty and rewards | candidate_requiring_additional_evidence | Recognize and reward repeat customers. |
| R3M-015 | R3D-03 | Guest communication and concierge | candidate_requiring_additional_evidence | Message guests and plan guest services. |
| R3M-016 | R3D-03 | Reputation and guest feedback | candidate_requiring_additional_evidence | Collect and review guest feedback. |
| R3M-017 | R3D-04 | Restaurant management | candidate_requiring_additional_evidence | Operate a restaurant beyond the payment register. |
| R3M-018 | R3D-04 | Point of sale | viable_standalone_candidate | Take outlet orders and payments. |
| R3M-019 | R3D-04 | Dining reservations | viable_standalone_candidate | Book restaurant tables and dining visits. |
| R3M-020 | R3D-04 | Spa and wellness | candidate_requiring_additional_evidence | Schedule spa services. |
| R3M-021 | R3D-04 | Golf and recreation | candidate_requiring_additional_evidence | Operate tee sheets and recreation bookings. |
| R3M-022 | R3D-04 | Sales and event management | viable_standalone_candidate | Sell and deliver events, groups, and meetings. |
| R3M-023 | R3D-05 | Task management | viable_standalone_candidate | Create, assign, and complete user-facing work items. |
| R3M-024 | R3D-05 | Project management | viable_standalone_candidate | Organize projects, work items, dependencies, and delivery status. |
| R3M-025 | R3D-05 | Configurable workflow management | viable_standalone_candidate | Design, version, and run configurable workflows. |
| R3M-026 | R3D-05 | Hotel service requests | dependent_component | Handle guest and internal hotel requests, handovers, and lost items. |
| R3M-027 | R3D-05 | Maintenance management and CMMS | viable_standalone_candidate | Plan and complete maintenance and preventive work. |
| R3M-028 | R3D-05 | Asset management | candidate_requiring_additional_evidence | Register and maintain assets used by operations. |
| R3M-029 | R3D-06 | Human resource and employee management | viable_standalone_candidate | Hold employee records, organization membership, and HR processes. |
| R3M-030 | R3D-06 | Recruitment | candidate_requiring_additional_evidence | Post jobs and collect applicants. |
| R3M-031 | R3D-06 | Attendance and time management | viable_standalone_candidate | Clock time, review time cards, and approve timesheets. |
| R3M-032 | R3D-06 | Leave management | viable_standalone_candidate | Request, approve, and balance employee leave. |
| R3M-033 | R3D-06 | Workforce scheduling | viable_standalone_candidate | Build, forecast, and publish work schedules. |
| R3M-034 | R3D-06 | Payroll management | viable_standalone_candidate | Run regular, multi-location, and off-cycle payroll. |
| R3M-035 | R3D-06 | Learning management | candidate_requiring_additional_evidence | Assign and track training. |
| R3M-036 | R3D-07 | Accounting management | viable_standalone_candidate | Record invoices, receivables, and accounting actuals. |
| R3M-037 | R3D-07 | Expense management | viable_standalone_candidate | Submit and approve expense reports. |
| R3M-038 | R3D-07 | Budgeting and forecasting | viable_standalone_candidate | Prepare budgets and rolling forecasts. |
| R3M-039 | R3D-07 | Payment management | dependent_component | Record business-facing payments, refunds, and fraud review. |
| R3M-040 | R3D-07 | Business intelligence | candidate_requiring_additional_evidence | Import operational actuals and review performance. |
| R3M-041 | R3D-08 | Procurement management | viable_standalone_candidate | Request, order, and approve purchases. |
| R3M-042 | R3D-08 | Inventory and warehouse management | viable_standalone_candidate | Hold stock in storerooms and sites. |
| R3M-043 | R3D-09 | Membership and club management | candidate_requiring_additional_evidence | Manage membership operations and billing. |
| R3M-044 | R3D-09 | Parking and valet | candidate_requiring_additional_evidence | Control parking access and payment. |
| R3M-045 | R3D-09 | Guest technology and access | candidate_requiring_additional_evidence | Issue access, Wi-Fi, and in-room media. |
| R3M-046 | R3D-09 | Sustainability and energy | candidate_requiring_additional_evidence | Control guestroom energy and collect sustainability data. |
| R3M-047 | R3D-09 | Casino hospitality integration | candidate_requiring_additional_evidence | Exchange casino and hotel guest data. Current product page was inaccessible. |

Commercial classification is a review assessment. It is not an approved product catalog. No module is claimed to be commercially independent beyond the limits recorded in the standalone catalog.
