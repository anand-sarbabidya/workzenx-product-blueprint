# Facility, meeting, connect, and audit fields

## Execute work order

Permission: `facility.work_order.execute`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| work_order_id | reference | Yes | Assigned work order. |
| action | action | Yes | ACCEPT, ARRIVE, START, HOLD, RESUME, SUBMIT_COMPLETE. |
| checklist_responses | dynamic checklist | Conditional | Required items enforced. |
| time_log | timer or action | Conditional | Work, break, or travel time where configured. No overlapping invalid logs. |
| parts | repeatable rows | No | Quantity greater than zero. |
| resolution | textarea | Conditional | Required on completion. |
| hold_reason | select or textarea | Conditional | Required for HOLD. |
| photos | camera or upload | Conditional | Policy dependent. |
| meter_reading | number | No | Optional asset meter reading. Monotonic rules if applicable. |

## Scan asset

Permission: `assets.asset.view`. Channel: mobile.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| scan_value | scanner | Yes | Server resolves the public code. |
| site_context | hidden | Yes | Narrows and validates the scan. |
| manual_code | text | No | Fallback if scanning fails. |

## Triage service request

Permission: `facility.request.manage`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| request_id | reference | Yes | Incoming request. |
| category_id | select | Yes | Final service classification. |
| priority | select | Yes | Operational priority. |
| sla_policy_id | select | Conditional | Derived if configured. Applicable response and resolution policy. |
| team_id | select | No | Responsible team. |
| decision | action | Yes | APPROVE, REJECT, CONVERT. |
| reason | textarea | Conditional | Required for rejection. |

## Assign and verify work order

Permission: `facility.work_order.assign` / `verify`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| employee_id | select | Conditional | Active and available. |
| team_id | select | Conditional | Employee or team. |
| planned_start_at | datetime | No | Planned start. |
| planned_end_at | datetime | No | Not before start. |
| verification_result | segmented | Conditional | PASS or REWORK after completion submission. |
| verification_notes | textarea | Conditional | Required for rework. |

## Create meeting

Permission: `meetings.meeting.create`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| title | text | Yes | Meeting purpose. |
| description | textarea | No | Context. |
| starts_at | datetime | Yes | Start. |
| ends_at | datetime | Yes | After start. |
| timezone | select or text | Yes | Interpretation timezone. |
| participants | multi-select | Yes | Employees, users, or approved external participants. |
| location_id | select | No | Room conflict checked. |
| virtual_meeting_url | URL | No | Online link. |
| agenda_items | repeatable | No | Ordered entries. |
| attachments | upload | No | Files. |

Minutes and action items are required by the workflow. Their field table is awaiting stakeholder clarification.

## Approval decision

Permission: `*.approve`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| request_id | reference | Yes | Pending request. |
| decision | segmented | Yes | APPROVE or REJECT. |
| comment | textarea | Conditional | Required for rejection or configured approvals. |
| attachments | upload | No | Optional evidence. |

## Configure integration

Permission: `connect.integration.configure`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| name | text | Yes | Tenant-specific name. |
| integration_type | select | Yes | PMS, HRMS, PAYROLL, ERP, BIOMETRIC, BMS_IOT, CUSTOM. |
| connection_method | select | Yes | PLUGIN, REST_API, WEBHOOK, SFTP, OAUTH. |
| base_url | URL | Conditional | Allowlist and SSRF protection. |
| auth_type | select | Yes | OAuth2, API key, basic, or custom supported type. |
| credentials | sensitive | Conditional | Stored server-side. Never returned in plaintext. |
| scopes | multi-select | Yes | Least privilege. |
| enabled | switch | Yes | Only after a successful test. |

## Webhook endpoint

Permission: `connect.webhook.manage`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| url | URL | Yes | HTTPS. SSRF and domain validation. |
| events | multi-select | Yes | Allowed outbound events. |
| signing_secret | secret | System | Generated and rotatable. Show once. Hash or encrypt on the server. |
| is_active | switch | Yes | Delivery enabled. |
| retry_policy | select | No | Retry and backoff policy. |

## Audit review

Permission: `audit.view`. Read-only.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| date_range | date range | No | Time window. |
| actor | search or select | No | User, API client, or integration. |
| action | select | No | Action type. |
| module | select | No | Source module. |
| target | text | No | Entity reference. |
| site_id | select | No | Scoped site. |
| request_id | text | No | Request trace. |
