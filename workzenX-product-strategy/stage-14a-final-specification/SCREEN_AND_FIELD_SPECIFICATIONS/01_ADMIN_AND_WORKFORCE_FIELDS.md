# Administration and workforce fields

## Create user and access

Permission: `core.user.create`, `core.role.manage`. Channel: web.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| email | email | Yes | Normalize. Unique according to the identity model. |
| display_name | text | Yes | Name shown in the interface. |
| employee_id | remote select | No | Must belong to the tenant. |
| roles | multi-select | Yes | Only roles the administrator can grant. |
| scope_type | select | Yes | OWN, TEAM, DEPARTMENT, SITE, COMPANY. SYSTEM only for platform. |
| scope_ids | multi-select | Conditional | Required when scope is not company-wide. |
| status | workflow | Yes | ACTIVE, INVITED, SUSPENDED, and the later lifecycle states. |
| send_invite | switch | No | Sends the onboarding email. |

## Configure site and location

Permission: `core.tenant.configure`. Screen: form and tree.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| site_code | text | Yes | Unique in the tenant. |
| name | text | Yes | Display name. |
| timezone | select | Yes | IANA timezone. |
| currency | select | No | Default operational currency. |
| address | textarea | No | Site address. |
| location_parent_id | tree select | Conditional | Building, floor, or zone parent. No cycles. |
| location_type | select | Conditional | BUILDING, FLOOR, ZONE, ROOM, SPACE, or configured equivalent. |
| is_active | switch | Yes | Inactive sites reject new transactions. |

## Create or update employee

Permission: `workforce.employee.create/update`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| employee_no | text | Yes | Unique in the tenant. Normalize case if policy requires. |
| first_name | text | Yes | Maximum 100. |
| last_name | text | No | Maximum 100. |
| work_email | email | No | Valid email. Uniqueness follows policy. |
| work_phone | phone | No | Normalize. |
| employment_type | select | Yes | FULL_TIME, PART_TIME, CONTRACT, CASUAL, INTERN, VENDOR. |
| employment_status | select or workflow | Yes | PENDING, ACTIVE, ON_LEAVE, SUSPENDED, TERMINATED. |
| job_title | text | No | Current title. |
| primary_site_id | remote select | No | Scoped. |
| department_id | remote select | No | Belongs to tenant or site. |
| team_id | remote select | No | Belongs to department if configured. |
| manager_employee_id | remote select | No | No self reference or cycle. |
| hire_date | date | No | Start date. |
| termination_date | date | Conditional | Not before hire date. |
| attendance_required | switch | No | Default true. Whether attendance rules apply. |
