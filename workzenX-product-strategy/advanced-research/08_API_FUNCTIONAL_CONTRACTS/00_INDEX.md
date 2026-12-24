# API functional contracts

Status: Proposed functional contracts. Not approved production API design.
Historical convention preserved: resolve tenant from the authenticated session or API client; never trust client `com_id`; 422 validation; 403 permission or scope; 409 state, concurrency, or idempotency conflict; idempotency keys for retryable mobile and integration actions.

| Contract | Activity | Permission |
| --- | --- | --- |
| [01_USER_ACCESS.md](01_USER_ACCESS.md) | Create user and access | `core.user.create`, `core.role.manage` |
| [02_SITE_LOCATION.md](02_SITE_LOCATION.md) | Configure site and location | `core.tenant.configure` |
| [03_EMPLOYEE.md](03_EMPLOYEE.md) | Create or update employee | `workforce.employee.create`, `workforce.employee.update` |
| [04_CLOCK_EVENT.md](04_CLOCK_EVENT.md) | Clock and break events | `attendance.clock.execute` |
| [05_ATTENDANCE_CORRECTION.md](05_ATTENDANCE_CORRECTION.md) | Correction decision | `attendance.correction.approve` |
| [06_TASK.md](06_TASK.md) | Create and execute task | `tasks.task.create`, `tasks.task.execute` |
| [07_HOUSEKEEPING.md](07_HOUSEKEEPING.md) | Assign, clean, inspect, lost and found | Housekeeping permission codes |
| [08_FACILITY_AND_ASSETS.md](08_FACILITY_AND_ASSETS.md) | Request, triage, work order, scan | Facility and asset permission codes |
| [09_MEETINGS_AND_APPROVALS.md](09_MEETINGS_AND_APPROVALS.md) | Meeting and approval decision | `meetings.meeting.create`, `*.approve` |
| [10_INTEGRATION_WEBHOOK_AUDIT.md](10_INTEGRATION_WEBHOOK_AUDIT.md) | Integration, webhook, audit search | Connect and audit permissions |

Common response content: server status, record reference, and validation messages. Secrets are never returned after the one-time display required by the webhook contract.
