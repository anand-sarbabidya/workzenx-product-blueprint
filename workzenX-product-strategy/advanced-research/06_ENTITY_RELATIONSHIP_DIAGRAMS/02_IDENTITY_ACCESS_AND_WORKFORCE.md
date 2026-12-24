# Identity, access, and workforce relationships

```mermaid
erDiagram
    TENANT ||--o{ USER_ACCOUNT : contains
    TENANT ||--o{ EMPLOYEE : contains
    USER_ACCOUNT ||--o| EMPLOYEE : "optional link"
    USER_ACCOUNT ||--o{ WORKSPACE_MEMBERSHIP : receives
    WORKSPACE ||--o{ WORKSPACE_MEMBERSHIP : admits
    USER_ACCOUNT ||--o{ ROLE_GRANT : receives
    ROLE ||--o{ ROLE_GRANT : assigned
    ROLE ||--o{ PERMISSION : groups
    ROLE_GRANT }o--|| DATA_SCOPE : "OWN TEAM DEPARTMENT SITE COMPANY"
    EMPLOYEE }o--o| SITE : "primary site"
    EMPLOYEE }o--o| DEPARTMENT : member
    EMPLOYEE }o--o| TEAM : member
    EMPLOYEE }o--o| EMPLOYEE : manager
    EMPLOYEE ||--o{ CLOCK_EVENT : records
    CLOCK_EVENT ||--o{ CORRECTION_REQUEST : "may be corrected"
    CORRECTION_REQUEST ||--o| APPROVAL_DECISION : decided
```

Notes:

- Employee and user remain separate.
- A role grant cannot exceed entitlement or module activation.
- Correction approval is a controlled decision. It is not a silent edit of the clock event.
