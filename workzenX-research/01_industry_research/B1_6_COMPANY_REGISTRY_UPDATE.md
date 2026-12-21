# B-1.6 updated canonical company registry

Date: 2026-12-21

Canonical file: [companies.csv](../data/companies.csv)

## What changed

- All 125 company identifiers were retained.
- No company record was retired, merged, or renumbered.
- `ownership_status` and `ownership_notes` were updated for every company record.
- 110 records remain `ultimate_ownership_unresolved`. Unresolved ownership is not treated as independence.
- `CO-0122` MuleSoft is the only record with `parent_company_id` set, to Salesforce `CO-0089`, because the parent is itself a company record.
- Other parents are recorded by name in [ownership_relationships.csv](../data/ownership_relationships.csv). Parent holding companies were not added as new competitor records.
- `CO-0043` display name is Mitti. Former name SafetyCulture is retained in `alternative_names`.
- `CO-0032` legal name is ASG II Hospitality Holdings, LLC.
- `CO-0035` legal name is Integrated Decisions and Systems, Inc.

## Counts

| Measure | Count |
| --- | --- |
| Company records | 125 |
| Current canonical company records | 125 |
| Legal names recorded | 51 |
| VERIFIED company records | 52 |
| PARTIALLY VERIFIED company records | 73 |
| Headquarters country recorded | 24 |
| Headquarters unverified | 101 |
| Subsidiary records | 8 |
| Records with unresolved ultimate ownership | 110 |
| Retired or duplicate company records | 0 |

The 125 company records are not a verified independent competitor count.

## Ownership-status distribution

| Ownership status | Count |
| --- | --- |
| ultimate_ownership_unresolved | 110 |
| subsidiary | 8 |
| ownership_interest_percentage_unresolved | 2 |
| owned_operating_company | 2 |
| group_membership_stake_unresolved | 1 |
| majority_owned_operating_company | 1 |
| merged_operating_brand | 1 |

Distinct legal entities that share a corporate group were not merged into one company record.
