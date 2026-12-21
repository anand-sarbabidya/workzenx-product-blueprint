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

## Standalone evidence

Where the source permits, each independent capability records the business problem, users, industries, master data, dependencies, whether it works independently, whether an external system is required, cross-industry applicability, and integration or portability notes.

This evidence does not decide later workzenX product, submodule, or shared-service boundaries.
