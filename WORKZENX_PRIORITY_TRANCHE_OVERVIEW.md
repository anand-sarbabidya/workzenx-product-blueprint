# workzenX priority tranche overview

Date: 2026-12-22
Status: Sponsor review package for the first Phase 4 and Phase 5 tranche. Not implementation approval.

## Canonical module reconciliation

The canonical catalog contains 59 modules.

- Original approved business modules: 47, promoted to MOD-001 through MOD-047.
- Shared platform services: 12, promoted to MOD-048 through MOD-059.
- Reconciliation: 47 + 12 = 59.

The 12 shared services are canonical modules because dependency records and specifications need a module identifier. They are not additional business modules. The approved business-module count remains 47.

## Specification status

No module is fully specified. Priority-tranche records are drafts and are not implementation-ready.

| Status | Count | Meaning |
| --- | --- | --- |
| Fully specified | 0 | No module has an approved complete specification. |
| Partially specified | 9 | Draft Phase 4 specifications exist for the authorized tranche. |
| Shared-service dependency only | 5 | Cited as a dependency and not specified in this tranche. |
| Unstarted | 45 | No Phase 4 specification in this tranche. |
| Total | 59 | 0 + 9 + 5 + 45 = 59. |

Remaining modules: 50. Calculation: 59 - 9 partially specified = 50. The 50 remaining modules are 5 shared-service dependency-only modules and 45 unstarted modules.

Business-module reconciliation: 4 of 47 business modules are partially specified. 43 business modules are unstarted. 4 + 43 = 47.

Shared-service reconciliation: 5 of 12 shared services are partially specified, 5 are dependency only, and 2 are unstarted. 5 + 5 + 2 = 12.

## Authorized modules and services

### MOD-050 Tenant and organization structure

- Placement: shared_platform_service
- Specification status: partially specified draft
- Standalone applicability: Shared platform service. Not a standalone business product.
- Features: 13
- Requirements: 13
- Workflows owned in the workflow register: 3
- Use cases owned in the use-case register: 1
- Submodules specified:
  - SUB-0074 Tenant and organization structure operations

### MOD-048 Identity and access

- Placement: shared_platform_service
- Specification status: partially specified draft
- Standalone applicability: Shared platform service. Not a standalone business product.
- Features: 4
- Requirements: 4
- Workflows owned in the workflow register: 2
- Use cases owned in the use-case register: 1
- Submodules specified:
  - SUB-0072 Identity and access operations

### MOD-049 Roles and permissions

- Placement: shared_platform_service
- Specification status: partially specified draft
- Standalone applicability: Shared platform service. Not a standalone business product.
- Features: 4
- Requirements: 4
- Workflows owned in the workflow register: 2
- Use cases owned in the use-case register: 2
- Submodules specified:
  - SUB-0073 Roles and permissions operations

### MOD-057 Master data and configuration

- Placement: shared_platform_service
- Specification status: partially specified draft
- Standalone applicability: Shared platform service. Not a standalone business product.
- Features: 5
- Requirements: 5
- Workflows owned in the workflow register: 2
- Use cases owned in the use-case register: 2
- Submodules specified:
  - SUB-0081 Master data and configuration operations

### MOD-029 Human resource and employee management

- Placement: business_module
- Specification status: partially specified draft
- Standalone applicability: viable_standalone_candidate
- Features: 7
- Requirements: 7
- Workflows owned in the workflow register: 3
- Use cases owned in the use-case register: 1
- Submodules specified:
  - SUB-0043 Employee records and organization membership
  - SUB-0044 HR approvals and self-service

### MOD-031 Attendance and time management

- Placement: business_module
- Specification status: partially specified draft
- Standalone applicability: viable_standalone_candidate
- Features: 15
- Requirements: 15
- Workflows owned in the workflow register: 5
- Use cases owned in the use-case register: 3
- Submodules specified:
  - SUB-0046 Clock events
  - SUB-0047 Time-card and timesheet approval

### MOD-025 Configurable workflow management

- Placement: business_module
- Specification status: partially specified draft
- Standalone applicability: viable_standalone_candidate
- Features: 12
- Requirements: 12
- Workflows owned in the workflow register: 4
- Use cases owned in the use-case register: 2
- Submodules specified:
  - SUB-0036 Workflow design and execution
  - SUB-0037 Workflow versioning and approvals

### MOD-051 Shared workflow execution service

- Placement: shared_platform_service
- Specification status: partially specified draft
- Standalone applicability: Shared platform service. Not a standalone business product.
- Features: 1
- Requirements: 1
- Workflows owned in the workflow register: 2
- Use cases owned in the use-case register: 0
- Submodules specified:
  - SUB-0075 Shared workflow execution service operations

### MOD-023 Task management

