# Capability granularity standard

Status: Adopted for Phase 2 research after the B-2.P1 sponsor review
Date: 2026-12-21
Scope: Competitor capability discovery only. These classifications are not the workzenX taxonomy.

## Purpose

A discovered capability should normally describe one coherent business operation or one independently meaningful functionality. The record must be evaluable for availability, roles, inputs and outputs, business rules, configuration, workflow behavior, permissions, dependencies, exceptions, and evidence.

Do not create a separate capability for every button, field, or trivial interface action. Do not impose a capability-count target.

## Research classifications

| Classification | Meaning | Example |
| --- | --- | --- |
| `broad_functional_grouping` | A vendor area that contains several independently meaningful operations | Billing, Tasks |
| `independent_capability` | A coherent operation that can be evaluated on its own | Post a charge, Approve time off |
| `supporting_function` | A function that assists another capability and is not independently evaluated as a product operation | Timeline refresh interval |
| `configuration_option` | A setting that changes behavior | Geofence radius |
| `business_rule` | A documented constraint or decision rule | Multi-location payroll requires one FEIN |
| `workflow_step` | A step inside a documented procedure | Select a cancel reason |
| `shared_platform_function` | A function used across several product areas | Role tasks, custom fields |
| `integration_dependent_function` | A function that requires an external system or interface | PMS room-status writeback |

## Split and retention rules

- Preserve the original capability identifier.
- If an original record bundled several independently meaningful operations, retain it as a `broad_functional_grouping` and add child capability records.
- Record the relationship in `capability_relationships.csv`.
- Do not delete the original evidence.
- A grouping record does not replace the child records.
- Marketing or overview text may show that a function is publicly described. It does not establish workflow or implementation behavior.

## Operational extraction

Capability existence and workflow completeness are separate findings. A verified capability may still have an incomplete workflow.

Where the examined source supports them, record the business objective, actors, preconditions, triggers, required master data, inputs, operational sequence, alternative paths, business rules, validation rules, approval and override conditions, exceptions, state transitions, outputs, notifications, configuration, permissions, reporting implications, and dependencies.

Documentation headings and source locators belong in evidence-location fields. They are not workflow steps. A documented procedure must be summarized as the business operations the source describes.

Do not replace collected facts with a blank or with "Not documented in the examined passage." Use that statement only when the examined material is silent.

Do not invent operational detail. Marketing or overview text can support capability existence without establishing a verified workflow.

Vendor use-case statements may be recorded as source evidence. They are not final workzenX use cases.

## Standalone and dependency evidence

`works_independently` must be one of `yes`, `no`, `partial`, or `insufficient evidence`. It must not default to `yes` because a function is native.

Record these separately:

- native functionality versus externally integrated functionality
- internal functional dependencies
- shared platform dependencies
- external application dependencies
- commercial standalone availability
- cross-industry portability
- unknown or insufficiently documented dependencies

A native property-management action can still depend on reservation data, inventory, profiles, folios, or another product function. Native functionality is not a sellable standalone product. Use `insufficient evidence` when independence or commercial standalone availability has not been established.

An affirmative `yes` requires recorded independence evidence and cannot be combined with a required external system.

Vendor-specific `grouping_member` and `split_from` relationships must stay inside one product, point from the member to the broad functional grouping, and must not be duplicated or circular. Cross-vendor similarity, if recorded later, uses the `comparison` relationship.

This evidence does not decide later workzenX product, submodule, or shared-service boundaries. Functional grouping, commercial packaging, technical architecture, and deployment architecture remain separate later decisions.
