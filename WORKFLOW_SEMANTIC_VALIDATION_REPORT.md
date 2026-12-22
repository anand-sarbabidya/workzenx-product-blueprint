# Workflow semantic validation report

Status: Content review supplemented by automated checks. Structural test success is not semantic approval.

## Review method

Every workflow in `workzenX-research/data/workflows.csv` was reviewed against its document, flowchart, swimlane, state diagram, and related requirements. The review checked:

- Decision order after the inputs required for the decision exist.
- Distinct approval, rejection, cancellation, escalation, rework, and failure paths where those outcomes apply.
- Branch outcomes that match the decision.
- Swimlanes that name responsible actors or systems and retain operational steps.
- State transitions that belong to the business entity, with unrelated lifecycles kept separate.
- Distinct workflow-definition and workflow-instance lifecycles.
- Exception paths that do not complete the normal outcome.
- Unresolved policies left marked as proposed.

`WORKFLOW_CORRECTION_REGISTER.csv` records all 197 workflows.

## Automated checks

The specs validator now fails on:

- Blank essential workflow fields.
- Placeholder decisions such as `D{Step}`.
- Missing actor assignments.
- Roles without a role-permission assignment.
- Trace features that are not named in the linked use case.
- Workflows without a trace reference, document, or catalog entry.
- Malformed concatenated state names.
- Generic in-progress to completed states.
- Swimlanes that hide operational branches behind a single permitted-branch edge.
- Decisions that store an outcome before deciding that outcome.
- Success and failure concatenated as one state path.
- Use cases with generic journeys or no related workflow.
- Workflow coverage metadata that disagrees with the catalog.

Fixture tests include semantic defect samples. Those fixtures detect the defect patterns. They do not replace content review.

## Results after remediation

The following production checks passed on 2026-12-22:

- `validate_workspace.py --phase immediate`
- `validate_workspace.py --phase pre_phase2`
- `validate_workspace.py --phase taxonomy`
- `validate_workspace.py --phase specs`
- `tests/run_fixture_tests.py`

Content review also confirmed the named audit defects:

- WF-00102 approval and rejection are alternatives.
- WF-00115 and WF-00167 through WF-00170 are separate restaurant processes.
- WF-00121 decides parity only after the observation and own-rate lookup.
- WF-00152 separates configuration, context, activation, and authorization.
- WF-00153 returns authorized results and refuses unauthorized consolidation.
- XWF-0007 places cleaning and inspection before release, with rework and maintenance restriction.

## Limits

The workflows remain drafts. Passing these checks does not approve implementation, commercial packaging, or unresolved MBD decisions. Some generated narratives remain compact and still require stakeholder review before visual workflow design is treated as final.
