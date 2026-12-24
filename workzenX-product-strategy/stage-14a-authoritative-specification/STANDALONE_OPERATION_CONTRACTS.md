# Standalone operation contracts

Date: 2026-12-24
A customer may activate one management system without the full suite. Platform identity, roles, tenant context, and master data remain required platform services.

## MOD-001 Hotel property management

- Standalone capability: Hotel property management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-003, MOD-002, MOD-004, MOD-005, MOD-006
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-002 Room management

- Standalone capability: Room management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-003 Reservation management

- Standalone capability: Reservation management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-002
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-004 Front desk and night audit

- Standalone capability: Front desk and night audit performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-003, MOD-002
- Optional integrations: MOD-005
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-005 Guest folio and billing

- Standalone capability: Guest folio and billing performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-004
- Optional integrations: MOD-036, MOD-039, MOD-058
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-006 Housekeeping management

- Standalone capability: Housekeeping management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-002, MOD-027
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-007 Channel management

- Standalone capability: Channel management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-054
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-008 Direct booking

- Standalone capability: Direct booking performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-003
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-009 Central reservations

- Standalone capability: Central reservations performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-003
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-010 Revenue management

- Standalone capability: Revenue management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-007
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-011 Hotel content management

- Standalone capability: Hotel content management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-008
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-012 Market intelligence and rate parity

- Standalone capability: Market intelligence and rate parity performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-010
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-013 Customer relationship management

- Standalone capability: Customer relationship management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-014 Loyalty and rewards

- Standalone capability: Loyalty and rewards performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-013
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-015 Guest communication and concierge

- Standalone capability: Guest communication and concierge performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-003
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-016 Reputation and guest feedback

- Standalone capability: Reputation and guest feedback performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-013
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-017 Restaurant management

- Standalone capability: Restaurant management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: MOD-018
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-018 Point of sale

- Standalone capability: Point of sale performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-039
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-019 Dining reservations

- Standalone capability: Dining reservations performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-017
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-020 Spa and wellness

- Standalone capability: Spa and wellness performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-013
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-021 Golf and recreation

- Standalone capability: Golf and recreation performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-043
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-022 Sales and event management

- Standalone capability: Sales and event management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-013
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-023 Task management

- Standalone capability: Task management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-048, MOD-049, MOD-050, MOD-052, MOD-053, MOD-055, MOD-057
- Optional integrations: MOD-025
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-024 Project management

- Standalone capability: Project management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-048, MOD-050
- Optional integrations: MOD-023
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-025 Configurable workflow management

- Standalone capability: Configurable workflow management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-051, MOD-048, MOD-049, MOD-050
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-026 Hotel service requests

- Standalone capability: Hotel service requests performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: MOD-023
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-027 Maintenance management and CMMS

- Standalone capability: Maintenance management and CMMS performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-006, MOD-028, MOD-042, MOD-002
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-028 Asset management

- Standalone capability: Asset management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-029 Human resource and employee management

- Standalone capability: Human resource and employee management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-030 Recruitment

- Standalone capability: Recruitment performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: MOD-029
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-031 Attendance and time management

- Standalone capability: Attendance and time management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-048, MOD-049, MOD-050, MOD-057, MOD-052, MOD-053, MOD-055, MOD-056
- Optional integrations: MOD-029, MOD-059
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-032 Leave management

- Standalone capability: Leave management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-029, MOD-034, MOD-033
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-033 Workforce scheduling

- Standalone capability: Workforce scheduling performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: MOD-032
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-034 Payroll management

- Standalone capability: Payroll management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-055, MOD-059
- Optional integrations: MOD-032, MOD-031
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-035 Learning management

- Standalone capability: Learning management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-023
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-036 Accounting management

- Standalone capability: Accounting management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: MOD-005
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-037 Expense management

- Standalone capability: Expense management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-023
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-038 Budgeting and forecasting

- Standalone capability: Budgeting and forecasting performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-036
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-039 Payment management

- Standalone capability: Payment management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-058, MOD-005
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-040 Business intelligence

- Standalone capability: Business intelligence performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-041 Procurement management

- Standalone capability: Procurement management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-042
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-042 Inventory and warehouse management

- Standalone capability: Inventory and warehouse management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-043 Membership and club management

- Standalone capability: Membership and club management performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-039
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-044 Parking and valet

- Standalone capability: Parking and valet performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-039
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-045 Guest technology and access

- Standalone capability: Guest technology and access performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-002
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-046 Sustainability and energy

- Standalone capability: Sustainability and energy performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-002
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-047 Casino hospitality integration

- Standalone capability: Casino hospitality integration performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: MOD-013
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-048 Identity and access

- Standalone capability: Identity and access performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-049 Roles and permissions

- Standalone capability: Roles and permissions performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-050 Tenant and organization structure

- Standalone capability: Tenant and organization structure performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-051 Shared workflow execution service

- Standalone capability: Shared workflow execution service performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-052 Notifications

- Standalone capability: Notifications performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-053 Audit and change history

- Standalone capability: Audit and change history performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-054 Integration and API gateway

- Standalone capability: Integration and API gateway performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-050
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-055 Data import and export

- Standalone capability: Data import and export performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-056 Reporting services

- Standalone capability: Reporting services performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-057 Master data and configuration

- Standalone capability: Master data and configuration performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-058 Payment integration service

- Standalone capability: Payment integration service performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: MOD-039
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.

## MOD-059 Localization and mobile access

- Standalone capability: Localization and mobile access performs its own feature contracts when entitled and activated.
- Required platform or module dependencies: Platform identity, roles, and tenant context.
- Optional integrations: None recorded. Inactive related modules do not block local completion.
- Integrated behavior: an active related module may read the committed record. An inactive related module leaves the handoff pending or unavailable.
- Refusal: a missing mandatory dependency blocks only the operation that needs it and names the missing module.
