# Clock and break event

Purpose: record CLOCK_IN, CLOCK_OUT, BREAK_START, or BREAK_END for the signed-in employee.
Actor: Employee. Permission `attendance.clock.execute`. Scope OWN.
Required fields: `event_type`, `occurred_at`, `source`.
Conditional fields: `site_id`, `latitude`, `longitude`, `device_id`.
Validation: action determines event type; server prefers server time and validates drift; offline submissions carry device time and sync metadata; source is set by the trusted client; latitude -90 to 90 and longitude -180 to 180 only when location policy is enabled; device is a registered reference and is not sole identity; site must be permitted.
Permission checks: employee may record only own attendance. Inactive attendance module blocks the action.
State transitions: the server accepts only the next allowed event in the attendance sequence.
Errors: 422 policy or field failure; 403; 409 duplicate, stale sequence, or idempotency conflict.
Idempotency: mobile and device retries reuse the key. A repeated key returns the original event.
Audit: employee, event type, accepted time, source, site, and rejection reason when rejected.
Offline: supported clock actions queue as Pending Sync and keep the idempotency key.