- Placement: business_module
- Specification status: partially specified draft
- Standalone applicability: viable_standalone_candidate
- Features: 24
- Requirements: 24
- Workflows owned in the workflow register: 5
- Use cases owned in the use-case register: 4
- Submodules specified:
  - SUB-0032 Work items and assignment
  - SUB-0033 Task templates and recurring work

## Feature and requirement counts by module

| Module | Features | Requirements | Workflows | Use cases |
| --- | --- | --- | --- | --- |
| MOD-050 | 13 | 13 | 3 | 1 |
| MOD-048 | 4 | 4 | 2 | 1 |
| MOD-049 | 4 | 4 | 2 | 2 |
| MOD-057 | 5 | 5 | 2 | 2 |
| MOD-029 | 7 | 7 | 3 | 1 |
| MOD-031 | 15 | 15 | 5 | 3 |
| MOD-025 | 12 | 12 | 4 | 2 |
| MOD-051 | 1 | 1 | 2 | 0 |
| MOD-023 | 24 | 24 | 5 | 4 |
| Total | 85 | 85 | 28 | 16 |

Priority features and requirements both total 85. Workflow totals include the four cross-module workflows under the module recorded as their owner. Use-case totals include the five demonstration use cases under the module recorded as their owner. MOD-051 has workflows and no dedicated use case.

Canonical features outside this tranche: 152. Calculation: 237 - 85 = 152. Those features have no priority-tranche requirement.

## Dependencies

- Attendance requires identity, roles, tenant context, and module activation. HRM is optional. If HRM is absent, attendance uses a minimum employee record.
- Task Management requires identity, roles, and tenant context. Workflow approval is optional. A minimum assignee identity is enough; full HRM is not required.
- Configurable workflow management requires the shared workflow execution service.
- Roles require tenant and business context.
- Notifications, audit, import and export, reporting, and mobile access are identified dependencies. Their modules are not specified in this tranche.
- Hotel PMS is not required for the priority modules.

## Standalone product applicability

- MOD-031 Attendance and time management: standalone candidate. It can operate without Hotel PMS, payroll, task management, or full HRM.
- MOD-023 Task management: standalone candidate. It can operate without attendance, payroll, Hotel PMS, or full HRM when a minimum assignee identity exists.
- MOD-025 Configurable workflow management: standalone candidate for configurable business workflows. It uses the shared workflow runtime.
- MOD-029 Human resource and employee management: standalone candidate for employee records. Other modules may consume employee identity without requiring every customer to buy HRM.
- MOD-048, MOD-049, MOD-050, MOD-051, and MOD-057 are shared platform services, not standalone business products.

## Unresolved business decisions

- MBD-001 through MBD-010 remain proposed.
- Whether a business is always a legal entity is unconfirmed.
- Shared versus business-specific master data is unconfirmed.
- Cross-business grants are drafted as explicit permissions. The grant model is not approved architecture.
- All 26 research gaps remain open.
- 38 mandate seed items remain unresolved. FSEED-041 and FSEED-046 were specified as stakeholder-requested functions and remain open for evidence.

## Remaining modules

### Shared-service dependency only

- MOD-052 Notifications
- MOD-053 Audit and change history
- MOD-055 Data import and export
- MOD-056 Reporting services
- MOD-059 Localization and mobile access

### Unstarted shared services

- MOD-054 Integration and API gateway
- MOD-058 Payment integration service

### Unstarted business modules

- MOD-001 Hotel property management
- MOD-002 Room management
- MOD-003 Reservation management
- MOD-004 Front desk and night audit
- MOD-005 Guest folio and billing
- MOD-006 Housekeeping management
- MOD-007 Channel management
- MOD-008 Direct booking
- MOD-009 Central reservations
- MOD-010 Revenue management
- MOD-011 Hotel content management
- MOD-012 Market intelligence and rate parity
- MOD-013 Customer relationship management
- MOD-014 Loyalty and rewards
- MOD-015 Guest communication and concierge
- MOD-016 Reputation and guest feedback
- MOD-017 Restaurant management
- MOD-018 Point of sale
- MOD-019 Dining reservations
- MOD-020 Spa and wellness
- MOD-021 Golf and recreation
- MOD-022 Sales and event management
- MOD-024 Project management
- MOD-026 Hotel service requests
- MOD-027 Maintenance management and CMMS
- MOD-028 Asset management
- MOD-030 Recruitment
- MOD-032 Leave management
- MOD-033 Workforce scheduling
- MOD-034 Payroll management
- MOD-035 Learning management
- MOD-036 Accounting management
- MOD-037 Expense management
- MOD-038 Budgeting and forecasting
- MOD-039 Payment management
- MOD-040 Business intelligence
- MOD-041 Procurement management
- MOD-042 Inventory and warehouse management
- MOD-043 Membership and club management
- MOD-044 Parking and valet
- MOD-045 Guest technology and access
- MOD-046 Sustainability and energy
- MOD-047 Casino hospitality integration

