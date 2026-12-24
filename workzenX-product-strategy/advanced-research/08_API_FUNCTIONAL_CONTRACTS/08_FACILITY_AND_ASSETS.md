# Facility and asset contracts

## Create service request

Actor: Employee. Permission `facility.request.create`.
Required: `category_id`, `title`, `description`, `site_id`, `location_id`, `priority`.
Optional: `asset_id`, `attachments`, `preferred_contact`.
Validation: title maximum 220; category active; location belongs to site; asset belongs to a compatible site or location; contact avoids unnecessary personal information.
Result: request is submitted for triage. Priority may later be recalculated.

## Triage

Actor: Facility Supervisor. Permission `facility.request.manage`.
Required: `request_id`, `category_id`, `priority`, `decision` APPROVE, REJECT, or CONVERT.
Conditional: `sla_policy_id` derived if configured; `reason` required for rejection; `team_id` optional.
Result: CONVERT creates or links a work order. The SLA calculation itself is not invented here. PX-LIM-006.

## Execute work order

Actor: Facility Technician. Permission `facility.work_order.execute`.
Required: `work_order_id`, `action`.
Actions: ACCEPT, ARRIVE, START, HOLD, RESUME, SUBMIT_COMPLETE.
Conditional: hold reason on HOLD; resolution on completion; checklist, time log, parts, photos, and meter reading where configured.
Validation: state allows the action; parts quantity greater than zero; time logs do not overlap invalidly; meter reading follows monotonic rules when the asset defines them.
Standalone: meter reading is omitted when the asset register is inactive.

## Assign and verify

Actor: Facility Supervisor. Permission `facility.work_order.assign` and `facility.work_order.verify`.
Assignment requires an employee or a team. Planned end is not before planned start.
Verification PASS or REWORK is allowed only after completion submission. Rework requires notes.

## Scan asset

Actor: Facility Technician. Permission `assets.asset.view`.
Required: `scan_value`, `site_context`. `manual_code` is the fallback.
Validation: server resolves the public code inside the site context. An unresolved or out-of-site code does not reveal another site's asset.
This contract remains required while MOD-028 is deferred.

Common errors: 422, 403, 409. Retryable mobile actions use idempotency keys. Audit is written after commit.
