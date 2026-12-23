# Project, task, and workflow management strategy

Date: 2026-12-23
Status: Targeted strategy. Not a full functional baseline.
Track: B.
Canonical placement: MOD-023, MOD-024, MOD-025, MOD-051. Submodules SUB-0032 through SUB-0037. Workflows WF-00015 through WF-00019. Features FEAT-00060, FEAT-00101, FEAT-00102, FEAT-00123, FEAT-00150, FEAT-00213, FEAT-00233.

## Distinctions

| Capability | What it is | What it is not | Canonical home |
| --- | --- | --- | --- |
| Business-specific operational workflow | The hotel, restaurant, workforce, or other industry process that produces the business outcome | A generic project or a workflow designer | The owning business module, such as MOD-004 or MOD-018 |
| Task Management | User-facing work items, assignment, status, and completion | A project plan or a workflow definition | MOD-023 |
| Project Management | A bounded piece of work with membership, planning, dependencies, and delivery status | The daily operational workflow of a hotel or restaurant | MOD-024 |
| Configurable Workflow Management | Design, version, publish, and approve configurable workflow definitions | The runtime that executes every business action | MOD-025 |
| Shared workflow runtime | The common execution service used after a workflow is published | The place where a business designs its process | MOD-051 |

DEP-0009 keeps basic Task Management available when Configurable Workflow Management is absent. DEP-0010 requires the shared runtime when published workflows are used. DEP-0054 allows a hotel request to be assigned without transferring hotel-request ownership to generic tasks. HRS-DEC-010 remains open.

## Project management

Asana creates a project with a name, team, and privacy setting. The project lives in a team and inherits team access unless it is private to members. Status updates report progress. PX-SRC-016.

Proposed workzenX project behavior:

- A project belongs to one business workspace.
- Project membership is separate from tenant membership.
- Planning records milestones and task dependencies.
- Progress is a project status, not a substitute for completing the underlying tasks.
- Completion requires the project's required tasks or an authorized close with a recorded reason.

Task dependencies are market-standard. Asana lets a task block or be blocked by another task, and notifies the dependent assignee when the precedent task completes. PX-SRC-017. workzenX should show blocked work. It should not claim this as differentiation.

Resource assignment and completion reporting are required for a usable project. Assignment procedure on the opened Asana page was only a video summary, PX-SRC-018, so detailed assignment rules stay partial.

Project management can operate without Hotel PMS. A software-company customer can use MOD-024 without hospitality modules. FEAT-00150 remains proposed.

## Task management

A task has a type, assignee or team, priority, deadline, status, and business context. Templates and recurring work belong to SUB-0033. FEAT-00060.

Minimum assignee record, pending confirmation: person identifier, display name, business membership, and active state. Attendance history is not required to assign a task.

Required task behavior:

- Manual creation and event-triggered creation.
- Assignment only to an eligible Active member of the task's business.
- Status transitions that name the current state.
- Checklist or completion evidence when the task type requires it.
- Approval or verification when the task type requires it.
- Reassignment that records the previous and new assignee.
- Recurrence that creates the next task without rewriting completed history.
- Escalation when a deadline or SLA is missed, if the business policy enables escalation.
- Cross-business assignment blocked unless MBD-004 later allows it.

Hotel housekeeping and restaurant prep may create tasks. Whether those operations use MOD-023 or their own assignment records remains open for hospitality, HRS-DEC-010, and is not decided here.

## Configurable workflow management

Jira workflows have statuses, transitions, and a resolution. Edits are drafted and then published. Changing to a different workflow migrates existing work items to the new statuses. A shared workflow change affects every space that uses it. PX-SRC-019.

Process Street keeps edits unpublished until Publish. Active runs can be updated together or one by one. A prior version can be restored if runs have not yet been updated. Removing an item affects active runs only after they are updated. PX-SRC-020, PX-SRC-021.

Proposed workzenX behavior:

- A workflow template can be drafted, published, and versioned. FEAT-00123, FEAT-00233.
- A business may run more than one workflow of the same type. FEAT-00213. One workflow per tenant is not permitted.
- Publishing creates the version that new runs use.
- Existing runs stay on their started version unless an authorized update is chosen.
- Conditional decisions, approval routing, triggered actions, and escalations belong to the published definition.
- Cross-module handoffs name the owning module. The workflow does not take ownership of the hotel stay, restaurant check, or stock movement.
- Exceptions leave the run in a recoverable state. Recovery does not delete the audit history.
- Whether a workflow may span businesses remains MBD-006.

## Interaction with prior research

| Prior scenario | How Track B interacts |
| --- | --- |
| Workforce leave and schedule | An approved leave can create or reopen work. Stage 4 remains the source. Task Management is optional |
| Hotel housekeeping | Cleaning can be a hotel assignment or a MOD-023 task. HRS-DEC-010 stays open |
| Hotel room restriction | Maintenance work order completion does not by itself restore sellable inventory unless the owning hotel rule says so |
| Restaurant order | Hold, send, void, and refund remain restaurant states. A task may notify staff. It does not replace the check |
| Software company | Project and task work is the first operational cycle |

## Classification

| Capability | Classification |
| --- | --- |
| MOD-023 | Independent module, viable standalone candidate |
| MOD-024 | Independent module, viable standalone candidate |
| MOD-025 | Independent module, optional for basic tasks |
| MOD-051 | Shared platform service |
| Business operational workflow | Business-specific configuration of the owning module |
| Workflow template | Platform or business configuration. MBD-007 open |
| SLA and escalation policy | Configurable business policy |

## Market-standard and differentiation

Market-standard: project creation, task assignment, dependencies, statuses, workflow publish, and version history.

Differentiation hypotheses, not claimed superiority:

- Show which of the five capability types is acting when a hotel, restaurant, or workforce event creates work.
- Keep a running workflow on its started version until an authorized update.
- Block cross-business task assignment until membership in the owning business is present.

## Customer value and measurement

- Tasks assigned only to eligible members of the owning business.
- Blocked dependent tasks visible before the assignee starts.
- Published workflow changes that do not silently rewrite in-progress runs.
- A first software-company task completed without hotel or restaurant modules.

No target values are set.
