# Improved validator and fixture results

Date: 2026-12-24

Validator: `tools/validate_semantic_correction.py`

The same functions check production registers and invalid fixtures. Fixture checks do not look for known invalid identifiers.

## Production result

The corrected transition register contains no placeholder current state, resulting state, or actor text.

No fully specified requirement cites a restatement register.

FEAT-00341 contains the restored receipt permission and the partial and full receipt states.

The regression register contains 163 prior contracts.

## Fixture result

The invalid transition fixture was rejected for:

- `State allowed by the acceptance criterion`
- `Resulting state named by the feature contract`
- `Caller holding`
- a reopening path whose reviewed state and acceptance do not mention reopen

The invalid requirement fixture was rejected for:

- a fully specified classification citing `ORIGINAL_ACTOR_REQUIREMENTS.md`
- ORG-0001 carrying operating module MOD-057

Structural passage does not establish semantic completeness.
