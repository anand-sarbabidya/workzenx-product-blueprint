# Attendance, task, and request fields

## Clock in or out

Permission: `attendance.clock.execute`. Channels: mobile and web.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| event_type | enum | Yes | CLOCK_IN, CLOCK_OUT, BREAK_START, BREAK_END. The action button determines the event. Do not expose an arbitrary final sequence. |
| occurred_at | datetime | Yes | Prefer server time. Offline may send device time and sync metadata. Server validates drift. |
| source | enum | Yes | MOBILE, QR, BIOMETRIC, NFC, KIOSK, MANUAL, API. Set by the trusted client. |
| site_id | select | Conditional | Permitted site. |
| latitude | decimal | Conditional | Captured only where geofence or location policy is enabled. Range -90 to 90. |
| longitude | decimal | Conditional | Captured only where geofence or location policy is enabled. Range -180 to 180. |
| device_id | string | Conditional | Registered mobile, kiosk, or device reference. Never trust as sole identity. |

## Attendance correction review

Permission: `attendance.correction.approve`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| correction_id | reference | Yes | Employee-submitted request. |
| decision | segmented | Yes | APPROVE or REJECT. |
| comment | textarea | Conditional | Required on rejection. |
| approved_value | datetime or action | Conditional | Final corrected timestamp or event where policy permits. Audit before and after. |

## Create or execute task

Permission: `tasks.task.create` / `tasks.task.execute`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| title | text | Yes | Maximum 220. |
| description | textarea | No | Sanitize text. |
| site_id | remote select | Conditional | Scoped. |
| department_id | remote select | No | Belongs to selected site or tenant. |
| priority | select | Yes | LOW, MEDIUM, HIGH, CRITICAL. Default MEDIUM. |
| assignee_employee_ids | multi-select | Conditional | Active and in scope. |
| starts_at | datetime | No | Stored UTC. |
| due_at | datetime | No | Greater than or equal to start. |
| requires_verification | switch | No | Default false. |
| checklist | dynamic checklist | Conditional | Required items must pass before completion. |
| attachments | upload | Conditional | File policy applies. |

## Create service request

Permission: `facility.request.create`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| category_id | remote select | Yes | Active category such as electrical, plumbing, HVAC, cleaning, or general. |
| title | text | Yes | Maximum 220. |
| description | textarea | Yes | Observed issue. |
| site_id | remote select | Yes | Scoped. |
| location_id | tree select | Yes | Belongs to the site. |
| asset_id | remote select | No | Compatible site or location. |
| priority | select | Yes | Triage may recalculate. |
| attachments | upload | No | Photos or documents. |
| preferred_contact | text | No | Avoid unnecessary personal information. |
