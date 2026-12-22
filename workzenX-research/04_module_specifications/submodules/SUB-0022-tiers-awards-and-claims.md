# SUB-0022 Tiers, awards, and claims

Status: tranche_6 specification draft. Documentation draft only. Not stakeholder-approved and not implementation-ready.
Parent module: MOD-014 Loyalty and rewards

## Feature inventory

- FEAT-00016 Manage loyalty claims, tiers, and awards (PARTIALLY VERIFIED). FR-000340: The system shall manage loyalty claims, tiers, and awards.
- FEAT-00395 Enroll a loyalty member (PROPOSED). FR-000377: The system shall enroll a loyalty member in a business program.
- FEAT-00396 Record loyalty points earned (PROPOSED). FR-000378: The system shall record loyalty points earned by a member.
- FEAT-00397 Redeem an accepted award (PROPOSED). FR-000379: The system shall redeem an accepted loyalty award and reduce the point balance.

Competitor-supported, partially supported, and proposed features remain distinguishable. Missing competitor documentation is not treated as exclusion.

## Functional requirements

- FR-000340 (PARTIALLY VERIFIED): The system shall manage loyalty claims, tiers, and awards.
- FR-000377 (PROPOSED): The system shall enroll a loyalty member in a business program.
- FR-000378 (PROPOSED): The system shall record loyalty points earned by a member.
- FR-000379 (PROPOSED): The system shall redeem an accepted loyalty award and reduce the point balance.

## Actors and responsibilities

Loyalty clerk enrolls a member and records claims. Program manager changes tiers and awards.

## Master data requirements

Business, program, member, tier, award, claim, and point balance.

## Preconditions and triggers

Loyalty is active. Trigger is enrollment, earn, claim, tier change, or redemption.

## Inputs and outputs

Inputs are member, activity, points, and award. Outputs are balance, tier, and claim state.

## Business processing logic

Enroll the member in one program. Earning increases the balance. A claim requests an award. Redemption decreases the balance only after the claim is accepted. Tier change follows configured thresholds.

## Validation requirements

Member and program are required. Redemption cannot exceed the balance. A claim for another business program is refused while sharing remains unresolved.

## Configuration options

Tier thresholds and award catalog are business configuration. No threshold is approved.

## Statuses and state transitions

Member active. Claim submitted, accepted, or rejected. Award issued or redeemed.

## Approval and rejection mechanisms

Claim acceptance may require program-manager authority.

## Permissions and data visibility

Clerks see members for authorized businesses only.

## Notifications and escalations

Notify the member contact recorded on the profile when a claim is decided, if notifications are active.

## Exception handling

Insufficient balance, inactive member, and wrong business are refused.

## Audit requirements

Record enrollment, earn, claim, tier change, and redemption.

## Reporting requirements

Member balances and open claims are reported for the permitted business.

## Business rules

- BR-00345 (configurable_policy): Tier and award rules are business configuration. A claim does not issue an award until it is accepted.
- BR-00382 (confirmed_constraint): A membership belongs to one program. Cross-business membership remains unresolved under MBD-005.
- BR-00383 (configurable_policy): Earned points increase the member balance. The earning formula is business configuration.
- BR-00384 (confirmed_constraint): Redemption cannot exceed the available balance and occurs only after claim acceptance.

## Acceptance criteria

- AC-000350: FR-000340 / FEAT-00016: Clerk records Harbor claim CL-10 for award late checkout. The claim is submitted. The award is not issued until acceptance. This is a draft acceptance criterion, not an executed software test.
- AC-000387: FR-000377 / FEAT-00395: Clerk enrolls Asha in Harbor program HL. The membership is stored. Enrollment in a Quay program is a separate record. This is a draft acceptance criterion, not an executed software test.
- AC-000388: FR-000378 / FEAT-00396: Stay activity adds an illustrative 100 points to Asha. The Harbor balance increases by 100. The formula remains configuration. This is a draft acceptance criterion, not an executed software test.
- AC-000389: FR-000379 / FEAT-00397: Accepted claim CL-10 redeems an illustrative 80 points. The balance falls by 80. Redemption above the balance is refused. This is a draft acceptance criterion, not an executed software test.

## Integration dependencies and standalone operation

Loyalty can operate without Hotel PMS.

## Unresolved decisions

Cross-business earning and award tax treatment remain unresolved.
