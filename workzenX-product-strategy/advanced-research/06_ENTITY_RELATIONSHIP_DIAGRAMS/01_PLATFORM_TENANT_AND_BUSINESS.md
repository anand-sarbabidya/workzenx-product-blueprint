# Platform, tenant, and business relationships

Logical diagram only. Not a physical schema.

```mermaid
erDiagram
    PLATFORM_CATALOG ||--o{ COMMERCIAL_ENTITLEMENT : "may be entitled"
    TENANT ||--o{ COMMERCIAL_ENTITLEMENT : holds
    TENANT ||--o{ COMPANY : contains
    TENANT ||--o{ LEGAL_ENTITY : contains
    TENANT ||--o{ BUSINESS_UNIT : contains
    COMPANY ||--o{ BUSINESS_UNIT : "may operate"
    LEGAL_ENTITY ||--o{ BUSINESS_UNIT : "may be referenced"
    BUSINESS_UNIT ||--o{ SITE : contains
    SITE ||--o{ LOCATION : "tree without cycles"
    BUSINESS_UNIT ||--|| WORKSPACE : "live configuration"
    INDUSTRY_TEMPLATE ||--o{ WORKSPACE : "optional starting version"
    WORKSPACE ||--o{ MODULE_ACTIVATION : activates
    COMMERCIAL_ENTITLEMENT ||--o{ MODULE_ACTIVATION : "required before activation"
    WORKSPACE ||--o{ CUSTOMER_CONFIGURATION : stores
```

Notes:

- MBD-001 through MBD-003 remain open. The diagram keeps the entities separate.
- A template recommends a configuration. It does not become the workspace.
- Module activation in one business does not activate the same module in another business.
