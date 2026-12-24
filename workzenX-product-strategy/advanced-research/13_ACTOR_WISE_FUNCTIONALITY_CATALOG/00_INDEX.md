# Actor-wise functionality catalog

The original actor structure is preserved. Each detailed activity uses the 27 specification points required for developer review. Field tables are in [../14_SCREEN_AND_FIELD_SPECIFICATIONS](../14_SCREEN_AND_FIELD_SPECIFICATIONS/).

| Actor | File | Default scope |
| --- | --- | --- |
| System Super Admin | [01_PLATFORM_AND_COMPANY_ADMIN.md](01_PLATFORM_AND_COMPANY_ADMIN.md) | SYSTEM |
| Company Admin | [01_PLATFORM_AND_COMPANY_ADMIN.md](01_PLATFORM_AND_COMPANY_ADMIN.md) | COMPANY |
| Property / Site Manager | [02_SITE_HR_EMPLOYEE_AND_TEAM.md](02_SITE_HR_EMPLOYEE_AND_TEAM.md) | SITE |
| HR / Workforce Admin | [02_SITE_HR_EMPLOYEE_AND_TEAM.md](02_SITE_HR_EMPLOYEE_AND_TEAM.md) | COMPANY/SITE |
| Employee | [02_SITE_HR_EMPLOYEE_AND_TEAM.md](02_SITE_HR_EMPLOYEE_AND_TEAM.md) | OWN |
| Team Leader / Department Manager | [02_SITE_HR_EMPLOYEE_AND_TEAM.md](02_SITE_HR_EMPLOYEE_AND_TEAM.md) | TEAM/DEPARTMENT |
| Housekeeping Staff and Supervisor | [03_HOUSEKEEPING.md](03_HOUSEKEEPING.md) | OWN/ASSIGNED and DEPARTMENT/SITE |
| Facility Technician and Supervisor | [04_FACILITY_AND_ASSETS.md](04_FACILITY_AND_ASSETS.md) | OWN/ASSIGNED and DEPARTMENT/SITE |
| Meeting Organizer, Approver, Integration Admin, Security Admin | [05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md](05_MEETINGS_APPROVALS_INTEGRATION_AND_SECURITY.md) | As specified |

Actors whose original section is mainly dashboard and supervision still keep their sidebar, dashboard, journey, and scope. They use the standard list, detail, and form patterns.
