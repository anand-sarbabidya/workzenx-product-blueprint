# Integration, webhook, and audit contracts

## Configure integration

Actor: Integration Admin. Permission `connect.integration.configure`.
Required: `name`, `integration_type`, `connection_method`, `auth_type`, `scopes`, `enabled`.
Conditional: `base_url` when the method calls an external URL; credentials when the auth type needs them.
Validation: URL allowlist and SSRF protection; credentials stored server-side; plaintext never returned; `enabled` allowed only after a successful test.
Audit: configuration change, test result, and activation. Secrets are not written to audit detail.

## Webhook endpoint

Actor: Integration Admin. Permission `connect.webhook.manage`.
Required: `url`, `events`, `is_active`.
System field: `signing_secret`, shown once, rotatable, stored hashed or encrypted.
Optional: `retry_policy`.
Validation: HTTPS, SSRF and domain checks, events limited to allowed outbound names.
Delivery: sign the raw body; include a delivery identifier; retry on failure; dead-letter when retries are exhausted.
Audit: create, secret rotation, activation, and dead-letter replay.

## Audit search

Actor: Security / Audit Admin. Permission `audit.view`. Read-only.
Optional filters: `date_range`, `actor`, `action`, `module`, `target`, `site_id`, `request_id`.
Result: immutable events in the reviewer's scope.
Export: allowed only when export permission is granted. The PDF names export and does not give a separate permission code. That missing code needs clarification and is not invented as an approved code.
Errors: 403 outside scope. Search does not return another tenant's events.
