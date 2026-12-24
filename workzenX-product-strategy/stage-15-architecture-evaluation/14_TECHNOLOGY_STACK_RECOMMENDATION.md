# Technology stack recommendation

Date: 2026-12-24
Status: Recommendation only. AR-DEC-004 remains open.

## Evidence used

- Original stakeholder convention: Laravel, React, TypeScript, Ant Design, Flutter, and metadata-driven forms. This convention is historical and not approved.
- Stage 13 prototype: Next.js, React, and TypeScript. The prototype is not a production stack decision.
- No separate measured inventory of current team skills is recorded. Team capability is therefore treated as unknown beyond those two sources.

## Recommendations

| Area | Recommendation | Alternative | Reason |
| --- | --- | --- | --- |
| Backend | Laravel modular monolith | TypeScript server | Laravel is the recorded stakeholder backend convention and fits one transactional application with queues. TypeScript reduces language split with the web client. Neither is approved. |
| Web frontend | React and TypeScript | React with the historical Ant Design convention | Both the historical convention and the prototype use React and TypeScript. The component library is not selected. |
| Mobile frontend | Flutter | React Native | Flutter is the historical mobile convention. Offline queue and server authority matter more than the framework. |
| Database | PostgreSQL | Another relational database with the same logical keys | The logical model needs transactions, constraints, and tenant predicates. Physical schema is not approved. |
| Cache | Server cache for sessions and reference data | No cache at first release | Cache must not become the authority for permissions or business state. |
| Authentication | Application session plus membership records | External identity provider for sign-in only | Business scope remains a product record. |
| Background processing | Queue workers | Database-backed job table | Outbox, webhooks, exports, and payroll batches need retry and visibility. |
| File storage | Object storage for exports and attachments | Database blobs for small files only | Operational records keep metadata and ownership. |
| Reporting | Scoped operational queries, later read models | Separate warehouse | MBD-008 is open. A warehouse must not bypass isolation. |
| Testing | Contract tests for authorization, idempotency, and isolation, plus module journey tests | UI tests only | The critical failures are scope leaks and duplicate commands. |
| CI/CD | Build, test, and deploy the application and workers together | Independent service pipelines | Matches the modular monolith. |
| Deployment | Separate application and worker deployments | Single process | Workers must continue when a request process restarts. |
| Observability | Request identifier, structured logs, audit, failed-job view | Logs only | Audit remains the business record of change. |

The historical stack is a candidate. It is not silently approved. The prototype stack is also a candidate for the web client only. Stakeholder approval is required before implementation.
