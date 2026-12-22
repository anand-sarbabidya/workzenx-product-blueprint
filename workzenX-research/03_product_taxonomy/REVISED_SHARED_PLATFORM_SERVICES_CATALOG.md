# Revised shared platform services catalog

Date: 2026-12-22
Status: Provisional. Shared services are not standalone products.

| Service | Parent domain | Name | Purpose |
| --- | --- | --- | --- |
| R3V-001 | R3D-10 | Identity and access | Authenticate users and assign applications. |
| R3V-002 | R3D-10 | Roles and permissions | Scope actions by role and business. |
| R3V-003 | R3D-10 | Tenant and organization structure | Represent tenant, legal entity, business, and unit membership. |
| R3V-004 | R3D-10 | Shared workflow execution service | Provide common workflow runtime used by business modules. |
| R3V-005 | R3D-10 | Notifications | Deliver operational notices. |
| R3V-006 | R3D-10 | Audit and change history | Record changes and version history. |
| R3V-007 | R3D-10 | Integration and API gateway | Connect external systems and APIs. |
| R3V-008 | R3D-10 | Data import and export | Import and export operational data. |
| R3V-009 | R3D-10 | Reporting services | Produce operational and consolidated reports. |
| R3V-010 | R3D-10 | Master data and configuration | Hold shared configuration and master-data controls. |
| R3V-011 | R3D-10 | Payment integration service | Connect payment providers without owning the business payment process. |
| R3V-012 | R3D-10 | Localization and mobile access | Support language, currency, and mobile use. |

Configurable workflow management is business module R3M-025. R3V-004 is the shared runtime that modules may use internally.

Business-facing payment management is R3M-039. Payment provider connection is R3V-011.

Customer master data is owned functionally by CRM profile management and constrained by shared master-data policy under proposed MBD-005.
