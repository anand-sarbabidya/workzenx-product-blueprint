# Housekeeping fields

## Execute room cleaning

Permission: `housekeeping.cleaning.execute`. Channel: mobile primary.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| assignment_id | hidden reference | Yes | Assigned to the user or team. |
| action | action | Yes | ACCEPT, START, SUBMIT_INSPECTION. Server validates transition. |
| checklist_responses | dynamic checklist | Yes | Required items mandatory. |
| linen_usage | repeatable rows | No | Item and quantity. Quantity greater than or equal to zero. |
| amenity_usage | repeatable rows | No | Item and quantity. Quantity greater than or equal to zero. |
| minibar_notes | textarea or repeatable | No | Depends on hotel setup. |
| issue_found | switch | No | If true, issue details are required. |
| issue_category | select | Conditional | Required when issue found. |
| issue_description | textarea | Conditional | Required when issue found. |
| evidence | camera or upload | Conditional | Configured by checklist or policy. |
| notes | textarea | No | Notes for the supervisor. |

## Lost and found

Permission: `housekeeping.lost_found.create`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| room_id | select | Yes | Site scoped. |
| found_at | datetime | Yes | Found time. |
| item_category | select | Yes | Category. |
| description | textarea | Yes | Identifying description without unnecessary sensitive details. |
| found_by | read only | Yes | Server derives when possible. |
| storage_location | select or text | Yes | Secure storage point. |
| photo | camera or upload | No | Optional. |
| status | workflow | System | FOUND, STORED, CLAIMED, RETURNED, DISPOSED. Changed by actions. |

## Assign rooms

Permission: `housekeeping.assignment.assign`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| service_date | date | Yes | Operational date. |
| room_ids | multi-select | Yes | Eligible rooms only. |
| service_type | select | Yes | CHECKOUT_CLEAN, STAYOVER, DEEP_CLEAN, TURNDOWN, or configured equivalent. |
| employee_id | remote select | Conditional | Active, available, in scope. |
| team_id | remote select | Conditional | Employee or team required. |
| priority | select | Yes | LOW, MEDIUM, HIGH, CRITICAL. |
| expected_start_at | datetime | No | Planning time. |
| notes | textarea | No | Special operational notes. |

## Inspect room

Permission: `housekeeping.inspection.verify`.

| Field | Type | Required | Validation |
| --- | --- | --- | --- |
| assignment_id | reference | Yes | Pending inspection. |
| result | segmented or select | Yes | PASS, FAIL, REWORK. |
| score | number | No | 0 to 100. |
| checklist_results | dynamic checklist | Conditional | Configured required items. |
| notes | textarea | Conditional | Required for fail or rework. |
| evidence | camera or upload | No | Inspection photos. |

PASS and room Ready remain subject to HRS-DEC-003. The inspection result is still recorded.
