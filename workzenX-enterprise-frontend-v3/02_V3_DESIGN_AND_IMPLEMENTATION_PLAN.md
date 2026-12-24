# V3 design and implementation plan

Date: 2026-12-24
Status: Plan presented before build. The redesigned prototype is not built. Not a production system.

## Purpose

Create an interactive workzenX enterprise prototype that a reviewer can use as an operating application. Research references stay available on demand. They do not dominate operational screens.

## Stack for the prototype only

Use React, TypeScript, and Ant Design for this prototype if the build proceeds. That choice does not approve the production stack. AR-DEC-004 remains open. Data and services stay local and simulated. There is no production authentication, production database, or real external integration.

The Stage 13 Next.js prototype stays in place and is not redesigned in place. V3 is a separate application in this workspace. Reuse means carrying forward the simulation rules, catalog, and journey behavior. It does not mean copying the Stage 13 screens unchanged.

## Design system

Original workzenX identity. Do not reuse the OZ Workforce palette, type, logo, or layout.

- Application shell with a collapsible sidebar
- Role-based navigation
- Company and workspace switching
- Global search
- Notification center
- Approval inbox
- Activity history
- Tables with search, filters, and pagination
- Record views, drawers, and modal forms
- Workflow template preview and interactive timeline
- Status indicators and contextual actions
- Operational dashboards
- Desktop and mobile layouts

## First showcase journey

Guided demonstration and free exploration both cover:

1. Platform Superadmin
2. SaaS configuration
3. Customer registration
4. Tenant provisioning
5. Company setup
6. User invitation and activation
7. Business creation
8. Workspace template selection
9. Management system selection
10. Module and submodule selection
11. Dependency resolution
12. Business-specific configuration
13. Role and permission assignment
14. Operational readiness
15. First business operation

A customer can start from an industry template or a blank configuration, then expand later. The product is not limited to Northline. Northline may remain one fictional sample tenant.

## Operational demonstrations

Prioritize complete journeys over a large set of shallow screens:

1. Hospitality management
2. Restaurant management
3. Project and task management
4. Workforce and attendance management
5. Leave and scheduling
6. Procurement and inventory
7. Facility and maintenance management
8. Configurable workflow management
9. Shared administration and integration services

Each interactive module receives enough fictional data for ready scenarios, mixed lifecycle stages, a successful path, and an exception or recovery path. Reset restores the demonstration. A blocked action explains the missing permission, dependency, or state. Genuine refusals stay in force.

## Coverage presentation

The catalog remains visible with the Stage 14A coverage class of each module, submodule, and feature. Interactive journeys are operable. Documentation-only, research-backlog, future, and decision-blocked items stay labeled and are not simulated as complete products.

## Implementation sequence after this plan is accepted

1. Scaffold the V3 application with the prototype stack and a local simulation store.
2. Port the Stage 13 engine rules, catalog, and refusal messages.
3. Build the shell, search, notifications, approvals, and record patterns.
4. Implement the extended onboarding and solution-builder journey.
5. Reconnect the operational journeys and seed the demonstration scenarios.
6. Test navigation, validation, transitions, isolation, role switching, responsive layout, and data consistency.
7. Write the functional coverage matrix and bug report.

## Quality checks planned for the build

- Guided journey can be completed without leaving a required step unexplained.
- Free exploration can open each interactive module from seeded data.
- A role without permission is refused.
- A user without membership cannot open another business.
- Reset restores the seeded scenarios.
- Desktop and mobile layouts both expose the primary journeys.
- No production service is called.

## Stop condition

This plan is presented before the redesigned prototype is built. Stage 16 engineering design and production implementation remain stopped.
