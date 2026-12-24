# Authoritative feature record schema

Date: 2026-12-24
Status: Quality-control schema for the foundation tranche. Not architecture approval.
Stage 15 is not started.

One structured record is the source of truth for a foundation feature or a foundation capability.

| Field | Meaning |
| --- | --- |
| record_id | Canonical feature identifier, or capability identifier when no canonical feature exists |
| record_kind | canonical feature or capability contract |
| module_id | Owning module |
| submodule_id | Owning submodule, when the record is a canonical feature |
| feature_name | Reviewed name |
| actor | Actor and responsibility from the reviewed contract |
| permission | Action-specific permission or authority statement |
| data_scope | Data scope |
| navigation | Screen and entry point |
| inputs | Reviewed input list. Each input becomes one field-catalog row |
| outputs | Successful result |
| business_rules | Reviewed business rules |
| validation | Reviewed validation |
| lifecycle_states | Reviewed state change. Query and authorization checks keep their explicit no-state statement |
| operation_class | Command, query, configuration, or authorization check |
| api_request | Request requirements |
| api_response | Response and refusal requirements |
| failure | Failure conditions |
| recovery | Recovery |
| audit | Audit and notification behavior |
| acceptance | Acceptance criteria |
| evidence | Source references |
| proposed_decisions | Proposed design labeled as proposed |
| limitations | Outstanding limitations |
| approval_status | Unapproved |

Derived module specifications, authorization matrix, field catalog, workflow contracts, API contracts, acceptance criteria, and requirement traceability are rendered from these records. They are not authored separately.
