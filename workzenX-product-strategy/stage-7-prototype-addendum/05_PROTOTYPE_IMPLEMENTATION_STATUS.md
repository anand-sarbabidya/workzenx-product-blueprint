# Prototype implementation status

Date: 2026-12-23
Status: Interactive simulated application implemented in `prototype/`. This is not a production system.
Coverage authority: [03_PROTOTYPE_COVERAGE_MATRIX.md](03_PROTOTYPE_COVERAGE_MATRIX.md)

A scenario is marked simulated only because the running application changes fictional record state. Catalog text alone is not simulation.

| Path | Status |
| --- | --- |
| RX-SCN-001 catalog and template publication | Simulated |
| RX-SCN-002 customer, administrator activation, company and business setup | Simulated |
| RX-SCN-003 account activation and pending workspace membership | Simulated |
| RX-SCN-004 and RX-SCN-005 preview, dependency and master-data block, activation | Simulated |
| RX-SCN-006 attendance clock-in, clock-out, and approval | Simulated |
| Access refusals for invited administrator, unentitled module, and other-business member | Simulated |
| RX-SCN-007 leave, with optional scheduling and a labeled shift policy | Simulated |
| RX-SCN-008 task assignment and completion | Simulated |
| RX-SCN-009 hotel reservation and arrival, including not-ready block | Simulated |
| RX-SCN-010 checkout, cleaning, failed inspection recovery, and release | Simulated when inspection is required |
| RX-SCN-011 restaurant check, kitchen fire, failed payment, local payment | Simulated |
| RX-SCN-012 count, purchase confirmation, and receipt | Simulated |
| RX-SCN-013 maintenance completion and verification | Simulated |
| RX-SCN-014 workflow instance keeps its started version | Simulated |
| RX-SCN-015 business switching and refused cross-business room charge | Simulated |
| Documentation-only catalog items | Visible, not simulated |
| Future demonstrations and research backlog | Not simulated |
| Open decisions | Labeled open. Not settled |

## Limits

- Records are fictional and stored in the browser for the demonstration.
- Role switching is a simulation control, not authentication.
- No live payment, channel, identity, or payroll system is contacted.
- The application is not production ready.
