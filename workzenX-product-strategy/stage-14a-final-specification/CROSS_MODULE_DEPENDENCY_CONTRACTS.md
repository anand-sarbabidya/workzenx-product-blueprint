# Cross-module dependency contracts

Date: 2026-12-24
Required dependencies block the dependent operation. Optional dependencies change handoff behavior and do not erase the owning record.

| Dependency | Module | Depends on | Type | Standalone fallback |
| --- | --- | --- | --- | --- |
| DEP-0001 | MOD-031 | MOD-048 | required | Block the operation and record the missing dependency. |
| DEP-0002 | MOD-031 | MOD-049 | required | Block the operation and record the missing dependency. |
| DEP-0003 | MOD-031 | MOD-050 | required | Block the operation and record the missing dependency. |
| DEP-0004 | MOD-031 | MOD-057 | required | Block the operation and record the missing dependency. |
| DEP-0005 | MOD-031 | MOD-029 | optional | Use the minimum local employee record. |
| DEP-0006 | MOD-023 | MOD-048 | required | Block the operation and record the missing dependency. |
| DEP-0007 | MOD-023 | MOD-049 | required | Block the operation and record the missing dependency. |
| DEP-0008 | MOD-023 | MOD-050 | required | Block the operation and record the missing dependency. |
| DEP-0009 | MOD-023 | MOD-025 | optional | Use the default Task Management path with business task types, statuses, assignment, and the task-type approval flag. |
| DEP-0010 | MOD-025 | MOD-051 | required | Block the operation and record the missing dependency. |
| DEP-0011 | MOD-029 | MOD-050 | required | Block the operation and record the missing dependency. |
| DEP-0012 | MOD-049 | MOD-050 | required | Block the operation and record the missing dependency. |
| DEP-0013 | MOD-031 | MOD-052 | required | Queue the notice for later delivery and keep the business transaction. |
| DEP-0014 | MOD-031 | MOD-053 | required | Block approval if the audit entry cannot be recorded. |
| DEP-0015 | MOD-031 | MOD-055 | required | Allow manual employee entry if import is unavailable. |
| DEP-0016 | MOD-031 | MOD-056 | required | Provide the business attendance list if reporting service is unavailable. |
| DEP-0017 | MOD-031 | MOD-059 | optional | Web attendance remains available. |
| DEP-0018 | MOD-023 | MOD-052 | required | Keep the task change and retry notification. |
| DEP-0019 | MOD-023 | MOD-053 | required | Block completion if the audit entry cannot be recorded. |
| DEP-0020 | MOD-023 | MOD-055 | required | Allow manual task creation if import is unavailable. |
| DEP-0021 | MOD-023 | MOD-057 | required | Block the operation and record the missing dependency. |
| DEP-0022 | MOD-025 | MOD-048 | required | Block the operation and record the missing dependency. |
| DEP-0023 | MOD-025 | MOD-049 | required | Block the operation and record the missing dependency. |
| DEP-0024 | MOD-025 | MOD-050 | required | Block the operation and record the missing dependency. |
| DEP-0025 | MOD-024 | MOD-048 | required | Block the operation and record the missing dependency. |
| DEP-0026 | MOD-024 | MOD-050 | required | Block the operation and record the missing dependency. |
| DEP-0027 | MOD-024 | MOD-023 | optional | Hold a minimum work record on the project. |
| DEP-0028 | MOD-030 | MOD-050 | required | Block the operation and record the missing dependency. |
| DEP-0029 | MOD-030 | MOD-029 | optional | Create a minimum employee record after hire. |
| DEP-0030 | MOD-032 | MOD-029 | optional | Use the minimum employee record. |
| DEP-0031 | MOD-032 | MOD-034 | optional | Leave operates without a payroll run. |
| DEP-0032 | MOD-032 | MOD-033 | optional | Approved leave remains stored when scheduling is absent. |
| DEP-0033 | MOD-033 | MOD-050 | required | Block the operation and record the missing dependency. |
| DEP-0034 | MOD-033 | MOD-032 | optional | Publish shifts without leave records. |
| DEP-0035 | MOD-034 | MOD-055 | required | Allow manual time entry if import is unavailable. |
| DEP-0036 | MOD-034 | MOD-032 | optional | Run payroll from imported time. |
| DEP-0037 | MOD-034 | MOD-031 | optional | Run payroll from imported time. |
| DEP-0038 | MOD-034 | MOD-059 | required | Record jurisdiction obligations as unresolved localization requirements. |
| DEP-0039 | MOD-001 | MOD-003 | optional | Coordinate only the lodging modules that are activated. |
| DEP-0040 | MOD-001 | MOD-002 | optional | Coordinate only the lodging modules that are activated. |
| DEP-0041 | MOD-001 | MOD-004 | optional | Coordinate only the lodging modules that are activated. |
| DEP-0042 | MOD-001 | MOD-005 | optional | Coordinate only the lodging modules that are activated. |
| DEP-0043 | MOD-001 | MOD-006 | optional | Coordinate only the lodging modules that are activated. |
| DEP-0044 | MOD-003 | MOD-002 | optional | Use a local availability view when room management is absent. |
| DEP-0045 | MOD-004 | MOD-003 | required | Block check-in and record the missing reservation context. |
| DEP-0046 | MOD-004 | MOD-002 | required | Block room assignment and record the missing room context. |
| DEP-0047 | MOD-004 | MOD-005 | optional | Check out without folio settlement when folio is not active. |
| DEP-0048 | MOD-005 | MOD-004 | required | Block stay folio opening and record the missing stay. |
| DEP-0049 | MOD-005 | MOD-036 | optional | Keep folio records inside guest billing. |
| DEP-0050 | MOD-005 | MOD-039 | optional | Record payment without executing a payment service. |
| DEP-0051 | MOD-005 | MOD-058 | optional | Record tender without gateway execution. |
| DEP-0052 | MOD-006 | MOD-002 | optional | Use a minimum room list maintained by housekeeping. |
| DEP-0053 | MOD-006 | MOD-027 | optional | Store a local maintenance referral and room restriction. |
| DEP-0054 | MOD-026 | MOD-023 | optional | Assign the hotel request without a generic task record. |
| DEP-0055 | MOD-026 | MOD-050 | required | Block the request and record the missing property context. |
| DEP-0056 | MOD-002 | MOD-050 | required | Block room operations and record the missing property context. |
| DEP-0057 | MOD-027 | MOD-006 | optional | Accept a maintenance request entered directly. |
| DEP-0058 | MOD-027 | MOD-028 | optional | Record the asset identity on the work order. |
| DEP-0059 | MOD-027 | MOD-042 | optional | Record parts on the work order without reducing stock. |
| DEP-0060 | MOD-027 | MOD-002 | optional | Store the room restriction on the work order. |
| DEP-0061 | MOD-041 | MOD-042 | optional | Record receipt without increasing stock. |
| DEP-0062 | MOD-042 | MOD-050 | required | Block stock operations and record the missing business context. |
| DEP-0063 | MOD-054 | MOD-050 | required | Block the exchange and record the missing business context. |
| DEP-0064 | MOD-028 | MOD-050 | required | Block asset registration and record the missing business context. |
| DEP-0065 | MOD-036 | MOD-050 | required | Block accounting and record the missing business context. |
| DEP-0066 | MOD-036 | MOD-005 | optional | Create the invoice without a folio reference. |
| DEP-0067 | MOD-037 | MOD-023 | optional | Record the claimant on the expense report. |
| DEP-0068 | MOD-038 | MOD-036 | optional | Store the budget and report variance as unavailable. |
| DEP-0069 | MOD-039 | MOD-058 | optional | Keep the business payment pending and do not mark it captured. |
| DEP-0070 | MOD-058 | MOD-039 | required | Refuse the provider request and record the missing business payment. |
| DEP-0071 | MOD-040 | MOD-050 | required | Block the report and record the missing business context. |
| DEP-0072 | MOD-039 | MOD-005 | optional | Record the payment without a folio reference. |
| DEP-0073 | MOD-007 | MOD-054 | optional | Store the publication as pending external send. |
| DEP-0074 | MOD-008 | MOD-003 | optional | Keep the direct booking request pending. |
| DEP-0075 | MOD-009 | MOD-003 | optional | Keep the reservation at the central office. |
| DEP-0076 | MOD-010 | MOD-007 | optional | Store released prices without channel publication. |
| DEP-0077 | MOD-011 | MOD-008 | optional | Keep published content in content management. |
| DEP-0078 | MOD-012 | MOD-010 | optional | Record the observation and mark own-rate comparison unavailable. |
| DEP-0079 | MOD-013 | MOD-050 | required | Block profile creation and record the missing business context. |
| DEP-0080 | MOD-014 | MOD-013 | optional | Enroll the member with a local member reference. |
| DEP-0081 | MOD-015 | MOD-003 | optional | Use the guest contact stored on the communication. |
| DEP-0082 | MOD-016 | MOD-013 | optional | Store feedback without a CRM profile link. |
| DEP-0083 | MOD-017 | MOD-018 | optional | Keep the kitchen ticket and leave settlement pending. |
| DEP-0084 | MOD-018 | MOD-039 | optional | Record the outlet payment locally on the check. |
| DEP-0085 | MOD-019 | MOD-017 | optional | Seat the reservation without a restaurant table record. |
| DEP-0086 | MOD-020 | MOD-013 | optional | Store the guest name on the appointment. |
| DEP-0087 | MOD-021 | MOD-043 | optional | Book the tee time without a membership check. |
| DEP-0088 | MOD-022 | MOD-013 | optional | Store the event contact on the event. |
| DEP-0089 | MOD-035 | MOD-023 | optional | Assign training to a local learner reference. |
| DEP-0090 | MOD-043 | MOD-039 | optional | Record membership without a payment reference. |
| DEP-0091 | MOD-044 | MOD-039 | optional | Record parking payment on the ticket. |
| DEP-0092 | MOD-045 | MOD-002 | optional | Use a local room or door reference. |
| DEP-0093 | MOD-046 | MOD-002 | optional | Use a local room or meter reference. |
| DEP-0094 | MOD-047 | MOD-013 | optional | Match against a local hospitality guest reference. |
| DEP-0095 | MOD-017 | MOD-050 | required | Block restaurant service and record the missing business context. |

Attendance may use a minimum employee record when HRM is inactive. DEP-0005. WFM-DEC-002 remains provisional for the minimum fields.
Checkout may complete without folio when folio is inactive. DEP-0047.
Tasks complete without the configurable workflow module.
Housekeeping finding stays visible when maintenance is inactive. FEAT-00320.
A hotel service request is not substituted for a facility request.