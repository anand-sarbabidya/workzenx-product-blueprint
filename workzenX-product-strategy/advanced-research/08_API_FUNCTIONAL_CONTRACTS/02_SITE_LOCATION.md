# Configure site and location

Purpose: create or update a site and its location tree.
Actor: Company Admin. Permission `core.tenant.configure`.
Required fields: `site_code`, `name`, `timezone`, `is_active`.
Optional or conditional fields: `currency`, `address`, `location_parent_id`, `location_type`.
Validation: site code unique in the tenant; timezone is an IANA value; parent belongs to the same site; no cycle; inactive site rejects new operational transactions.
Errors: 422, 403, 409 if the site changed since it was read.
Idempotency: create with the same key does not create a second site.
Audit: before and after values for code, timezone, active state, and hierarchy changes.
