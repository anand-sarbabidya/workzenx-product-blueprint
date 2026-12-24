# Demonstration scenario guide

Date: 2026-12-24
Status: Interactive prototype guide. Not a production system.

The application opens on Northline Holdings, Northline Hotel, as the tenant administrator. All records are fictional.

## Ready scenarios

- Northline Holdings: hotel, kitchen, software, and attendance.
- Harbor Group: the same demonstration structure under a second fictional customer name. One tenant is active at a time.
- Hotel stay, restaurant service, software delivery, and attendance desk.
- New customer journey: starts from an unpublished catalog.

Reset demonstration restores Northline Holdings.

## Guided journey

Start guided journey, then use Continue. The path covers SaaS publication, customer registration, administrator invitation and activation, company setup, business creation, template or blank configuration, module selection, readiness, role assignment, and the first business operation.

Continue does not skip a required form. Customer registration and business creation stay on their screens until the form is completed. For software, hotel, restaurant, and attendance, the guide invites and activates the required members before readiness, then assigns their roles before the first operation.

## Free exploration

Switch the demonstration role to the person who performs the work. Front desk cannot open the kitchen. A blocked action shows the refusal. Switch to a role that holds the required membership and permission.

## Connected examples

- Hotel: reserve, assign room 204, check in, check out. Checkout marks the room dirty and creates housekeeping work. Cleaning, inspection, and release remain separate.
- Restaurant: open a check, send it, prepare it, fail payment, pay, and close. Payment reduces on-hand stock.
- Purchasing: request, confirm, then receive. Stock increases only on receipt.
- Leave: an employee request appears in the approver inbox and leaves the inbox after the decision.
- Workflow: on the software business, switch to Manager, select a template, and start it. The employee records the required input. A later definition change does not move a running instance.

## Open decisions shown in the prototype

MBD-002, MBD-004, MBD-009, HRS-DEC-001, HRS-DEC-003, HRS-DEC-005, WFM-DEC-002, WFM-DEC-004, and PX-DEC-008 remain open. Business-level activation and the restaurant close override are demonstration assumptions.
