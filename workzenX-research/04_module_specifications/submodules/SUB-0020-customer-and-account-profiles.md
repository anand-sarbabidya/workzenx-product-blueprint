# SUB-0020 Customer and account profiles

Status: tranche_6 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-013 Customer relationship management

## Feature inventory

- FEAT-00001 Create and maintain a customer profile (VERIFIED). FR-000339: The system shall create and maintain a customer profile.
- FEAT-00109 Unify guest profiles across outlets (PARTIALLY VERIFIED). FR-000346: The system shall unify guest profiles across outlets.
- FEAT-00125 Apply a group guest-profile hierarchy (PARTIALLY VERIFIED). FR-000348: The system shall apply a group guest-profile hierarchy.
- FEAT-00392 Record a suspected duplicate profile (PROPOSED). FR-000374: The system shall record a suspected duplicate customer profile.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000339 (VERIFIED): The system shall create and maintain a customer profile.
- FR-000346 (PARTIALLY VERIFIED): The system shall unify guest profiles across outlets.
- FR-000348 (PARTIALLY VERIFIED): The system shall apply a group guest-profile hierarchy.
- FR-000374 (PROPOSED): The system shall record a suspected duplicate customer profile.

## Actors and responsibilities

Profile clerk creates and updates customer profiles. Data steward unifies duplicate guest profiles. Account manager maintains a group hierarchy.

## Master data requirements

Business, customer profile, contact, account, and optional parent account.

## Preconditions and triggers

CRM is active. Trigger is profile create, update, unify, or hierarchy change.

## Inputs and outputs

Inputs are identity fields, contacts, and account links. Outputs are profile and account records.

## Business processing logic

Create the profile in the owning business. Unification keeps one surviving profile and retains the merged identifiers. Hierarchy links an account to a parent in the same permitted scope.

## Validation requirements

Profile name or organization name is required. Unification of profiles from unauthorized businesses is refused.

## Configuration options

Required profile fields and whether unification needs approval are business configuration.

## Statuses and state transitions

Profile active or merged. Account active or inactive.

## Approval and rejection mechanisms

Unification may require steward authority.

## Permissions and data visibility

Users see profiles for authorized businesses. Cross-business profile visibility remains unresolved under MBD-005.

## Notifications and escalations

Notify the steward when a suspected duplicate is recorded.

## Exception handling

Missing name, self-merge, and wrong business are refused.

## Audit requirements

Record create, update, unify, and hierarchy change.

## Reporting requirements

Active profiles and merged profiles are reported for the permitted business.

## Business rules

- BR-00344 (confirmed_constraint): A customer profile belongs to the business that created it unless a later MBD-005 decision shares profiles.
- BR-00351 (unresolved_decision): Profile unification is intended functionality. Cross-business sharing remains unresolved under MBD-005. This draft unifies profiles only inside the authorized scope.
- BR-00353 (configurable_policy): A group hierarchy links accounts. The nesting rule is configuration and does not decide MBD-003.
- BR-00379 (confirmed_constraint): A suspected duplicate remains unresolved until a steward unifies or dismisses it.

## Acceptance criteria

- AC-000349: FR-000339 / FEAT-00001: Clerk creates Harbor profile G-10 for guest Asha. The profile is stored. MBD-005 remains unresolved for tenant-wide sharing. This is a draft acceptance criterion, not an executed software test.
- AC-000356: FR-000346 / FEAT-00109: Steward unifies duplicate Harbor profiles G-10 and G-11. G-10 survives and G-11 is marked merged. Cross-business unification is refused while MBD-005 is open. This is a draft acceptance criterion, not an executed software test.
- AC-000358: FR-000348 / FEAT-00125: Account manager links Harbor account Northwind under group account Northwind Holdings. The link is stored. The tenant hierarchy decision remains unresolved. This is a draft acceptance criterion, not an executed software test.
- AC-000384: FR-000374 / FEAT-00392: Clerk records G-11 as a suspected duplicate of G-10. Both profiles remain active until a steward decides. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

CRM profiles can be kept without Hotel PMS.

## Unresolved decisions

MBD-005, FSEED-112, and privacy gaps remain unresolved. No personalization rule is invented.