Unstarted module count: 43 business modules + 2 shared services = 45.

## Remaining submodules

Canonical submodules: 83 = 71 business submodules + 12 shared-service placement submodules.
Specified in this tranche: 13 = 8 business submodules + 5 placement submodules.
Remaining submodules: 70. Calculation: 83 - 13 = 70.
Those 70 are 63 unspecified business submodules and 7 unspecified placement submodules. 63 + 7 = 70.

- SUB-0001 Property operating controls (MOD-001)
- SUB-0002 Room inventory and status (MOD-002)
- SUB-0003 Room allocation (MOD-002)
- SUB-0004 Room availability and restrictions (MOD-002)
- SUB-0005 Individual reservations (MOD-003)
- SUB-0006 Group and block reservations (MOD-003)
- SUB-0007 Rates and packages (MOD-003)
- SUB-0008 Check-in and check-out (MOD-004)
- SUB-0009 Night audit and cashier close (MOD-004)
- SUB-0010 Folio charges and adjustments (MOD-005)
- SUB-0011 Folio settlement and invoicing (MOD-005)
- SUB-0012 Cleaning assignment and status (MOD-006)
- SUB-0013 Housekeeping inspection and exceptions (MOD-006)
- SUB-0014 Channel inventory publication (MOD-007)
- SUB-0015 Booking engine (MOD-008)
- SUB-0016 Central reservation intake (MOD-009)
- SUB-0017 Price controls and upload (MOD-010)
- SUB-0018 Content and media (MOD-011)
- SUB-0019 Market comparison and parity (MOD-012)
- SUB-0020 Customer and account profiles (MOD-013)
- SUB-0021 Pipelines, campaigns, and sales activity (MOD-013)
- SUB-0022 Tiers, awards, and claims (MOD-014)
- SUB-0023 Guest messages and concierge (MOD-015)
- SUB-0024 Reviews and feedback (MOD-016)
- SUB-0025 Restaurant operations (MOD-017)
- SUB-0026 Outlet checks and menu (MOD-018)
- SUB-0027 Dining booking (MOD-019)
- SUB-0028 Spa schedule (MOD-020)
- SUB-0029 Tee sheet and multi-course operations (MOD-021)
- SUB-0030 Event booking (MOD-022)
- SUB-0031 Group opportunity intelligence (MOD-022)
- SUB-0034 Projects and workspaces (MOD-024)
- SUB-0035 Dependencies, statuses, and delivery (MOD-024)
- SUB-0038 Guest and internal requests (MOD-026)
- SUB-0039 Shift handover and item tracking (MOD-026)
- SUB-0040 Work orders (MOD-027)
- SUB-0041 Preventive maintenance (MOD-027)
- SUB-0042 Asset register (MOD-028)
- SUB-0045 Job posting and hiring intake (MOD-030)
- SUB-0048 Leave requests and balances (MOD-032)
- SUB-0049 Leave approval (MOD-032)
- SUB-0050 Shift planning and publication (MOD-033)
- SUB-0051 Labor forecast (MOD-033)
- SUB-0052 Regular and multi-location payroll (MOD-034)
- SUB-0053 Off-cycle payroll (MOD-034)
- SUB-0054 Training assignment (MOD-035)
- SUB-0055 Invoices and receivables (MOD-036)
- SUB-0056 Accounting actuals (MOD-036)
- SUB-0057 Expense reports (MOD-037)
- SUB-0058 Budgets and forecasts (MOD-038)
- SUB-0059 Payment capture and refund (MOD-039)
- SUB-0060 Payment fraud review (MOD-039)
- SUB-0061 Operational performance reporting (MOD-040)
- SUB-0062 Requisitions and purchase orders (MOD-041)
- SUB-0063 Procurement approval (MOD-041)
- SUB-0064 Storerooms and sites (MOD-042)
- SUB-0065 Membership operations (MOD-043)
- SUB-0066 Parking access (MOD-044)
- SUB-0067 Digital keys and access (MOD-045)
- SUB-0068 Guest Wi-Fi and in-room media (MOD-045)
- SUB-0069 Energy control (MOD-046)
- SUB-0070 Sustainability records (MOD-046)
- SUB-0071 Casino and hotel data exchange (MOD-047)
- SUB-0076 Notifications operations (MOD-052)
- SUB-0077 Audit and change history operations (MOD-053)
- SUB-0078 Integration and API gateway operations (MOD-054)
- SUB-0079 Data import and export operations (MOD-055)
- SUB-0080 Reporting services operations (MOD-056)
- SUB-0082 Payment integration service operations (MOD-058)
- SUB-0083 Localization and mobile access operations (MOD-059)

## Limits

This overview does not approve commercial packaging, technical architecture, data architecture, pricing, or implementation.
The review package does not start another specification tranche.
