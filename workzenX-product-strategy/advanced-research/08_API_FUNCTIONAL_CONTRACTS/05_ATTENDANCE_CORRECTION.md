# Attendance correction decision

Purpose: approve or reject an employee correction and, on approval, recalculate attendance.
Actors: HR / Workforce Admin, and an Approver when the approval scope includes corrections. Permission `attendance.correction.approve`.
Required fields: `correction_id`, `decision`.
Conditional fields: `comment` required on rejection. `approved_value` when policy permits a corrected timestamp or event.
Validation: request belongs to the tenant and the actor's scope; request is still pending; approved value is a valid time for that employee and site.
State transitions: pending to approved or rejected. Approval writes the corrected value and recalculates the attendance record. Rejection leaves the original event in place and keeps the exception visible if the record is still incomplete.
Errors: 422 missing comment or invalid value; 403; 409 if the request was already decided.
Idempotency: a repeated decision with the same key returns the original decision.
Audit: original value, requested value, approved value, actor, decision, and comment.
Research addition preserved: payable time stays blocked until approval. WFM-SCN-004.
