# Meetings and approvals

## Create meeting

Actor: Meeting Organizer. Permission `meetings.meeting.create`. Scope OWN/TEAM.
Required: `title`, `starts_at`, `ends_at`, `timezone`, `participants`.
Optional: `description`, `location_id`, `virtual_meeting_url`, `agenda_items`, `attachments`.
Validation: end is after start; room booking is conflict checked; participants are in the allowed set, including approved external participants.
Workflow after create: invite, meeting, minutes, action items, optional conversion to a task.
Minutes and action-item fields are required by the workflow and still need a confirmed field table. AR-DEC clarification in the change register.
No canonical module identifier is assigned here.

## Approval decision

Actor: Approver / Verifier. Permission `*.approve` within the configured approval scope.
Required: `request_id`, `decision` APPROVE or REJECT.
Conditional: comment required for rejection or when the approval rule requires it. Attachments optional.
Validation: approver is not relying on execution permission alone; request is pending; source record is visible in the approval scope.
Result: downstream workflow continues or stops according to the decision.
Errors: 422, 403, 409 if already decided.
Idempotency: repeated decision returns the original result.
Audit: decision, comment, actor, and source record reference.
