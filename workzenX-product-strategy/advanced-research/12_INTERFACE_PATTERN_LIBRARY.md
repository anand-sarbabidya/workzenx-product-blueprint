# Interface pattern library

Date: 2026-12-24
Status: Functional interaction patterns for review. These patterns describe workzenX behavior. They do not copy a proprietary interface.
The historical visual reference remains a quality reference only and is not a screen specification.

## Navigation

The web entry is a role-aware sidebar, a dashboard, and contextual actions. The mobile entry is Home or My Day, Work, Quick Action, Inbox, and Me. An actor sees only activities required for the job, and only when entitlement, activation, membership, and permission allow them.

## Business and workspace switching

A user who belongs to more than one business, if MBD-004 is later allowed, switches business explicitly. The current business is visible. Records from the previous business are not left on screen. Until MBD-004 is decided, the demonstration rule remains one business context.

## Dashboards

Each actor dashboard shows the metrics named in the original guide. A metric opens the filtered list. Empty dashboards explain that there is no work and show the permitted next action.

## Data tables, search, and filters

Quick search uses reference, title, name, code, and the relevant person or entity. Advanced filters include status, site, department, team, assignee, date range, and activity-specific filters. Operational lists sort urgent, overdue, or SLA items first. Requests and audit sort newest first. Pagination is required by the definition of done. Row actions are hidden when impossible, and the server still revalidates.

## Record creation and editing

Ordinary records use a form with label, description, type, required rule, and server validation. Conditional fields use visible and required conditions, and the server repeats the condition. Workflow actions stay outside ordinary edit forms. Status is not an arbitrary dropdown.

## Master-detail, side panels, and dialogs

A list opens a detail page. Detail sections are header, overview, activity, attachments, related records, workflow history, and technical metadata for admin or developer roles. Triage, assignment, and approval may use a drawer or decision panel. Destructive or state-changing actions confirm the action and show the server result.

## Configuration wizards

Integration setup and workspace setup use a wizard: choose, configure, test, review, activate. Activation is a separate action from preview.

## Calendars and shift scheduling

Meetings use a calendar and a conflict check for rooms. Shifts and rosters use a schedule view. A calendar does not allow a drag to bypass permission or conflict rules.

## Kanban, task queues, and approval inboxes

Housekeeping uses a room board. Facility uses a dispatch board. Tasks use My Tasks, team tasks, overdue, and verification queues. Approvals use My Approvals and decision history. Board movement is an explicit action, not a silent status edit.

## Workflow builders

Configurable workflow design remains MOD-025. A published version is what instances run. The builder is unavailable when the module is inactive. Basic tasks still run.

## Activity timelines and audit history

Detail pages show a chronological timeline with actor, action, time, and a safe change summary. Audit search is read-only and filterable.

## Notifications

Inbox and unread notifications are original employee requirements. A notification opens the related record if the actor may see it. Delivery failure does not change the business state.

## Reports and analytics

Reports use filters, drill-down, and authorized export. Business scope is the default.

## Bulk operations, import, and export

Bulk assignment, such as assigning several rooms, validates every selected record and reports failures without hiding them. Import reports row errors. Export respects scope.

## Empty, loading, error, forbidden, and conflict states

Loading uses a skeleton without layout jump. Empty explains the absence and the permitted next action. Validation keeps entered values. Forbidden shows an access message and safe navigation. Conflict says the record changed and requires refresh. Offline mobile queues only supported actions, marks them Pending Sync, and preserves the idempotency key. Success shows the server reference.

## Permission denied

A denied action does not redirect in a loop. The actor can return to a permitted screen.

## Mobile

Mobile uses dedicated workflow screens for clock, cleaning, inspection, work order, and scan. Supported offline actions show Pending Sync. Scanner and camera are mobile inputs. Web scan is optional.

## Accessibility

Forms keep visible labels and descriptions. Errors are associated with the field and summarized. Status is not conveyed by color alone. Keyboard access is required for web actions. These are functional accessibility requirements. A conformance level is not claimed because it has not been tested.
