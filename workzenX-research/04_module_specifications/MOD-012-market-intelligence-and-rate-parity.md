# MOD-012 Market intelligence and rate parity

Status: tranche_6 draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.

## Module overview

Market Intelligence and Rate Parity records observed market rates, parity differences, and metasearch bid or match actions. It does not change accounting records.

## Submodule inventory

- [SUB-0019 Market comparison and parity](submodules/SUB-0019-market-comparison-and-parity.md)

## Applicable business types and settings

Applicable to lodging businesses that monitor market rates. Comparison sets are business-specific.

## Integration dependencies

Optional revenue and channel prices. Observations can be recorded without those modules.

## Standalone operation

Can operate without Hotel PMS. Minimum master data is business, compared product, date, and observed rate.

Observation, parity review, and metasearch bid or match recording are separate processes. A missing own rate is comparison unavailable, not a match and not an authorization refusal. A metasearch action does not itself change the stored rate. Closing a parity review may require analyst authority.

## Unresolved decisions

Parity contract rules and bid strategy are not invented.
