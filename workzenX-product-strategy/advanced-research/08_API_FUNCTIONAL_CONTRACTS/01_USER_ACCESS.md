# Create user and access

Purpose: invite or create a user, assign roles and data scope, and optionally send the invitation.
Actors: Company Admin. Permission `core.user.create` and `core.role.manage`. Scope COMPANY, or the narrower scope being granted.
Required fields: `email`, `display_name`, `roles`, `scope_type`, `status`.
Conditional fields: `scope_ids` when scope is not company-wide. `employee_id` optional.
Validation: email normalized; employee belongs to the tenant; roles are grantable by the actor; SYSTEM scope is rejected for a company administrator; scope targets belong to the tenant.
Permission checks: five controls still apply. The target business membership must be allowed.
State transitions: create to Invited when invite is sent. Direct Active without authorized activation is invalid.
Errors: 422 invalid field or reference; 403 missing permission or scope; 409 duplicate identity or stale status.
Idempotency: repeated create with the same key and same email returns the original invitation result.
Audit: creator, roles, scope, invitation, and later activation.
