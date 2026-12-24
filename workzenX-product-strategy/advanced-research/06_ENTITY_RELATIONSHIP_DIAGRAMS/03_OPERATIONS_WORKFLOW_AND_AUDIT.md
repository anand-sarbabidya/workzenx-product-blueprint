# Operations, workflow, integration, and audit relationships

```mermaid
erDiagram
    WORKFLOW_DEFINITION ||--o{ WORKFLOW_VERSION : publishes
    WORKFLOW_VERSION ||--o{ WORKFLOW_INSTANCE : "instance stays on started version"
    WORKFLOW_INSTANCE ||--o{ APPROVAL_REQUEST : may_wait
    SITE ||--o{ CLEANING_ASSIGNMENT : schedules
    CLEANING_ASSIGNMENT ||--o{ CHECKLIST_RESPONSE : requires
    CLEANING_ASSIGNMENT ||--o{ LINEN_USAGE : records
    CLEANING_ASSIGNMENT ||--o{ AMENITY_USAGE : records
    CLEANING_ASSIGNMENT ||--o| INSPECTION : submitted_to
    SITE ||--o{ LOST_FOUND_ITEM : found_at
    LOST_FOUND_ITEM ||--o{ CUSTODY_EVENT : "FOUND STORED CLAIMED RETURNED DISPOSED"
    SITE ||--o{ SERVICE_REQUEST : raised_at
    SERVICE_REQUEST ||--o| WORK_ORDER : "convert on triage"
    WORK_ORDER ||--o{ WORK_ORDER_ACTION : "accept arrive start hold resume complete"
    WORK_ORDER }o--o| ASSET : optional
    ASSET ||--o{ METER_READING : records
    ASSET ||--o{ SCAN_EVENT : resolved_by
    MEETING ||--o{ AGENDA_ITEM : orders
    MEETING ||--o{ ACTION_ITEM : produces
    ACTION_ITEM }o--o| TASK : "may convert"
    INTEGRATION ||--o{ WEBHOOK_SUBSCRIPTION : publishes
    WEBHOOK_SUBSCRIPTION ||--o{ DELIVERY_ATTEMPT : retries
    DELIVERY_ATTEMPT ||--o| DEAD_LETTER : "if retries exhausted"
    OPERATIONAL_RECORD ||--o{ AUDIT_RECORD : "written after commit"
```

Notes:

- Housekeeping linen usage remains an original requirement even though FEAT-00321 is deferred.
- Asset scan and meter reading remain original requirements even though MOD-028 is deferred.
- Internal meetings are shown as operational records. They do not yet have a canonical module identifier.
- An inactive optional module leaves the owning record intact. A work order can exist without an asset register.
