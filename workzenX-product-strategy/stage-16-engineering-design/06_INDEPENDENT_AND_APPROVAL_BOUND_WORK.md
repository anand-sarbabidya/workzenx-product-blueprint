# Independent work and approval-bound work

Date: 2026-12-24
Status: Classification for Stage 16. Detailed design has not started.

## Can proceed without a new architecture approval

These activities use existing records. They do not select architecture, stack, or business policy.

- Maintain the Stage 16 plan, index, and approval register.
- Trace Release 0 and Release 1 features to the existing canonical inventories.
- List open decisions, unnamed permissions, unnamed API operations, unnamed field lists, and missing lifecycle names.
- Prepare design templates for entity dictionaries, API contracts, and permission catalogs, with unapproved values left marked unapproved.
- Record that proposed API identifiers are not schemas.
- Record that numeric performance targets wait for confirmed workloads.
- Preserve research, specifications, workflows, prototypes, and canonical identifiers.

This preparation turn performs only the planning items above. It does not start the detailed design packages.

## Requires stakeholder approval before the result can be treated as selected

- Checklist entries 1 through 15
- MBD-001 through MBD-010, especially membership, master-data sharing, activation, and templates
- AR-DEC-003, AR-DEC-004, AR-DEC-005, and AR-DEC-006
- GAP-0003, GAP-0020, PX-DEC-006, and PX-DEC-007
- Proposed permissions, API contracts, field types, and lifecycle names
- The 188 structuring-artifact field resolutions
- Any numeric latency, throughput, availability, recovery-time, or recovery-point objective

## May be drafted later only as conditional design

After stakeholders accept this execution plan, Stage 16 may draft design documents that show the recommended option and the unapproved alternative side by side. A conditional draft is not a selection. A physical type, framework service, or deployment product stays conditional on AR-DEC-004.

## Cannot proceed in Stage 16 preparation

- Production implementation
- Prototype changes
- Specification regeneration
- New competitor research
- Another Stage 15 audit cycle
- A claim that an untested capacity target has been achieved
