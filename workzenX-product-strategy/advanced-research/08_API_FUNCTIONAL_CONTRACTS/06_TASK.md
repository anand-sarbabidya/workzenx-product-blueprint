# Create and execute task

Purpose: create a task and execute assigned work through checklist, evidence, completion, and optional verification.
Actors: Employee executes assigned work. Team Leader assigns and verifies. Permission `tasks.task.create` and `tasks.task.execute`.
Required fields on create: `title`, `priority`. Priority defaults to MEDIUM.
Conditional fields: `site_id`, `department_id`, `assignee_employee_ids`, `starts_at`, `due_at`, `requires_verification`, `checklist`, `attachments`.
Validation: title maximum 220; due time is not before start; assignees are active and in scope; department belongs to the selected site or tenant; required checklist items must pass before completion; attachments follow file policy.
State transitions: start, complete, verification if required, done. Invalid transitions return 409.
Errors: 422, 403, 409.
Idempotency: completion and mobile retries use a key.
Audit: assignment, status, checklist result, verification, and evidence references.
Standalone: tasks run when configurable workflow is inactive. DEP-0009.
