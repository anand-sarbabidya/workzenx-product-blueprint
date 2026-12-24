# Source register for Stages 8 through 12

Date of use: 2026-12-24
These sources support integration and identity patterns. They do not replace original stakeholder requirements.

| ID | Source | URL | Claim used |
| --- | --- | --- | --- |
| AR-SRC-001 | GitHub Docs, Validating webhook deliveries | https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries | A webhook secret signs the payload. The receiver recomputes the signature and compares it safely. |
| AR-SRC-002 | GitHub Docs, Webhook events and payloads | https://docs.github.com/en/webhooks/webhook-events-and-payloads | Deliveries carry an event name and a delivery identifier. SHA-256 signature is the recommended header. |
| AR-SRC-003 | Stripe Docs, Idempotent requests | https://docs.stripe.com/api/idempotent_requests | A client idempotency key lets a retry return the original result. Reusing a key with different parameters is an error. |
| AR-SRC-004 | OWASP SSRF Prevention Cheat Sheet | https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html | User-supplied webhook and integration URLs need allowlisting or blocking of private destinations, and redirects should not bypass validation. |
| AR-SRC-005 | Microsoft Learn, revokeSignInSessions | https://learn.microsoft.com/en-us/graph/api/user-revokesigninsessions?view=graph-rest-1.0 | Session revocation is required after a lost device or account compromise. The workzenX mechanism is not chosen. |

## Internal sources reused

- Original guide, all 44 pages. Pages 8 and 40 are blank.
- Canonical crosswalk and Stage 7 decision register.
- Stage 7 user activation blueprint.
- Stage 3 scenario WFM-SCN-004.
- Historical stubs showing data, integration, and enterprise research were not started.
- Canonical module, submodule, feature, and permission datasets, used only as baseline references.

No new competitor study was performed in this tranche.
